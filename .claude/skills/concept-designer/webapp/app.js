/* Concept Designer — webapp app.js
 * State machine + 6-stage pipeline + MCP calls + trademark scanner + Mnemosyne IP auto-detect
 * Zero dependencies. Vanilla JS.
 */

'use strict';

// ─────────────────────────────────────────────────────────────
// State
// ─────────────────────────────────────────────────────────────
const STAGES = ['philosophy', 'reference', 'silhouette', 'thumbnails', 'blockout', 'detail', 'polish'];
const STAGE_TITLES = {
  philosophy: { eyebrow: 'Stage 0 · zero generation yet', title: 'Design Philosophy', lead: '命名美学,然后再画。给这次作业一个 1-2 词的运动名,用 4-6 段说清空间、配色、构图、情绪和差异化——出图前先有哲学。' },
  reference: { eyebrow: 'Stage 1 · reference', title: 'Reference & Prompt', lead: '把哲学翻译成完整 8 槽 prompt,自动注入 aesthetic pack 的 base prefix。检查商标词的安全替换。' },
  silhouette: { eyebrow: 'Stage 2 · silhouette', title: 'Silhouette Study', lead: '高对比,零细节,灰底。远 1m 看 1 秒能识别派系/身份才算过。不行就回上一步改。' },
  thumbnails: { eyebrow: 'Stage 3 · thumbnails', title: 'Thumbnail Variants', lead: '同一 silhouette 跑 4-6 个 pose/lighting 变体。选一张最强进 Blockout。' },
  blockout: { eyebrow: 'Stage 4 · blockout', title: 'Blockout', lead: '锁相机 / 光照 / 主配色,中等细节。这一步定下整张图的骨。' },
  detail: { eyebrow: 'Stage 5 · detail pass', title: 'Detail Pass', lead: '走 edit_image 在 Blockout 基础上加装饰、边缘高光、OSL、风化——保 composition 不漂。' },
  polish: { eyebrow: 'Stage 6 · polish', title: 'Final Polish', lead: '走 edit_image 加大气深度 / rim light / color grade / dust。最后一步,交付。' },
};

const state = {
  currentStage: 'philosophy',
  user: '—',
  vaultRoot: '',
  packs: [],
  remixAxes: [],
  mnemosyneKeywords: [],
  selectedPack: null,
  selectedRemix: null,
  // pipeline data
  philosophy: '',
  userIntent: '',
  lane: 'full',
  trademarkSafe: true,
  subject: '',
  environment: '',
  refPrompt: '',
  refNegative: '',
  silResult: null,        // { url, prompt, elapsed_s, iteration_id, ... }
  thumbnails: [],         // [{ url, label, prompt, iteration_id }] up to 6
  thumbnailSelected: null,
  blockoutResult: null,
  detailResult: null,
  polishResult: null,
  // gallery / log
  gallery: [],            // all generations in chronological order
};

// ─────────────────────────────────────────────────────────────
// Utilities
// ─────────────────────────────────────────────────────────────
const $ = (sel, root=document) => root.querySelector(sel);
const $$ = (sel, root=document) => Array.from(root.querySelectorAll(sel));

function fetchJSON(url, options={}) {
  return fetch(url, { headers: { 'Content-Type': 'application/json' }, ...options })
    .then(r => r.json().then(j => ({ ok: r.ok, body: j, status: r.status })));
}

function setStatus(kind, text) {
  const s = $('#status');
  s.className = 'status ' + kind;
  $('#status-text').textContent = text;
}

