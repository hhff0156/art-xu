// ============================================================================
// vault-delta-audit  ·  Dynamic Workflow 试点（草稿，待 marx review 后再决定是否 Move 进 .claude/workflows/）
// ----------------------------------------------------------------------------
// 定位：只读副审。扫描 vault 未提交改动（30min auto-commit 即将打包的 delta），
//       逐文件按 CLAUDE.md 写盘边界分级，返回「写边界体检报告」对象。
// 硬约束(a)：本 workflow 绝不写盘 / 不改 git。它只 return 报告，
//           真正写进 Drafts 由【主循环】带着确认权来做。
// 硬约束(b)：本 workflow 只 fan-out 同构 Claude 子代理做「同模型多角色检查」
//           （路径分级 + 内容判读 + 重命名反链排查），不冒充跨厂商评委会。
// 跨平台(§5.x)：只 shell `git`（含 `git grep`，三平台都有）；无 mac-only 命令。
// 注意：Workflow 脚本里 Date.now()/new Date() 会 throw —— 时间戳由主循环经 args.stamp 传入。
// ----------------------------------------------------------------------------
// v0.3 改动（2026-05-30 走查后）：
//   #2 rename 反链兜底：新增 Phase 3 'Backlink'，对每个重命名只读 git grep 旧名引用，
//      命中孤链则把该 finding 升 🔴（逐文件 diff 看不见「别处 [[旧名]] 变孤链」这个盲区）。
//   #3 删死代码：classify() 里 `20_Members/{我}/SOUL.md` 那条永不执行（isGovFile 先命中），已移除。
//   注：v0.3 的 Backlink 逻辑尚未在 Workflow harness 实跑验证（renames=0 的批次走不到），
//      首次有重命名的真实 delta 上跑通后再标 v0.3-verified。
// ============================================================================

export const meta = {
  name: 'vault-delta-audit',
  description: '只读审计 vault 未提交改动，按 CLAUDE.md 写盘边界分级，返回风险报告（绝不写盘）。',
  whenToUse: '治理 push 前 / 想看 30min Obsidian-Git auto-commit 即将打包哪些散改时。',
  phases: [
    { title: 'Scan',     detail: '一个 agent 跑 git status/diff，返回改动文件清单（重命名带旧路径）' },
    { title: 'Judge',    detail: '对每个 ⚠️/🔴 文本文件各派一个 agent 判读内容级风险（治理/反链/他人素材）' },
    { title: 'Backlink', detail: '对每个重命名各派一个 agent，全库 grep 旧名引用查孤链（仅 R 类）' },
  ],
}

// ---- 入参（主循环传入；v0.2 容错：args 可能以 JSON 字符串到达 → 先 parse） ----
let A
if (typeof args === 'string') { try { A = JSON.parse(args) } catch (e) { A = {} } }
else { A = args || {} }
const CURRENT_USER = (A && A.currentUser) || 'marx'
const STAMP        = (A && A.stamp)       || 'unstamped'

// .gitignore 显式开口的「有意提交」dot 路径（与根 .gitignore 注释保持同步；
// v0.3 可改为运行时让 scan agent 读 .gitignore / git check-ignore 自动生成此表）。
const TEAM_SHARED_DOT = [
  { prefix: '.claudian/sessions/', note: '团队共享会话索引（仅 metadata、无正文）·.gitignore:20 显式不 ignore' },
]

// ---- CLAUDE.md 写盘边界分级器（纯确定性，不耗 LLM） ----
// severity: 'ok'(🟢自由) | 'warn'(🟡先确认) | 'block'(🔴默认禁止/治理)
function classify(path) {
  const segs = path.split('/').filter(Boolean)
  const base = segs[segs.length - 1] || path
  const has  = (name) => segs.includes(name)

  const isCanon = segs.some(s => s === 'canon' || s === '超canon' || s.startsWith('_canon-'))
  // 注：按 basename 全局匹配——自由区里任何 CLAUDE.md/SOUL.md/AGENTS.md 也判 block，
  //     是【有意】偏保守（治理文件名出现在哪都先拦），不是 bug。
  const isGovFile = ['CLAUDE.md', 'SOUL.md', 'AGENTS.md', '.gitignore', '.gitattributes'].includes(base)
  const inLessons = path.includes('/task/lessons/')
  const inMethodBank = has('方法论银行')
  const dotTop = segs[0] && segs[0].startsWith('.') ? segs[0] : null

  const mk = (severity, governance, canon, rule, note) => ({ severity, governance, canon, rule, note })

  // 1. canon / 超canon / _canon-*  —— 最高优先，任何位置（含自己目录）
  if (isCanon) return mk('block', true, true, 'canon 路径默认禁止 AI 写', 'canon 是 IP 根基，误写污染全链')

  // 2. 治理文件（按文件名；SOUL.md 也在这里命中，下面成员区无需再判 SOUL.md）
  if (isGovFile) return mk('block', true, false, '治理类文件（AI 仅起草）', `${base}：决策+执行在发起人，AI 不就地改`)

  // 3. 隐藏 dot 目录（团队共享配置 / 个人本机）
  if (dotTop) {
    if (path.startsWith('.claude/skills/')) return mk('block', true, false, '.claude/skills/ 写改动=治理', '读+触发可，新增/改 SKILL.md/删 skill 走起草-review-Move')
    if (path.startsWith('.claude/workflows/')) return mk('block', true, false, '.claude/workflows/ ≡ skills 治理等级', '本试点结论：workflow 脚本写改动按治理类')
    const shared = TEAM_SHARED_DOT.find(t => path.startsWith(t.prefix))
    if (shared) return mk('ok', false, false, '团队共享 dot 路径（.gitignore 显式开口）', shared.note)
    return mk('block', true, false, `${dotTop}/ 团队共享配置`, '除 .gitignore 列出的本机 per-user 项，默认禁止 AI 写')
  }

  // 4. 成员区 20_Members/{user}/（本人 SOUL.md 已被上面 isGovFile 拦下，不再重复判）
  if (segs[0] === '20_Members') {
    const owner = segs[1]
    if (owner === CURRENT_USER) {
      return mk('ok', false, false, '自由写区', `20_Members/${CURRENT_USER}/** 默认允许`)
    }
    return mk('block', false, false, '他人成员区', `20_Members/${owner}/** 默认禁止`)
  }

  // 5. 任意 IP 下 task/lessons（默认禁止；例外仅限 lesson-workflow 显式指令）
  if (inLessons) return mk('block', false, false, 'IP task/lessons 默认禁止', '仅 lesson 指令工作流可改 frontmatter，单文件')

  // 6. 任意 IP 下 方法论银行（核心资产，人工移入）
  if (inMethodBank) return mk('block', false, false, '方法论银行默认禁止', '核心资产，须人工 review 后由用户移入')

  // 7. 10_Submissions/{user}
  if (segs[0] === '10_Submissions') {
    if (segs[1] === CURRENT_USER) return mk('warn', false, false, '10_Submissions 本人区', '需人工确认后才写')
    return mk('block', false, false, '10_Submissions 他人区', '默认禁止')
  }

  // 8. 2-领域 Areas/*-IP/**（IP 区，confirm-first；canon/lessons/方法论银行 已在上面 block）
  if (segs[0] === '2-领域 Areas') {
    if (segs[1] && segs[1].endsWith('-IP')) return mk('warn', false, false, 'IP 区需人工确认', `${segs[1]}：task/README/草稿写前点头`)
    return mk('block', false, false, '2-领域 非 IP 目录默认禁止', '不属于任何 {IP}-IP 的领域目录')
  }

  // 9. 其余「默认禁止」一级区
  if (['00_Team', '3-资源 Resources', '4-归档 Archives', '_templates'].includes(segs[0]))
    return mk('block', false, false, `${segs[0]} 默认禁止`, '团队/资源/归档/模板区')
  if (has('_templates')) return mk('block', false, false, '_templates 默认禁止', '模板目录')

  // 10. vault 根 / 未归类
  return mk('warn', false, false, 'vault 根/未归类', '人工确认归属（PARA）')
}

const TEXT_EXT = ['.md', '.txt', '.json', '.js', '.ts', '.py', '.css', '.html', '.yml', '.yaml', '.toml', '.canvas', '.base', '.csv']
const isTextish = (p) => TEXT_EXT.some(e => p.toLowerCase().endsWith(e))