function escapeHTML(s='') {
  return String(s).replace(/[&<>"']/g, c => ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[c]));
}

function timestamp() {
  const d = new Date();
  const pad = n => String(n).padStart(2,'0');
  return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

function detectMnemosyne(text) {
  if (!text || !state.mnemosyneKeywords?.length) return false;
  return state.mnemosyneKeywords.some(kw => kw && text.includes(kw));
}

function lightboxOpen(url) {
  const lb = $('#lightbox');
  $('#lightbox-img').src = url;
  lb.classList.add('active');
}

// ─────────────────────────────────────────────────────────────
// Bootstrap — load state from server
// ─────────────────────────────────────────────────────────────
async function bootstrap() {
  setStatus('busy', 'loading config…');
  const r = await fetchJSON('/api/state');
  if (!r.ok) {
    setStatus('err', 'config error');
    alert('加载配置失败:' + (r.body?.error || r.status));
    return;
  }
  const s = r.body;
  state.user = s.user || '—';
  state.vaultRoot = s.vault_root || '';
  state.packs = s.style_packs || [];
  state.remixAxes = s.remix_axes || [];
  state.mnemosyneKeywords = s.mnemosyne_keywords || [];
  state.selectedPack = state.packs[0] || null;

  $('#foot-user').textContent = `user: ${state.user}`;
  $('#foot-pack').textContent = `pack: ${state.selectedPack?.id || '—'}`;
  renderPackList();
  renderRemixSelect();
  loadGalleryFromStorage();
  renderGallery();
  setStatus('ok', 'idle');
  renderStage();
}

// ─────────────────────────────────────────────────────────────
// Sidebar — packs + remix
// ─────────────────────────────────────────────────────────────
function renderPackList() {
  const root = $('#pack-list');
  root.innerHTML = '';
  for (const pack of state.packs) {
    const div = document.createElement('div');
    div.className = 'pack-card' + (state.selectedPack?.id === pack.id ? ' active' : '');
    div.innerHTML = `
      <div class="name">${escapeHTML(pack.name)}</div>
      <div class="desc">${escapeHTML(pack.description)}</div>
      <div class="palette">
        ${(pack.palette||[]).map(hex => `<div class="swatch" style="background:${hex}"></div>`).join('')}
      </div>
    `;
    div.onclick = () => {
      state.selectedPack = pack;
      $('#foot-pack').textContent = `pack: ${pack.id}`;
      renderPackList();
      // if we're already past Reference, regenerate ref prompt from new pack
      if (state.currentStage === 'reference') {
        composeReferencePrompt();
        // update UI
        const refEl = $('#ref-prompt');
        if (refEl) refEl.value = state.refPrompt;
        const negEl = $('#ref-negative');
        if (negEl) negEl.value = state.refNegative;
      }
    };
    root.appendChild(div);
  }
}

function renderRemixSelect() {
  const sel = $('#remix-select');
  sel.innerHTML = '<option value="">— none —</option>';
  for (const r of state.remixAxes) {
    const opt = document.createElement('option');
    opt.value = r.name;
    opt.textContent = r.name;
    sel.appendChild(opt);
  }
  sel.onchange = () => {
    const name = sel.value;
    state.selectedRemix = state.remixAxes.find(r => r.name === name) || null;
    if (state.currentStage === 'reference') {
      composeReferencePrompt();
      const refEl = $('#ref-prompt');
      if (refEl) refEl.value = state.refPrompt;
    }
  };
}

// ─────────────────────────────────────────────────────────────
// Stage navigation
// ─────────────────────────────────────────────────────────────
function setStage(name) {
  if (!STAGES.includes(name)) return;
  state.currentStage = name;
  renderStage();
  // update pipeline UI
  $$('.pipeline li').forEach(li => {
    li.classList.remove('active');
    if (li.dataset.stage === String(STAGES.indexOf(name))) li.classList.add('active');
  });
  // scroll to top of body
  $('.stage-body').scrollTop = 0;
}

function markStageDone(name, meta) {
  const idx = STAGES.indexOf(name);
  const li = $$('.pipeline li')[idx];
  if (li) {
    li.classList.add('done');
    const m = li.querySelector('[data-meta]');
    if (m && meta) m.textContent = meta;
  }
}

function renderStage() {
  const stage = state.currentStage;
  const t = STAGE_TITLES[stage];
  $('#stage-eyebrow').textContent = t.eyebrow;
  $('#stage-title').textContent = t.title;
  $('#stage-lead').textContent = t.lead;

  const body = $('#stage-body');
  body.innerHTML = '';

  const tpl = document.getElementById(`tpl-stage-${stage}`);
  if (!tpl) { body.textContent = `(stage ${stage} not implemented)`; return; }
  body.appendChild(tpl.content.cloneNode(true));

  // wire up handlers
  const wirers = {
    philosophy: wirePhilosophy,
    reference: wireReference,
    silhouette: wireSilhouette,
    thumbnails: wireThumbnails,
    blockout: wireBlockout,
    detail: wireDetail,
    polish: wirePolish,
  };
  wirers[stage]?.();
}

// ─────────────────────────────────────────────────────────────
// Stage 0 — Philosophy
// ─────────────────────────────────────────────────────────────
function wirePhilosophy() {
  const input = $('#philosophy-input');
  const intent = $('#user-intent');
  const lane = $('#lane-select');
  const safe = $('#trademark-safe');
  if (input) input.value = state.philosophy || '';
  if (intent) intent.value = state.userIntent || '';
  if (lane) lane.value = state.lane;
  if (safe) safe.checked = state.trademarkSafe;

  $('#btn-philosophy-template')?.addEventListener('click', () => {
    input.value = DEFAULT_PHILOSOPHY_TEMPLATE;
    state.philosophy = input.value;
  });
  $('#btn-philosophy-clear')?.addEventListener('click', () => { input.value = ''; state.philosophy = ''; });
  $('#btn-philosophy-next')?.addEventListener('click', () => {
    state.philosophy = input.value.trim();
    state.userIntent = intent.value.trim();
    state.lane = lane.value;
    state.trademarkSafe = safe.checked;
    if (!state.philosophy && !state.userIntent) {
      alert('请至少填一个:设计哲学 或 user intent。');
      return;
    }
    // auto-detect Mnemosyne
    const merged = state.philosophy + '\n' + state.userIntent;
    if (detectMnemosyne(merged)) {
      const mn = state.packs.find(p => p.id === 'mnemosyne-entropy-ember');
      if (mn) {
        state.selectedPack = mn;
        $('#foot-pack').textContent = `pack: ${mn.id}`;
        renderPackList();
        // banner
        const banner = document.createElement('div');
        banner.className = 'mnemosyne-banner';
        banner.innerHTML = '<b>Mnemosyne detected</b> · 自动切换到 <code>mnemosyne-entropy-ember</code> pack。后续 prompt 会带 IP 三色 + 断翼凤 + 熵烬光。';
        // attach to next stage after switching
        setTimeout(() => {
          const sb = $('.stage-body');
          if (sb) sb.insertBefore(banner, sb.firstChild);
        }, 100);
      }
    }
    markStageDone('philosophy', '✓');
    composeReferencePrompt();
    setStage('reference');
  });
  $('#btn-save-log')?.addEventListener('click', async () => {
    state.philosophy = input.value.trim();
    state.userIntent = intent.value.trim();
    const note = {
      stage: 'philosophy-note',
      user_intent: state.userIntent,
      philosophy_md: state.philosophy,
      aesthetic_pack: state.selectedPack?.id,
    };
    setStatus('busy', 'logging…');
    const r = await fetchJSON('/api/log', { method: 'POST', body: JSON.stringify(note) });
    setStatus(r.ok ? 'ok' : 'err', r.ok ? 'logged' : 'log fail');
  });
}

const DEFAULT_PHILOSOPHY_TEMPLATE = `# Movement Name: **Sanctified Decay**

## Space and Form
Verticality dominates. The figure is small relative to architecture; the world towers above the human. Banner-rhythms reinforce the gothic axis. The viewer stands below, looking up at a giant whose own scale is dwarfed by the cathedral.

## Color and Material
Limited Zorn palette: yellow ochre, vermillion, ivory black, flake white — with brass-gold accents at sacred points (chestplate, weapon haft, eagle wings). Brass tarnishes to brown-green. Ceramic-composite armor is matte until chipped, then a sharp light pings off the dull-leaden inner grain. Blood is dark arterial, not bright. No neons. No pure whites except in a single distant candle.

## Scale and Rhythm
Banners as compositional verticals. Skulls as masonry. Repetition of arches creates rhythm. Ornament density approaching maximalism on every surface — purity seals, oath chains, gilt aquilas, faux-Latin parchment strips. The viewer's eye should never find a clean square inch.

## Composition and Balance
Asymmetric. The figure occupies the lower third. Cathedral fills the upper two thirds. A single dominant warm backlight (the last fire-glow in the universe) silhouettes the figure; a cool fill from the front-side reads as void-blue. Banner-rhythm carries the eye in a slow vertical sweep.

## Visual Hierarchy
First read: figure silhouette against bright back-key — instantly readable shape, faction unmistakable.
Second read: chest insignia + chapter color — narrows what kind of figure.
Third read: ornament, seals, weathering — the lore detail.
Fourth read: environment context — the doom that frames the figure.

## Subtle Reference
**Niche pull**: Caspar David Friedrich's "Monk by the Sea" — scale of insignificance achieved with one figure and an overwhelming environment, the sublime as oppressive rather than uplifting.

## What This Is NOT
- not glossy
- not symmetric
- not cheerful
- not modern military
- not anime-proportioned
- not bright-daylight
- not centered-hero-shot
`;

// ─────────────────────────────────────────────────────────────
// Stage 1 — Reference (compose 8-slot prompt)
// ─────────────────────────────────────────────────────────────
function composeReferencePrompt() {
  if (!state.selectedPack) return;
  const subject = state.subject || extractSubjectFromIntent(state.userIntent) || 'a heavily armored warrior-knight, kneeling in solemn prayer with head bowed';
  const env = state.environment || 'a ruined gothic cathedral nave with broken stained-glass rose window, marble flagstones cracked';

  let prompt = state.selectedPack.base_prefix
    .replace('{subject}', subject)
    .replace('{environment}', env);

  if (state.selectedRemix) {
    prompt += `, ${state.selectedRemix.phrase}`;
  }

  state.refPrompt = prompt;
  state.refNegative = state.selectedPack.negative_default || '';
}

function extractSubjectFromIntent(text) {
  if (!text) return null;
  // crude: take a clause-style hint
  return text.slice(0, 160);
}

function wireReference() {
  $('#opt-pack-name').textContent = state.selectedPack?.name || '—';
  $('#opt-remix-name').textContent = state.selectedRemix?.name || 'none';
  $('#opt-subject').value = state.subject || '';
  $('#opt-env').value = state.environment || '';
  $('#ref-prompt').value = state.refPrompt || '';
  $('#ref-negative').value = state.refNegative || '';

  // trademark preview on prompt change
  let scanTimeout;
  const scanTrademark = async () => {
    const text = $('#ref-prompt').value;
    if (!text || !state.trademarkSafe) {
      $('#tm-preview-container').innerHTML = '';
      return;
    }
    const r = await fetchJSON('/api/translate', { method: 'POST', body: JSON.stringify({ text }) });
    if (!r.ok) return;
    const { unsafe_terms_found, replacements } = r.body;
    if (!unsafe_terms_found) {
      $('#tm-preview-container').innerHTML = '<div class="tm-preview" style="border-color:var(--ok);"><b>商标安全</b> · 未发现需替换的词</div>';
      return;
    }
    let html = '<div class="tm-preview"><b>商标→描述 替换预览</b><div style="margin-top:6px;">';
    for (const rep of replacements) {
      html += `<span class="replacement"><span class="from">${escapeHTML(rep.from)}</span> <span class="arrow">→</span> <span class="to">${escapeHTML(rep.to)}</span></span>`;
    }
    html += '</div><div style="margin-top:8px;font-size:11px;color:var(--bone-3);">这些会在发送给 GPT-image-2 之前自动应用。源 prompt 保持原样存档。</div></div>';
    $('#tm-preview-container').innerHTML = html;
  };
  $('#ref-prompt').addEventListener('input', () => {
    clearTimeout(scanTimeout);
    scanTimeout = setTimeout(scanTrademark, 400);
  });
  scanTrademark();

  $('#btn-ref-recompose')?.addEventListener('click', () => {
    state.subject = $('#opt-subject').value.trim();
    state.environment = $('#opt-env').value.trim();
    composeReferencePrompt();
    $('#ref-prompt').value = state.refPrompt;
    $('#ref-negative').value = state.refNegative;
    scanTrademark();
  });

  $('#btn-ref-next')?.addEventListener('click', () => {
    state.refPrompt = $('#ref-prompt').value.trim();
    state.refNegative = $('#ref-negative').value.trim();
    if (!state.refPrompt) { alert('prompt 不能为空。'); return; }
    markStageDone('reference', '✓');
    setStage('silhouette');
  });
}

// ─────────────────────────────────────────────────────────────
// Stage 2 — Silhouette
// ─────────────────────────────────────────────────────────────
function silhouettePrompt(base) {
  return `${base}, silhouette study, high contrast values, no fine detail, bold shape read, figure against neutral mid-grey backdrop, value structure only, monochromatic, simplified contour, silhouette-readable design at small scale`;
}

function wireSilhouette() {
  $('#sil-prompt').value = silhouettePrompt(state.refPrompt);
  $('#btn-sil-back')?.addEventListener('click', () => setStage('reference'));
  $('#btn-sil-back-philosophy')?.addEventListener('click', () => setStage('philosophy'));
  $('#btn-sil-generate')?.addEventListener('click', () => runSilhouetteGen());
  $('#btn-sil-reroll')?.addEventListener('click', () => runSilhouetteGen());
  $('#btn-sil-next')?.addEventListener('click', () => {
    markStageDone('silhouette', '✓');
    setStage('thumbnails');
  });
}

async function runSilhouetteGen() {
  const prompt = $('#sil-prompt').value.trim();
  const size = $('#sil-size').value;
  const quality = $('#sil-quality').value;
  const card = $('#sil-result-card');
  const wrap = $('#sil-img-wrap');
  const actions = $('#sil-actions');
  const errEl = $('#sil-error');
  errEl.innerHTML = '';
  card.style.display = 'block';
  actions.style.display = 'none';
  wrap.className = 'img-wrap loading';
  wrap.setAttribute('data-message', '生成中,约 15-40s…');
  wrap.innerHTML = '';
  setStatus('busy', 'generating silhouette…');
  const t0 = Date.now();
  const r = await fetchJSON('/api/generate', {
    method: 'POST',
    body: JSON.stringify({
      prompt, size, quality,
      stage: '2-silhouette',
      apply_trademark_safe: state.trademarkSafe,
      aesthetic_pack: state.selectedPack?.id,
      remix_axis: state.selectedRemix?.name,
      philosophy_movement: extractMovementName(state.philosophy),
      user_intent: state.userIntent,
    }),
  });
  const elapsed = Math.round((Date.now() - t0)/1000);
  if (!r.ok || !r.body.url) {
    setStatus('err', 'gen failed');
    wrap.className = 'img-wrap empty';
    errEl.innerHTML = `<div class="error-banner"><b>生成失败 (${elapsed}s)</b><pre>${escapeHTML(r.body.error || '未知错误')}</pre></div>`;
    return;
  }
  setStatus('ok', 'silhouette ok');
  state.silResult = r.body;
  state.gallery.push({ ...r.body, stage_label: 'silhouette' });
  saveGallery();
  renderGallery();
  wrap.className = 'img-wrap';
  wrap.innerHTML = `<img src="${escapeHTML(r.body.url)}" alt="silhouette" />`;
  wrap.querySelector('img').onclick = () => lightboxOpen(r.body.url);
  $('#sil-elapsed').textContent = `${elapsed}s`;
  renderMeta('#sil-meta', r.body);
  actions.style.display = 'flex';
}

// ─────────────────────────────────────────────────────────────
// Stage 3 — Thumbnails (4-6 variants)
// ─────────────────────────────────────────────────────────────
const THUMBNAIL_AXES = [
  { label: 'Defiant',  add: 'striding forward, weapon raised, chin lifted, low-angle dramatic hero shot' },
  { label: 'Reverent', add: 'kneeling in prayer, head bowed, eye-level intimate portrait, candle in foreground' },
  { label: 'Lord',     add: 'seated on a throne of skulls, hands resting on weapon laid across lap, frontal symmetric' },
  { label: 'Lost',     add: 'staggering through wreckage, banner trailing torn behind, 3/4 view from behind' },
  { label: 'Watcher',  add: 'standing on a high ledge looking down, distant tiny figure, wide establishing shot' },
  { label: 'Charge',   add: 'mid-stride breaking forward, weapon swung wide, sparks and blood spray, blurred motion' },
];

function wireThumbnails() {
  $('#btn-thumb-back')?.addEventListener('click', () => setStage('silhouette'));
  $('#btn-thumb-generate')?.addEventListener('click', () => runThumbnailsGen());
  $('#btn-thumb-next')?.addEventListener('click', () => {
    if (!state.thumbnailSelected) { alert('请先选一张'); return; }
    markStageDone('thumbnails', '✓');
    setStage('blockout');
  });
}

async function runThumbnailsGen() {
  const grid = $('#thumb-grid');
  const errEl = $('#thumb-error');
  errEl.innerHTML = '';
  grid.style.display = 'grid';
  grid.innerHTML = '';
  const count = Number($('#thumb-count').value);
  const size = $('#thumb-size').value;
  const quality = $('#thumb-quality').value;
  const axes = THUMBNAIL_AXES.slice(0, count);
  state.thumbnails = axes.map(a => ({ label: a.label, url: null, prompt: null, loading: true }));
  // create placeholders
  for (const t of state.thumbnails) {
    const el = document.createElement('div');
    el.className = 'thumb loading';
    el.dataset.label = t.label;
    el.innerHTML = `<img alt="${escapeHTML(t.label)}" /><div class="label">${escapeHTML(t.label)} · 生成中…</div>`;
    grid.appendChild(el);
  }
  setStatus('busy', `generating ${count} thumbnails…`);
  for (let i = 0; i < axes.length; i++) {
    const ax = axes[i];
    const promptText = `${state.refPrompt}, ${ax.add}, small thumbnail study, loose painterly suggestion, no fine detail yet`;
    const t0 = Date.now();
    const r = await fetchJSON('/api/generate', {
      method: 'POST',
      body: JSON.stringify({
        prompt: promptText, size, quality,
        stage: `3-thumbnail-${ax.label.toLowerCase()}`,
        apply_trademark_safe: state.trademarkSafe,
        aesthetic_pack: state.selectedPack?.id,
        remix_axis: state.selectedRemix?.name,
        philosophy_movement: extractMovementName(state.philosophy),
        user_intent: state.userIntent,
        parent_iteration: state.silResult?.iteration_id,
      }),
    });
    const elapsed = Math.round((Date.now() - t0)/1000);
    const el = grid.children[i];
    if (!r.ok || !r.body.url) {
      el.className = 'thumb';
      el.querySelector('.label').textContent = `${ax.label} · 失败 (${escapeHTML((r.body.error || '').slice(0,60))})`;
      continue;
    }
    state.thumbnails[i] = { label: ax.label, url: r.body.url, prompt: promptText, iteration_id: r.body.iteration_id, loading: false };
    el.className = 'thumb';
    el.innerHTML = `<img src="${escapeHTML(r.body.url)}" alt="${escapeHTML(ax.label)}" /><div class="label">${escapeHTML(ax.label)} · ${elapsed}s</div>`;
    el.onclick = () => {
      $$('.thumb', grid).forEach(t => t.classList.remove('selected'));
      el.classList.add('selected');
      state.thumbnailSelected = state.thumbnails[i];
      $('#btn-thumb-next').disabled = false;
    };
    state.gallery.push({ ...r.body, stage_label: `thumb-${ax.label}` });
    saveGallery();
    renderGallery();
  }
  setStatus('ok', 'thumbnails done');
  $('#thumb-next-row').style.display = 'flex';
}

// ─────────────────────────────────────────────────────────────
// Stage 4 — Blockout
// ─────────────────────────────────────────────────────────────
function wireBlockout() {
  if (!state.thumbnailSelected) {
    $('#blk-thumb-preview').innerHTML = '<div style="color:var(--bone-3);">(没选 thumbnail,会跳过基)</div>';
  } else {
    $('#blk-thumb-preview').innerHTML = `<img src="${escapeHTML(state.thumbnailSelected.url)}" alt="selected thumb" style="width:100%;border-radius:4px;border:1px solid var(--line);" />`;
  }
  $('#blk-prompt').value = blockoutPromptFromThumbnail();
  $('#btn-blk-back')?.addEventListener('click', () => setStage('thumbnails'));
  $('#btn-blk-generate')?.addEventListener('click', () => runBlockoutGen());
  $('#btn-blk-reroll')?.addEventListener('click', () => runBlockoutGen());
  $('#btn-blk-next')?.addEventListener('click', () => {
    markStageDone('blockout', '✓');
    setStage('detail');
  });
}

function blockoutPromptFromThumbnail() {
  const base = state.thumbnailSelected?.prompt || state.refPrompt;
  return `${base}, mid-detail blockout, value structure locked, color palette established, atmospheric lighting fully placed, environment fully rendered, ornament density at moderate level (will be intensified in detail pass), painterly composition locked`;
}

async function runBlockoutGen() {
  const prompt = $('#blk-prompt').value.trim();
  const size = $('#blk-size').value;
  const quality = $('#blk-quality').value;
  const card = $('#blk-result-card');
  const wrap = $('#blk-img-wrap');
  const actions = $('#blk-actions');
  const errEl = $('#blk-error');
  errEl.innerHTML = '';
  card.style.display = 'block';
  actions.style.display = 'none';
  wrap.className = 'img-wrap loading';
  wrap.setAttribute('data-message', '生成中,约 20-60s…');
  wrap.innerHTML = '';
  setStatus('busy', 'generating blockout…');
  const t0 = Date.now();
  const r = await fetchJSON('/api/generate', {
    method: 'POST',
    body: JSON.stringify({
      prompt, size, quality,
      stage: '4-blockout',
      apply_trademark_safe: state.trademarkSafe,
      aesthetic_pack: state.selectedPack?.id,
      remix_axis: state.selectedRemix?.name,
      philosophy_movement: extractMovementName(state.philosophy),
      user_intent: state.userIntent,
      parent_iteration: state.thumbnailSelected?.iteration_id,
    }),
  });
  const elapsed = Math.round((Date.now() - t0)/1000);
  if (!r.ok || !r.body.url) {
    setStatus('err', 'blockout failed');
    wrap.className = 'img-wrap empty';
    errEl.innerHTML = `<div class="error-banner"><b>生成失败 (${elapsed}s)</b><pre>${escapeHTML(r.body.error || '未知错误')}</pre></div>`;
    return;
  }
  setStatus('ok', 'blockout ok');
  state.blockoutResult = r.body;
  state.gallery.push({ ...r.body, stage_label: 'blockout' });
  saveGallery();
  renderGallery();
  wrap.className = 'img-wrap';
  wrap.innerHTML = `<img src="${escapeHTML(r.body.url)}" alt="blockout" />`;
  wrap.querySelector('img').onclick = () => lightboxOpen(r.body.url);
  $('#blk-elapsed').textContent = `${elapsed}s`;
  renderMeta('#blk-meta', r.body);
  actions.style.display = 'flex';
}

// ─────────────────────────────────────────────────────────────
// Stage 5 — Detail Pass (edit_image)
// ─────────────────────────────────────────────────────────────
const DEFAULT_DETAIL_PROMPT = `Add extreme ornament density to all surfaces of the armor and architecture. Add tattered parchment seals with red wax stamps dangling from belt straps and chest. Add gilt double-headed eagle filigree on the chestplate (or, if Mnemosyne pack: add a fragmented crimson phoenix sigil with broken wing tip on the chestplate). Add layered skull motifs as architectural elements where space allows. Add edge highlights on all chipped armor surfaces — sharp light pings off ceramite chips. Add object source lighting (OSL) glow on any energy weapon or eye lens. Add fine dust motes and ember sparks suspended in the backlight beam. Push weathering: oil streaks, rust, soot, dried blood. Keep composition, pose, camera angle, and primary lighting EXACTLY the same as source.`;

function wireDetail() {
  $('#dtl-prompt').value = DEFAULT_DETAIL_PROMPT;
  if (state.blockoutResult?.url) {
    $('#dtl-base-preview').innerHTML = `<img src="${escapeHTML(state.blockoutResult.url)}" alt="blockout base" style="width:100%;border-radius:4px;border:1px solid var(--line);" />`;
  } else {
    $('#dtl-base-preview').innerHTML = '<div style="color:var(--bone-3);">(没有 blockout 图,无法 edit。回上一步生成 blockout)</div>';
  }
  $('#btn-dtl-back')?.addEventListener('click', () => setStage('blockout'));
  $('#btn-dtl-generate')?.addEventListener('click', () => runDetailGen());
  $('#btn-dtl-reroll')?.addEventListener('click', () => runDetailGen());
  $('#btn-dtl-next')?.addEventListener('click', () => {
    markStageDone('detail', '✓');
    setStage('polish');
  });
}

async function runDetailGen() {
  if (!state.blockoutResult?.url) { alert('需要先 Blockout 出图'); return; }
  const prompt = $('#dtl-prompt').value.trim();
  const size = $('#dtl-size').value;
  const wrap = $('#dtl-img-wrap');
  const card = $('#dtl-result-card');
  const actions = $('#dtl-actions');
  const errEl = $('#dtl-error');
  errEl.innerHTML = '';
  card.style.display = 'block';
  actions.style.display = 'none';
  wrap.className = 'img-wrap loading';
  wrap.setAttribute('data-message', '编辑中,约 30-90s(edit_image 比 generate 慢)…');
  wrap.innerHTML = '';
  setStatus('busy', 'detail pass…');
  const t0 = Date.now();
  const r = await fetchJSON('/api/edit', {
    method: 'POST',
    body: JSON.stringify({
      image: state.blockoutResult.url,
      prompt, size, quality: 'high',
      stage: '5-detail',
      apply_trademark_safe: state.trademarkSafe,
      aesthetic_pack: state.selectedPack?.id,
      philosophy_movement: extractMovementName(state.philosophy),
      user_intent: state.userIntent,
      parent_iteration: state.blockoutResult.iteration_id,
    }),
  });
  const elapsed = Math.round((Date.now() - t0)/1000);
  if (!r.ok || !r.body.url) {
    setStatus('err', 'detail failed');
    wrap.className = 'img-wrap empty';
    errEl.innerHTML = `<div class="error-banner"><b>编辑失败 (${elapsed}s)</b><pre>${escapeHTML(r.body.error || '未知错误')}</pre></div>`;
    return;
  }
  setStatus('ok', 'detail ok');
  state.detailResult = r.body;
  state.gallery.push({ ...r.body, stage_label: 'detail' });
  saveGallery();
  renderGallery();
  wrap.className = 'img-wrap';
  wrap.innerHTML = `<img src="${escapeHTML(r.body.url)}" alt="detail" />`;
  wrap.querySelector('img').onclick = () => lightboxOpen(r.body.url);
  $('#dtl-elapsed').textContent = `${elapsed}s`;
  renderMeta('#dtl-meta', r.body);
  actions.style.display = 'flex';
}

// ─────────────────────────────────────────────────────────────
// Stage 6 — Polish (edit_image final)
// ─────────────────────────────────────────────────────────────
const DEFAULT_POLISH_PROMPT = `Final polish pass: strengthen the cool ambient fill on the shadow side, deepen the deepest shadows. Add a subtle warm rim light on the figure's silhouette edge from the back-key direction. Add atmospheric depth — more volumetric smoke/incense in the midground, color shift warmer toward camera and cooler toward background. Add fine particulate: drifting ash flakes, suspended dust, ember sparks in light beams. Slight color grade: lift the shadows toward a cool blue, push the highlights toward warm gold, keep mid-tones desaturated. Sharpen the primary focal point (the figure's face and chest insignia). Keep all forms, composition, pose, ornament, and material rendering EXACTLY as in the source image.`;

function wirePolish() {
  $('#pol-prompt').value = DEFAULT_POLISH_PROMPT;
  if (state.detailResult?.url) {
    $('#pol-base-preview').innerHTML = `<img src="${escapeHTML(state.detailResult.url)}" alt="detail base" style="width:100%;border-radius:4px;border:1px solid var(--line);" />`;
  } else {
    $('#pol-base-preview').innerHTML = '<div style="color:var(--bone-3);">(没有 detail 图,需先做 Detail Pass)</div>';
  }
  $('#btn-pol-back')?.addEventListener('click', () => setStage('detail'));
  $('#btn-pol-generate')?.addEventListener('click', () => runPolishGen());
  $('#btn-pol-reroll')?.addEventListener('click', () => runPolishGen());
  $('#btn-pol-deliver')?.addEventListener('click', () => {
    if (!state.polishResult) { alert('请先生成 polish'); return; }
    markStageDone('polish', '✓');
    deliverFinal();
  });
}

async function runPolishGen() {
  if (!state.detailResult?.url) { alert('需要先 Detail 出图'); return; }
  const prompt = $('#pol-prompt').value.trim();
  const size = $('#pol-size').value;
  const wrap = $('#pol-img-wrap');
  const card = $('#pol-result-card');
  const actions = $('#pol-actions');
  const errEl = $('#pol-error');
  errEl.innerHTML = '';
  card.style.display = 'block';
  actions.style.display = 'none';
  wrap.className = 'img-wrap loading';
  wrap.setAttribute('data-message', '终修中,约 30-90s…');
  wrap.innerHTML = '';
  setStatus('busy', 'polish…');
  const t0 = Date.now();
  const r = await fetchJSON('/api/edit', {
    method: 'POST',
    body: JSON.stringify({
      image: state.detailResult.url,
      prompt, size, quality: 'high',
      stage: '6-polish',
      apply_trademark_safe: state.trademarkSafe,
      aesthetic_pack: state.selectedPack?.id,
      philosophy_movement: extractMovementName(state.philosophy),
      user_intent: state.userIntent,
      parent_iteration: state.detailResult.iteration_id,
    }),
  });
  const elapsed = Math.round((Date.now() - t0)/1000);
  if (!r.ok || !r.body.url) {
    setStatus('err', 'polish failed');
    wrap.className = 'img-wrap empty';
    errEl.innerHTML = `<div class="error-banner"><b>终修失败 (${elapsed}s)</b><pre>${escapeHTML(r.body.error || '未知错误')}</pre></div>`;
    return;
  }
  setStatus('ok', 'polish ok');
  state.polishResult = r.body;
  state.gallery.push({ ...r.body, stage_label: 'polish-final' });
  saveGallery();
  renderGallery();
  wrap.className = 'img-wrap';
  wrap.innerHTML = `<img src="${escapeHTML(r.body.url)}" alt="final" />`;
  wrap.querySelector('img').onclick = () => lightboxOpen(r.body.url);
  $('#pol-elapsed').textContent = `${elapsed}s`;
  renderMeta('#pol-meta', r.body);
  actions.style.display = 'flex';
}

async function deliverFinal() {
  // log a "delivery" note
  const note = {
    stage: 'delivery',
    user_intent: state.userIntent,
    philosophy_movement: extractMovementName(state.philosophy),
    aesthetic_pack: state.selectedPack?.id,
    remix_axis: state.selectedRemix?.name,
    pipeline_complete: true,
    final_url: state.polishResult?.url,
    chain: {
      silhouette: state.silResult?.url,
      thumbnail_selected: state.thumbnailSelected?.url,
      blockout: state.blockoutResult?.url,
      detail: state.detailResult?.url,
      polish: state.polishResult?.url,
    },
  };
  setStatus('busy', 'logging delivery…');
  const r = await fetchJSON('/api/log', { method: 'POST', body: JSON.stringify(note) });
  setStatus(r.ok ? 'ok' : 'err', r.ok ? 'delivered ✓' : 'log fail');
  if (r.ok) {
    alert('✅ 交付登记完成。\n\n最终 URL:\n' + (state.polishResult?.url || '—') + '\n\n所有 stage 已写入:\n20_Members/' + state.user + '/attachments/concept-designer-log.md');
  }
}

// ─────────────────────────────────────────────────────────────
// Shared helpers — result meta + gallery
// ─────────────────────────────────────────────────────────────
function renderMeta(selector, entry) {
  const root = $(selector);
  if (!root) return;
  const rows = [
    ['ID', entry.iteration_id],
    ['URL', `<a href="${escapeHTML(entry.url||'')}" target="_blank">${escapeHTML((entry.url||'').slice(0, 80))}…</a>`],
    ['Size', `${entry.size} · ${entry.quality}`],
    ['Pack', entry.aesthetic_pack || '—'],
    ['Replacements', (entry.trademark_replacements||[]).length ? `${(entry.trademark_replacements||[]).length} terms` : 'none'],
  ];
  root.innerHTML = rows.map(([k,v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('');
}

function extractMovementName(md) {
  if (!md) return null;
  const m = md.match(/#+\s*Movement Name:\s*\*\*(.+?)\*\*/i) || md.match(/#+\s*Movement Name:\s*(.+)/i);
  return m ? m[1].trim() : null;
}

function renderGallery() {
  const root = $('#gallery-list');
  if (!state.gallery.length) {
    root.innerHTML = '<div class="gallery-empty">还没出过图——从 Philosophy 开始。</div>';
    return;
  }
  // newest first
  const list = state.gallery.slice().reverse();
  root.innerHTML = '';
  for (const it of list) {
    const div = document.createElement('div');
    div.className = 'gallery-item';
    div.innerHTML = `
      <img src="${escapeHTML(it.url||'')}" alt="thumb" />
      <div class="gi-meta">
        <div class="gi-stage">${escapeHTML(it.stage_label || it.stage || '?')}</div>
        <div class="gi-prompt">${escapeHTML((it.prompt||'').slice(0, 180))}</div>
        <div class="gi-time">${escapeHTML((it.timestamp||'').slice(0,16))} · ${it.elapsed_s||'?'}s</div>
      </div>
    `;
    div.onclick = () => lightboxOpen(it.url);
    root.appendChild(div);
  }
}

function saveGallery() {
  try {
    localStorage.setItem('concept-designer.gallery.v1', JSON.stringify(state.gallery.slice(-50)));
  } catch {}
}
function loadGalleryFromStorage() {
  try {
    const raw = localStorage.getItem('concept-designer.gallery.v1');
    if (raw) state.gallery = JSON.parse(raw);
  } catch {}
}

// Gallery actions
document.addEventListener('DOMContentLoaded', () => {
  $('#btn-clear-gallery')?.addEventListener('click', () => {
    if (!confirm('清空当前 session 的 gallery?(vault log 保留)')) return;
    state.gallery = [];
    saveGallery();
    renderGallery();
  });
  $('#btn-export-log')?.addEventListener('click', () => {
    const blob = new Blob([JSON.stringify(state.gallery, null, 2)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `concept-designer-session-${Date.now()}.json`;
    a.click();
  });
  // pipeline click to jump
  $$('.pipeline li').forEach(li => {
    li.onclick = () => setStage(STAGES[Number(li.dataset.stage)]);
  });
});

// ─────────────────────────────────────────────────────────────
// Start
// ─────────────────────────────────────────────────────────────
bootstrap();