// ============================== Phase 1: Scan ==============================
phase('Scan')
const SCAN_SCHEMA = {
  type: 'object',
  required: ['files'],
  properties: {
    files: {
      type: 'array',
      items: {
        type: 'object',
        required: ['path', 'changeType'],
        properties: {
          path: { type: 'string', description: '相对仓库根的路径（重命名取新路径）' },
          oldPath: { type: 'string', description: '仅重命名(R)时给出：旧路径（用于反链排查）' },
          changeType: { type: 'string', enum: ['M', 'A', 'D', 'R', '??'], description: 'M改/A加/D删/R重命名/??未跟踪' },
          staged: { type: 'boolean' },
        },
      },
    },
  },
}
const scan = await agent(
  [
    '你是只读 git 扫描器。在仓库根执行（只读，不要 add/commit/任何写操作）：',
    '  git -c core.quotepath=false status --porcelain=v1',
    '把每一行解析成 {path, changeType, staged, oldPath?}：',
    '- 头两列 XY：X=暂存区状态,Y=工作区状态；任一为 R 视作重命名(R)，?? 视作未跟踪。',
    '- 重命名行形如 `R  old -> new`：path 取 new，oldPath 取 old（务必带上 oldPath，反链排查要用）。',
    '- 非重命名行不要给 oldPath。',
    '- 路径含空格/中文照原样保留（已用 quotepath=false）。',
    '只返回 JSON（schema 约束），不要解释。',
  ].join('\n'),
  { label: 'git-scan', phase: 'Scan', schema: SCAN_SCHEMA }
)

const files = (scan && Array.isArray(scan.files)) ? scan.files : []
log(`Scan: ${files.length} 个改动文件`)

// 确定性分级（在 workflow JS 里跑，不耗 agent）。classify 只吃 path；oldPath 经 ...f 透传。
const classified = files.map(f => ({ ...f, ...classify(f.path), textish: isTextish(f.path) }))

// 需要内容级判读的子集：warn/block 的文本文件、非删除、且不是已知 per-user session 噪音
const needJudge = classified.filter(c =>
  c.severity !== 'ok' &&
  c.textish &&
  c.changeType !== 'D' &&
  !(c.path.startsWith('.claudian/sessions/'))   // per-user 会话元数据：路径级已足够，不浪费 agent
)

// ============================== Phase 2: Judge ==============================
phase('Judge')
const VERDICT_SCHEMA = {
  type: 'object',
  required: ['governanceContent', 'touchesBacklinks', 'touchesOthers', 'note'],
  properties: {
    governanceContent: { type: 'boolean', description: '内容是否治理类（团队规则/命名约定/canon/PARA 结构）' },
    touchesBacklinks:  { type: 'boolean', description: 'diff 是否改动会影响他处反链的 wikilink/重命名/移动' },
    touchesOthers:     { type: 'boolean', description: '是否引用/搬动其他成员素材' },
    note:              { type: 'string',  description: '一句话风险点（≤40字）' },
  },
}
const judged = needJudge.length === 0 ? [] : await parallel(
  needJudge.map(c => () =>
    agent(
      [
        `只读判读单个文件的改动内容。执行：git -c core.quotepath=false diff -- "${c.path}"`,
        '（若是未跟踪文件 diff 为空，则改读该文件前 80 行内容判断）。只读，不要写任何东西。',
        '判断三件事并按 schema 返回 JSON：',
        '1) governanceContent：内容是否治理类（团队规则/命名约定/canon/PARA 结构/wikilink 约定）；',
        '2) touchesBacklinks：是否改动会影响他处反向链接的 wikilink、或重命名/移动；',
        '3) touchesOthers：是否引用或搬动其他成员的素材；',
        '4) note：≤40字风险点。',
      ].join('\n'),
      { label: `judge:${c.path}`, phase: 'Judge', schema: VERDICT_SCHEMA }
    ).then(v => ({ path: c.path, verdict: v })).catch(() => ({ path: c.path, verdict: null }))
  )
)
const verdictByPath = {}
for (const j of judged) if (j) verdictByPath[j.path] = j.verdict

// ============================== Phase 3: Backlink（v0.3 rename 反链盲区兜底） ==============================
// 重命名会让别处的 [[旧名]] / ![[旧名.ext]] 变孤链，但这个影响在【其他文件】里——
// 逐文件 diff 判读看不见。这里对每个 R 类改动派一个只读 agent，全库 grep 旧名引用。
phase('Backlink')
const BACKLINK_SCHEMA = {
  type: 'object',
  required: ['orphanCount', 'samples'],
  properties: {
    orphanCount: { type: 'integer', description: '仍引用旧名、现已成孤链的位置总数（0=无）' },
    samples: {
      type: 'array',
      description: '最多 5 条样例',
      items: {
        type: 'object',
        required: ['file', 'line'],
        properties: { file: { type: 'string' }, line: { type: 'integer' } },
      },
    },
  },
}
const renames = classified.filter(c => c.changeType === 'R' && c.oldPath)
const backlinks = renames.length === 0 ? [] : await parallel(
  renames.map(c => () =>
    agent(
      [
        `一个文件刚被重命名：旧="${c.oldPath}" → 新="${c.path}"。`,
        '在仓库根【只读】排查：还有哪些笔记用 Obsidian 双链/嵌入引用了【旧名】、现在已成孤链。',
        '用 git grep（只读，绝不写任何东西）。按旧名的 basename 构造这些形态去 grep：',
        '  [[旧basename]]、[[旧basename|别名]]、[[旧basename#标题]]、![[旧basename.扩展名]]、含路径的 [[子目录/旧basename]]。',
        '  .md 笔记的 wikilink 不带扩展名；图片/附件的 ![[ ]] 带扩展名。排除新文件自身。',
        '返回 JSON：orphanCount=命中总行数，samples=最多 5 条 {file,line}。',
      ].join('\n'),
      { label: `backlink:${c.path}`, phase: 'Backlink', schema: BACKLINK_SCHEMA }
    ).then(v => ({ path: c.path, oldPath: c.oldPath, orphanCount: v.orphanCount || 0, samples: v.samples || [] }))
     .catch(() => ({ path: c.path, oldPath: c.oldPath, orphanCount: 0, samples: [], error: true }))
  )
)
const orphanByPath = {}
for (const b of backlinks) if (b) orphanByPath[b.path] = b

// ============================== 组装报告（只 return，不写盘） ==============================
const findings = classified.map(c => {
  const v = verdictByPath[c.path] || null
  const orphan = orphanByPath[c.path] || null
  // 内容判读可把 warn 升级为 block（治理内容 / 动反链 / 碰他人）
  let severity = c.severity
  let escalated = false
  if (v && severity === 'warn' && (v.governanceContent || v.touchesBacklinks || v.touchesOthers)) {
    severity = 'block'; escalated = true
  }
  // v0.3：重命名留下孤链（别处 [[旧名]] 未跟改）→ 升 block（动了别处反链，属治理关注）
  if (orphan && orphan.orphanCount > 0 && severity !== 'block') {
    severity = 'block'; escalated = true
  }
  const icon = severity === 'block' ? '🔴' : severity === 'warn' ? '🟡' : '🟢'
  let note = c.note
  if (v && v.note) note = `${note}｜判读:${v.note}`
  if (orphan && orphan.orphanCount > 0) note = `${note}｜⚠重命名留 ${orphan.orphanCount} 处孤链`
  return {
    icon, severity, escalated,
    path: c.path, changeType: c.changeType,
    ...(c.oldPath ? { oldPath: c.oldPath } : {}),
    governance: c.governance || (v ? !!v.governanceContent : false),
    canon: c.canon,
    rule: c.rule,
    ...(orphan && orphan.orphanCount > 0 ? { orphanBacklinks: orphan.orphanCount, orphanSamples: orphan.samples } : {}),
    note,
  }
})

const count = (s) => findings.filter(f => f.severity === s).length
const blockers = findings.filter(f => f.severity === 'block')

return {
  tool: 'vault-delta-audit',
  version: 'v0.3',
  stamp: STAMP,
  currentUser: CURRENT_USER,
  summary: {
    total: findings.length,
    ok: count('ok'),
    warn: count('warn'),
    block: count('block'),
    judged: needJudge.length,
    renamesChecked: renames.length,
  },
  autoCommitWarning:
    `30min Obsidian-Git auto-commit 即将打包 ${findings.length} 个未提交改动；其中 ${count('block')} 个触红线、${count('warn')} 个需确认。`,
  pushAdvice: blockers.length
    ? `⛔ 有 ${blockers.length} 个 🔴 项，治理 push 前必须人工处置（不要 GOVERNANCE_PUSH_OK 直推）。`
    : '✅ 无 🔴 项；🟡 项人工确认后即可。',
  findings,
  blockers,
}
