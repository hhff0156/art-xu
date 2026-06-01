#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作技能沉淀 · 前端工作台 (zero-dependency, Python 3 标准库)

把 campaign「工作技能沉淀-2026」的 Dataview markdown 看板，
升级成一个能跑、能筛、能点开卡片的本地网页操作台。

数据源（实时扫描）：
    20_Members/{每个成员}/Drafts/工作技能沉淀/**/*.md
    判定为「卡」：frontmatter 含 type: 工作技能沉淀-draft 或 tag 含 工作技能沉淀

只读 vault，不写盘（写回他人 Drafts 触碰治理边界，故工作台只做
可视化 / 三轨 triage / 催办名单 / 评审队列，写入动作由 marx 在 Obsidian 里做）。

运行：
    python3 server.py            # 默认 http://127.0.0.1:8765
    PORT=8770 python3 server.py  # 换端口
跨平台：纯标准库，pathlib，无 mac-only 命令（符合 CLAUDE.md §5.x）。
"""

import json
import os
import re
import sys
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote

# ---------------------------------------------------------------------------
# vault 根定位：server.py 在 20_Members/marx/工作技能沉淀-工作台/ 下
# ---------------------------------------------------------------------------
def find_vault_root() -> Path:
    env = os.environ.get("VAULT_ROOT")
    if env and (Path(env) / "20_Members").exists():
        return Path(env).resolve()
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "20_Members").exists() and (parent / "CLAUDE.md").exists():
            return parent
    # 兜底：固定层级 .../20_Members/marx/工作技能沉淀-工作台/server.py
    return here.parents[3]

VAULT_ROOT = find_vault_root()
VAULT_NAME = VAULT_ROOT.name
MEMBERS_DIR = VAULT_ROOT / "20_Members"
CARD_SUBDIR = "工作技能沉淀"
CARD_TYPE = "工作技能沉淀-draft"
CAMPAIGN = "工作技能沉淀-2026"
QUOTA_MIN, QUOTA_MAX = 3, 5
PORT = int(os.environ.get("PORT", "8765"))

CANDIDATE_TAGS = {"candidate-methodology", "candidate-team"}

# ---------------------------------------------------------------------------
# 极简 frontmatter 解析（不依赖 PyYAML）：够覆盖卡模板的字段写法
# ---------------------------------------------------------------------------
def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end].strip("\n")
    body = text[end + 4:]
    fm = {}
    lines = raw.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip().startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key, rest = m.group(1), m.group(2).rstrip()
        # 块状列表： key: 后面跟若干 "  - item"
        if rest == "":
            items = []
            j = i + 1
            while j < len(lines) and re.match(r"^\s*-\s+", lines[j]):
                items.append(_clean_scalar(re.sub(r"^\s*-\s+", "", lines[j])))
                j += 1
            if items:
                fm[key] = items
                i = j
                continue
            fm[key] = ""
            i += 1
            continue
        # 行内列表： [a, b, c]
        if rest.startswith("[") and rest.endswith("]"):
            inner = rest[1:-1].strip()
            fm[key] = [_clean_scalar(x) for x in inner.split(",") if x.strip()] if inner else []
            i += 1
            continue
        fm[key] = _clean_scalar(rest)
        i += 1
    return fm, body

def _clean_scalar(v: str) -> str:
    v = v.strip()
    # 去引号
    if (len(v) >= 2) and ((v[0] == v[-1] == '"') or (v[0] == v[-1] == "'")):
        return v[1:-1].strip()
    # 去行尾注释（仅未加引号时）：" ... # 注释"
    if " #" in v:
        v = v.split(" #", 1)[0].strip()
    return v

def _is_placeholder(v) -> bool:
    return isinstance(v, str) and "{{" in v

# ---------------------------------------------------------------------------
# 扫描卡片
# ---------------------------------------------------------------------------
def member_roster():
    out = []
    if not MEMBERS_DIR.exists():
        return out
    for d in sorted(MEMBERS_DIR.iterdir()):
        if d.is_dir() and not d.name.startswith("_") and not d.name.startswith("."):
            out.append(d.name)
    return out

def extract_summary(body: str) -> str:
    for ln in body.split("\n"):
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith(">") or s.startswith("```"):
            continue
        if _is_placeholder(s):
            continue
        return s[:140]
    return ""

def extract_title(body: str, fallback: str) -> str:
    for ln in body.split("\n"):
        s = ln.strip()
        if s.startswith("# "):
            t = s[2:].strip()
            if not _is_placeholder(t):
                return t
            return fallback
    return fallback

def scan_cards():
    cards = []
    for member in member_roster():
        folder = MEMBERS_DIR / member / "Drafts" / CARD_SUBDIR
        if not folder.exists():
            continue
        for md in sorted(folder.rglob("*.md")):
            try:
                text = md.read_text(encoding="utf-8", errors="replace")
            except Exception:
                continue
            fm, body = parse_frontmatter(text)
            tags = fm.get("tags", [])
            if isinstance(tags, str):
                tags = [tags]
            is_card = (fm.get("type") == CARD_TYPE) or (CARD_SUBDIR in tags) or ("工作技能沉淀" in tags)
            if not is_card:
                continue
            rel = md.relative_to(VAULT_ROOT).as_posix()
            rel_noext = rel[:-3] if rel.endswith(".md") else rel
            author = fm.get("author") or member
            if _is_placeholder(author):
                author = member
            demo = (str(fm.get("demo", "")).lower() == "true") or (fm.get("status") == "demo") \
                or ("demo" in tags) or ("/_demo/" in "/" + rel)
            candidate = bool(CANDIDATE_TAGS & set(tags))
            def val(k):
                v = fm.get(k, "")
                return "" if _is_placeholder(v) else v
            cards.append({
                "file": md.name,
                "rel": rel,
                "author": author,
                "craft_domain": val("craft_domain"),
                "dimension": val("dimension"),
                "stage": val("stage"),
                "line": val("line"),
                "suggest_granularity": val("suggest_granularity"),
                "tags": tags,
                "candidate": candidate,
                "demo": demo,
                "title": extract_title(body, md.stem),
                "summary": extract_summary(body),
                "mtime": datetime.fromtimestamp(md.stat().st_mtime).strftime("%Y-%m-%d %H:%M"),
                "obsidian_url": f"obsidian://open?vault={quote(VAULT_NAME)}&file={quote(rel_noext)}",
            })
    return cards

def build_payload():
    cards = scan_cards()
    return {
        "campaign": CAMPAIGN,
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "vault_name": VAULT_NAME,
        "quota_min": QUOTA_MIN,
        "quota_max": QUOTA_MAX,
        "roster": member_roster(),
        "cards": cards,
    }

def build_meta():
    """填报页用：库名 + 成员名册 + 今天。不扫卡，轻量。"""
    return {
        "vault_name": VAULT_NAME,
        "roster": member_roster(),
        "today": datetime.now().strftime("%Y-%m-%d"),
        "campaign": CAMPAIGN,
    }

# ---------------------------------------------------------------------------
# HTML（常量，无 Python 插值；数据走 /api/data）
# ---------------------------------------------------------------------------
HTML_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>工作技能沉淀 · 工作台</title>
<style>
  :root{
    --bg:#faf7f0; --panel:#fffdf8; --ink:#2b2722; --muted:#8a8175;
    --line:#e7dfce; --accent:#b07d3f; --accent2:#7a6a52;
    --w:#3b6ea5; --v:#7b59a8; --m:#c08a2e;
    --ok:#4f8a52; --warn:#c98a2b; --bad:#b85c5c; --idle:#bcb3a2;
    --shadow:0 1px 2px rgba(80,60,30,.06),0 8px 24px rgba(80,60,30,.05);
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;
    font-size:14px;line-height:1.5}
  h1,h2,h3{font-family:Georgia,"Songti SC","STSong",serif;font-weight:600;margin:0}
  a{color:var(--accent);text-decoration:none}
  a:hover{text-decoration:underline}
  header{padding:22px 28px 16px;border-bottom:1px solid var(--line);
    display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap}
  header .title h1{font-size:22px;letter-spacing:.5px}
  header .title .sub{color:var(--muted);font-size:12.5px;margin-top:4px}
  header .actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
  button{font:inherit;cursor:pointer;border:1px solid var(--line);background:var(--panel);
    color:var(--ink);padding:7px 13px;border-radius:8px;box-shadow:var(--shadow)}
  button:hover{border-color:var(--accent)}
  button.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
  .actions a.navbtn{font:inherit;border:1px solid var(--line);background:var(--panel);color:var(--ink);
    padding:7px 13px;border-radius:8px;box-shadow:var(--shadow);text-decoration:none;display:inline-block}
  .actions a.navbtn:hover{border-color:var(--accent);text-decoration:none}
  .wrap{padding:20px 28px 60px;max-width:1180px;margin:0 auto}
  .kpis{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-bottom:22px}
  .kpi{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px;box-shadow:var(--shadow)}
  .kpi .n{font-size:26px;font-family:Georgia,serif;font-weight:600}
  .kpi .l{font-size:12px;color:var(--muted);margin-top:3px}
  .grid{display:grid;grid-template-columns:1.15fr .85fr;gap:18px;margin-bottom:18px}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px;box-shadow:var(--shadow)}
  .card h2{font-size:15px;margin-bottom:12px;display:flex;align-items:center;gap:8px}
  .card h2 .hint{font-size:11.5px;color:var(--muted);font-family:system-ui;font-weight:400}
  .person{display:flex;align-items:center;gap:10px;padding:7px 0;border-bottom:1px dashed var(--line)}
  .person:last-child{border-bottom:none}
  .person .name{width:120px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .bar{flex:1;height:14px;background:#efe9db;border-radius:7px;overflow:hidden;display:flex}
  .bar i{display:block;height:100%}
  .seg-w{background:var(--w)} .seg-v{background:var(--v)} .seg-m{background:var(--m)}
  .person .cnt{width:74px;text-align:right;font-variant-numeric:tabular-nums;font-size:12.5px}
  .pill{display:inline-block;padding:1px 8px;border-radius:20px;font-size:11px;border:1px solid var(--line)}
  .pill.ok{background:#eaf3ea;color:var(--ok);border-color:#cfe4cf}
  .pill.warn{background:#fbf1de;color:var(--warn);border-color:#f0dcb4}
  .pill.bad{background:#f7e7e7;color:var(--bad);border-color:#eccccc}
  .pill.idle{background:#f1ede3;color:#8a8175}
  .dimrow{display:flex;align-items:center;gap:10px;padding:4px 0}
  .dimrow .dn{width:96px;font-size:12.5px;color:var(--accent2)}
  .dimrow .db{flex:1;height:12px;background:#efe9db;border-radius:6px;overflow:hidden}
  .dimrow .db i{display:block;height:100%;background:var(--accent)}
  .dimrow .dc{width:34px;text-align:right;font-size:12px;font-variant-numeric:tabular-nums}
  .dimrow.blind .dn{color:var(--bad);font-weight:600}
  .filters{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:12px}
  select,input[type=search]{font:inherit;padding:6px 9px;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--ink)}
  table{width:100%;border-collapse:collapse;font-size:13px}
  th,td{text-align:left;padding:8px 8px;border-bottom:1px solid var(--line);vertical-align:top}
  th{font-size:12px;color:var(--muted);font-weight:600;cursor:pointer;white-space:nowrap}
  tr:hover td{background:#fbf8f1}
  .dom{font-size:11px;padding:1px 7px;border-radius:5px;color:#fff;white-space:nowrap}
  .dom.写作{background:var(--w)} .dom.视觉{background:var(--v)} .dom.媒体生成{background:var(--m)} .dom.其它{background:#9b9384}
  .tag{display:inline-block;font-size:10.5px;color:var(--accent2);background:#f1ede3;border-radius:4px;padding:0 5px;margin:1px 2px 1px 0}
  .demobadge{font-size:10px;color:#fff;background:#b9a06a;border-radius:4px;padding:0 5px}
  .sumtxt{color:var(--muted);font-size:12px}
  .empty{padding:40px;text-align:center;color:var(--muted)}
  .banner{background:#fbf1de;border:1px solid #f0dcb4;color:#8a6a2b;border-radius:10px;padding:9px 14px;margin-bottom:16px;font-size:12.5px}
  .qitem{padding:7px 0;border-bottom:1px dashed var(--line);font-size:13px}
  .qitem:last-child{border-bottom:none}
  .legend{font-size:11.5px;color:var(--muted);margin-top:8px;display:flex;gap:14px;flex-wrap:wrap}
  .legend span{display:inline-flex;align-items:center;gap:5px}
  .dot{width:10px;height:10px;border-radius:3px;display:inline-block}
  footer{color:var(--muted);font-size:11.5px;text-align:center;padding:18px}
  @media(max-width:880px){.kpis{grid-template-columns:repeat(3,1fr)}.grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<header>
  <div class="title">
    <h1>工作技能沉淀 · 工作台</h1>
    <div class="sub" id="sub">加载中…</div>
  </div>
  <div class="actions">
    <a class="navbtn" href="/fill?role=copy" target="_blank">✍ 文案填报</a>
    <a class="navbtn" href="/fill?role=visual" target="_blank">🎥 视觉/导演填报</a>
    <a class="navbtn" href="/fill?role=image" target="_blank">🖼 图片填报</a>
    <a class="navbtn" href="/fill?role=video" target="_blank">🎬 视频填报</a>
    <span style="display:inline-block;width:1px;height:22px;background:var(--line)"></span>
    <label style="font-size:12px;color:var(--muted)"><input type="checkbox" id="hideDemo"> 隐藏 demo 卡</label>
    <button id="copyChase">复制催办名单</button>
    <button class="primary" id="refresh">↻ 刷新扫描</button>
  </div>
</header>
<div class="wrap">
  <div id="demoBanner"></div>
  <div class="kpis" id="kpis"></div>

  <div class="grid">
    <div class="card">
      <h2>按人进度 <span class="hint">配额 3–5 条 · 双岗者两侧都可填</span></h2>
      <div id="people"></div>
      <div class="legend">
        <span><i class="dot" style="background:var(--w)"></i>写作</span>
        <span><i class="dot" style="background:var(--v)"></i>视觉/导演</span>
        <span><i class="dot" style="background:var(--m)"></i>媒体生成</span>
        <span><i class="dot" style="background:var(--idle)"></i>未开始</span>
      </div>
    </div>
    <div class="card">
      <h2>维度覆盖 / 盲区 <span class="hint">0 条 = 全队盲区</span></h2>
      <div id="dims"></div>
    </div>
  </div>

  <div class="card" style="margin-bottom:18px">
    <h2>评审专场队列 <span class="hint">已加 candidate-methodology / candidate-team 的卡</span></h2>
    <div id="queue"></div>
  </div>

  <div class="card">
    <h2>全部卡片 <span class="hint" id="cardCount"></span></h2>
    <div class="filters">
      <input type="search" id="q" placeholder="搜索 标题/技法/作者…" style="min-width:200px">
      <select id="fAuthor"><option value="">全部作者</option></select>
      <select id="fDomain"><option value="">全部域</option></select>
      <select id="fDim"><option value="">全部维度</option></select>
      <select id="fLine"><option value="">全部线</option></select>
    </div>
    <table>
      <thead><tr>
        <th data-k="author">作者</th><th data-k="craft_domain">域</th>
        <th data-k="dimension">维度</th><th data-k="title">技法 / 标题</th>
        <th data-k="line">线</th><th data-k="suggest_granularity">建议去向</th>
        <th data-k="mtime">更新</th><th>打开</th>
      </tr></thead>
      <tbody id="rows"></tbody>
    </table>
    <div id="emptyCards"></div>
  </div>
</div>
<footer id="foot"></footer>

<script>
let DATA = null, SORT = {k:"author", dir:1};

function domClass(d){ if(!d) return "其它"; if(d.indexOf("写作")>=0) return "写作"; if(d.indexOf("视觉")>=0||d.indexOf("导演")>=0) return "视觉"; if(d.indexOf("媒体")>=0) return "媒体生成"; return "其它"; }
function esc(s){ return (s==null?"":String(s)).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }
function visibleCards(){ const hide=document.getElementById("hideDemo").checked; return DATA.cards.filter(c=>!(hide&&c.demo)); }

async function load(){
  const r = await fetch("/api/data"); DATA = await r.json();
  document.getElementById("sub").textContent =
    `campaign: ${DATA.campaign} · 实时扫描 ${DATA.cards.length} 张卡 · ${DATA.generated}`;
  document.getElementById("foot").textContent =
    `数据源：20_Members/*/Drafts/工作技能沉淀/ · 工作台只读不写盘（提名 / 入库请在 Obsidian 里做） · port ${location.port}`;
  render();
}

function render(){
  const cards = visibleCards();
  const roster = DATA.roster;
  const byAuthor = {}; roster.forEach(a=>byAuthor[a]=[]);
  cards.forEach(c=>{ (byAuthor[c.author]=byAuthor[c.author]||[]).push(c); });

  // KPIs
  const contributors = Object.keys(byAuthor).filter(a=>byAuthor[a].length>0).length;
  const reached = Object.keys(byAuthor).filter(a=>byAuthor[a].length>=DATA.quota_min).length;
  const dims = {}; cards.forEach(c=>{ if(c.dimension) dims[c.dimension]=(dims[c.dimension]||0)+1; });
  const queue = cards.filter(c=>c.candidate).length;
  const demoN = DATA.cards.filter(c=>c.demo).length;
  const kpis = [
    ["卡片总数", cards.length],
    ["已参与", contributors+" / "+roster.length],
    ["已达标(≥3)", reached+" 人"],
    ["覆盖维度", Object.keys(dims).length],
    ["评审队列", queue+" 张"],
    ["demo 卡", demoN+" 张"],
  ];
  document.getElementById("kpis").innerHTML = kpis.map(k=>
    `<div class="kpi"><div class="n">${k[1]}</div><div class="l">${k[0]}</div></div>`).join("");

  // demo banner
  document.getElementById("demoBanner").innerHTML = (demoN>0 && !document.getElementById("hideDemo").checked)
    ? `<div class="banner">⚠️ 当前含 <b>${demoN}</b> 张 <b>demo 示例卡</b>（仅供预览本台子长啥样）。真实卡片进来后，在 <code>20_Members/marx/Drafts/工作技能沉淀/_demo/</code> 删掉它们，或勾右上「隐藏 demo 卡」。</div>` : "";

  // 按人进度
  const order = roster.slice().sort((a,b)=>byAuthor[b].length-byAuthor[a].length || a.localeCompare(b));
  document.getElementById("people").innerHTML = order.map(a=>{
    const list=byAuthor[a], n=list.length;
    const w=list.filter(c=>domClass(c.craft_domain)=="写作").length;
    const v=list.filter(c=>domClass(c.craft_domain)=="视觉").length;
    const m=list.filter(c=>domClass(c.craft_domain)=="媒体生成").length;
    const o=n-w-v-m;
    const max=Math.max(DATA.quota_max,n,1);
    const seg=(cls,x)=>x?`<i class="${cls}" style="width:${x/max*100}%"></i>`:"";
    let pill;
    if(n===0) pill='<span class="pill idle">未开始</span>';
    else if(n<DATA.quota_min) pill=`<span class="pill bad">差 ${DATA.quota_min-n}</span>`;
    else if(n<=DATA.quota_max) pill='<span class="pill ok">达标</span>';
    else pill='<span class="pill warn">超额</span>';
    return `<div class="person"><div class="name" title="${esc(a)}">${esc(a)}</div>
      <div class="bar">${seg("seg-w",w)}${seg("seg-v",v)}${seg("seg-m",m)}${seg("seg-w",0)}<i style="background:transparent;width:${o/max*100}%"></i></div>
      <div class="cnt">${n} 条 ${pill}</div></div>`;
  }).join("");

  // 维度覆盖
  const STD_DIMS=["人物","冲突","结构","节奏","开篇","台词","意象","视觉母题","镜头/调度","色彩","分镜节奏","审稿"];
  const allDims = STD_DIMS.slice();
  Object.keys(dims).forEach(d=>{ if(allDims.indexOf(d)<0) allDims.push(d); });
  const dmax = Math.max(1,...Object.values(dims));
  document.getElementById("dims").innerHTML = allDims.map(d=>{
    const c=dims[d]||0;
    return `<div class="dimrow ${c===0?'blind':''}"><div class="dn">${esc(d)}</div>
      <div class="db"><i style="width:${c/dmax*100}%"></i></div><div class="dc">${c}</div></div>`;
  }).join("");

  // 评审队列
  const q = cards.filter(c=>c.candidate);
  document.getElementById("queue").innerHTML = q.length ? q.map(c=>
    `<div class="qitem">▸ <a href="${c.obsidian_url}">${esc(c.title)}</a>
      &nbsp;<span class="sumtxt">${esc(c.author)} · ${esc(c.suggest_granularity||'—')} · ${c.mtime}</span></div>`).join("")
    : `<div class="sumtxt">还没有卡被提名。给某张卡的 frontmatter <code>tags</code> 加 <code>candidate-methodology</code> 或 <code>candidate-team</code>，它就会进这条队列。</div>`;

  // 筛选下拉
  fillSelect("fAuthor", uniq(cards.map(c=>c.author)));
  fillSelect("fDomain", uniq(cards.map(c=>c.craft_domain).filter(Boolean)));
  fillSelect("fDim", uniq(cards.map(c=>c.dimension).filter(Boolean)));
  fillSelect("fLine", uniq(cards.map(c=>c.line).filter(Boolean)));
  renderRows();
}

function uniq(a){ return Array.from(new Set(a)).sort(); }
function fillSelect(id,vals){
  const el=document.getElementById(id), cur=el.value;
  const head=el.querySelector("option").outerHTML;
  el.innerHTML=head+vals.map(v=>`<option value="${esc(v)}">${esc(v)}</option>`).join("");
  if(vals.indexOf(cur)>=0) el.value=cur;
}

function renderRows(){
  const q=document.getElementById("q").value.trim().toLowerCase();
  const fa=document.getElementById("fAuthor").value, fd=document.getElementById("fDomain").value;
  const fdim=document.getElementById("fDim").value, fl=document.getElementById("fLine").value;
  let rows=visibleCards().filter(c=>{
    if(fa&&c.author!==fa) return false;
    if(fd&&c.craft_domain!==fd) return false;
    if(fdim&&c.dimension!==fdim) return false;
    if(fl&&c.line!==fl) return false;
    if(q){ const hay=(c.title+" "+c.author+" "+c.summary+" "+(c.tags||[]).join(" ")).toLowerCase(); if(hay.indexOf(q)<0) return false; }
    return true;
  });
  const k=SORT.k, dir=SORT.dir;
  rows.sort((a,b)=>String(a[k]||"").localeCompare(String(b[k]||""),"zh")*dir);
  document.getElementById("cardCount").textContent = `共 ${rows.length} 张`;
  const tb=document.getElementById("rows");
  tb.innerHTML = rows.map(c=>{
    const dc=domClass(c.craft_domain);
    return `<tr>
      <td>${esc(c.author)}</td>
      <td><span class="dom ${dc}">${esc(c.craft_domain||'—')}</span></td>
      <td>${esc(c.dimension||'—')}</td>
      <td>${c.demo?'<span class="demobadge">demo</span> ':''}${esc(c.title)}
          ${c.summary?`<div class="sumtxt">${esc(c.summary)}</div>`:''}</td>
      <td>${esc(c.line||'—')}</td>
      <td>${esc(c.suggest_granularity||'—')}</td>
      <td style="white-space:nowrap;color:var(--muted)">${c.mtime}</td>
      <td><a href="${c.obsidian_url}">Obsidian ↗</a></td>
    </tr>`;
  }).join("");
  document.getElementById("emptyCards").innerHTML = rows.length? "" :
    `<div class="empty">没有匹配的卡片。<br>campaign 还没开跑时这里是空的——这正常。让成员按 SOP 在自己 <code>Drafts/工作技能沉淀/</code> 落卡，点「↻ 刷新扫描」即可看到。</div>`;
}

function chaseList(){
  const roster=DATA.roster, byA={}; roster.forEach(a=>byA[a]=0);
  visibleCards().forEach(c=>{ byA[c.author]=(byA[c.author]||0)+1; });
  const lag=roster.filter(a=>byA[a]<DATA.quota_min).map(a=>`${a}（${byA[a]}/${DATA.quota_min}）`);
  return lag;
}

document.getElementById("refresh").onclick=load;
document.getElementById("hideDemo").onchange=render;
["q","fAuthor","fDomain","fDim","fLine"].forEach(id=>{
  document.getElementById(id).addEventListener("input",renderRows);
  document.getElementById(id).addEventListener("change",renderRows);
});
document.querySelectorAll("th[data-k]").forEach(th=>th.onclick=()=>{
  const k=th.dataset.k; SORT.dir = (SORT.k===k)? -SORT.dir : 1; SORT.k=k; renderRows();
});
document.getElementById("copyChase").onclick=()=>{
  const lag=chaseList();
  const txt = lag.length? ("【工作技能沉淀·催办】还差卡的同学（窗口内每人 "+DATA.quota_min+"–"+DATA.quota_max+" 条真实优化前后）：\n"+lag.join("、")) : "全员已达标 🎉";
  navigator.clipboard.writeText(txt).then(()=>{
    const b=document.getElementById("copyChase"); const o=b.textContent; b.textContent="已复制 ✓"; setTimeout(()=>b.textContent=o,1400);
  });
};
load();
</script>
</body>
</html>
"""

# ---------------------------------------------------------------------------
# 填报页（三岗各一份表单；只生成卡片，不写盘 —— 由 Obsidian 经 obsidian://new 落盘）
# 路由：/fill?role=copy | image | video   数据：/api/meta
# ---------------------------------------------------------------------------
FORM_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>工作技能沉淀 · 填报</title>
<style>
  :root{
    --bg:#faf7f0; --panel:#fffdf8; --ink:#2b2722; --muted:#8a8175;
    --line:#e7dfce; --accent:#b07d3f; --accent2:#7a6a52;
    --w:#3b6ea5; --v:#7b59a8; --m:#c08a2e;
    --ok:#4f8a52; --warn:#c98a2b; --bad:#b85c5c;
    --shadow:0 1px 2px rgba(80,60,30,.06),0 8px 24px rgba(80,60,30,.05);
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;
    font-size:14px;line-height:1.55}
  h1,h2,h3{font-family:Georgia,"Songti SC","STSong",serif;font-weight:600;margin:0}
  a{color:var(--accent);text-decoration:none} a:hover{text-decoration:underline}
  header{padding:20px 28px 14px;border-bottom:1px solid var(--line);
    display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap}
  header h1{font-size:20px;letter-spacing:.4px}
  header .sub{color:var(--muted);font-size:12.5px;margin-top:4px}
  .wrap{padding:18px 28px 70px;max-width:1200px;margin:0 auto}
  .banner{background:#fbf1de;border:1px solid #f0dcb4;color:#8a6a2b;border-radius:10px;
    padding:10px 14px;margin-bottom:18px;font-size:12.5px}
  .formwrap{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:start}
  fieldset{border:1px solid var(--line);border-radius:12px;padding:14px 16px 4px;margin:0 0 16px;
    background:var(--panel);box-shadow:var(--shadow)}
  legend{font-family:Georgia,serif;font-weight:600;font-size:14px;padding:0 8px;color:var(--accent2)}
  .field{margin-bottom:13px}
  .field label{display:block;font-size:12.5px;font-weight:600;margin-bottom:4px}
  .field .hint{font-size:11.5px;color:var(--muted);margin:0 0 5px}
  .req{color:var(--bad)}
  input,select,textarea{width:100%;font:inherit;padding:7px 9px;border:1px solid var(--line);
    border-radius:8px;background:#fff;color:var(--ink)}
  textarea{resize:vertical;line-height:1.5}
  textarea.mono{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}
  input:focus,select:focus,textarea:focus{outline:none;border-color:var(--accent)}
  .right{position:sticky;top:16px}
  .pvcard{background:var(--panel);border:1px solid var(--line);border-radius:12px;
    box-shadow:var(--shadow);overflow:hidden}
  .pvhead{padding:12px 16px;border-bottom:1px solid var(--line);display:flex;
    align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
  .pvhead .fname{font-size:11.5px;color:var(--muted);font-family:ui-monospace,Menlo,monospace;
    word-break:break-all;margin-top:4px}
  .actions{display:flex;gap:8px;flex-wrap:wrap}
  button{font:inherit;cursor:pointer;border:1px solid var(--line);background:#fff;color:var(--ink);
    padding:7px 13px;border-radius:8px;box-shadow:var(--shadow)}
  button:hover{border-color:var(--accent)}
  button.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
  button:disabled{opacity:.42;cursor:not-allowed}
  pre{margin:0;padding:14px 16px;font-size:12px;line-height:1.5;max-height:62vh;overflow:auto;
    white-space:pre-wrap;word-break:break-word;background:#fffdf8;
    font-family:ui-monospace,Menlo,monospace}
  .missing{padding:9px 16px;font-size:12px;color:var(--bad);border-bottom:1px solid var(--line);background:#fbf1f1}
  .missing b{font-weight:600}
  .ok-note{padding:9px 16px;font-size:12px;color:var(--ok);border-bottom:1px solid var(--line);background:#f0f6f0}
  .pill{display:inline-block;padding:1px 9px;border-radius:20px;font-size:12px;color:#fff;vertical-align:middle}
  .chooser{display:flex;gap:14px;flex-wrap:wrap;margin-top:8px}
  .chooser a{flex:1;min-width:220px;text-decoration:none;border:1px solid var(--line);border-radius:12px;
    padding:20px;background:var(--panel);box-shadow:var(--shadow);color:var(--ink)}
  .chooser a:hover{border-color:var(--accent);text-decoration:none}
  .chooser .big{font-size:17px;font-family:Georgia,serif;font-weight:600;margin-bottom:6px}
  .chooser .d{font-size:12px;color:var(--muted)}
  footer{color:var(--muted);font-size:11.5px;text-align:center;padding:18px}
  @media(max-width:900px){.formwrap{grid-template-columns:1fr}.right{position:static}}
</style>
</head>
<body>
<header>
  <div><h1 id="ttl">工作技能沉淀 · 填报</h1><div class="sub" id="sub">加载中…</div></div>
  <div class="actions"><a class="navbtn" href="/">← 返回工作台</a></div>
</header>
<div class="wrap" id="wrap"><div class="sub">加载中…</div></div>
<datalist id="roster"></datalist>
<footer id="foot"></footer>

<script>
let META=null, ROLE=null;

function esc(s){return (s==null?"":String(s)).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function escAttr(s){return esc(s);}
function sanitize(n){return (n||"").replace(/[\/\\:*?"<>|#^\[\]]/g,"").replace(/\s+/g," ").trim();}
function bullets(s){if(!s) return "";return s.split("\n").map(x=>x.trim()).filter(Boolean).map(x=>(x[0]==="-"||x[0]==="*")?x:"- "+x).join("\n");}
function yamlStr(s){if(!s) return "";return "'"+String(s).replace(/'/g,"''")+"'";}

/* ---------- 卡片生成器（严格对齐三份模板） ---------- */
function buildWriting(v, domain){
  const tags=["工作技能沉淀","draft"]; if(v.candidate) tags.push(v.candidate);
  const L=[];
  L.push("---");
  L.push("type: 工作技能沉淀-draft");
  L.push("campaign: 工作技能沉淀-2026");
  L.push("author: "+(v.author||""));
  L.push("date: "+(v.date||""));
  L.push("line: "+(v.line||""));
  L.push("craft_domain: "+domain);
  L.push("stage: "+(v.stage||""));
  L.push("dimension: "+(v.dimension||""));
  L.push("suggest_granularity: "+(v.suggest_granularity||""));
  L.push("source_real_case: true");
  L.push("tags: ["+tags.join(", ")+"]");
  L.push("---"); L.push("");
  L.push("# 工作技能沉淀 · "+(v.title||"{技法名}")); L.push("");
  L.push("## 1. 一句话技法"); L.push(v.oneLine||""); L.push("");
  L.push("## 2. 真实「优化前」（脱敏原文）"); L.push("```"); L.push(v.before||""); L.push("```"); L.push("");
  L.push("## 3. 真实「优化后」（脱敏原文）"); L.push("```"); L.push(v.after||""); L.push("```"); L.push("");
  L.push("## 4. 诊断：优化前差在哪"); L.push(bullets(v.diagnosis)); L.push("");
  L.push("## 5. 可迁移原则"); L.push(v.principle||""); L.push("");
  L.push("## 6. 适用场景 & 失败模式");
  L.push("- ✅ 什么时候用："+(v.useWhen||""));
  L.push("- ❌ 什么时候别用 / 会翻车："+(v.failWhen||"")); L.push("");
  L.push("## 7. 来源"); L.push(v.source||""); L.push("");
  return L.join("\n");
}
function buildCopy(v){ return buildWriting(v,"写作"); }
function buildVisual(v){ return buildWriting(v,"视觉/导演"); }
function buildImage(v){
  const tags=["工作技能沉淀","media-technique","image-gen"]; if(v.candidate) tags.push(v.candidate);
  const L=[];
  L.push("---");
  L.push("title: "+yamlStr(v.title));
  L.push("type: 工作技能沉淀-draft");
  L.push("campaign: 工作技能沉淀-2026");
  L.push("craft_domain: 媒体生成");
  L.push("author: "+(v.author||""));
  L.push("date: "+(v.date||""));
  L.push("kind: 技巧");
  L.push("lesson_type: 工具");
  L.push("modality: image");
  L.push("image_subtype: "+(v.image_subtype||""));
  L.push("model: "+(v.model||""));
  L.push("scope: project");
  L.push("status: draft");
  L.push("tags: ["+tags.join(", ")+"]");
  L.push("---"); L.push("");
  L.push("# "+(v.title||"{技巧标题}")); L.push("");
  L.push("## 一句话 TL;DR"); L.push(v.tldr||""); L.push("");
  L.push("## 适用场景 / 触发条件"); L.push(bullets(v.scene)); L.push("");
  L.push("## 核心原理（为什么有效）"); L.push(bullets(v.principle)); L.push("");
  L.push("## 优化前 → 优化后"); L.push("");
  L.push("**❌ 优化前**");
  L.push("- Prompt：`"+(v.beforePrompt||"")+"`");
  L.push("- 图：![]("+(v.beforeUrl||"")+")");
  L.push("- 问题："+(v.beforeProblem||"")); L.push("");
  L.push("**✅ 优化后**");
  L.push("- Prompt：`"+(v.afterPrompt||"")+"`");
  L.push("- 图：![]("+(v.afterUrl||"")+")");
  L.push("- 改善："+(v.afterBetter||"")); L.push("");
  L.push("## 参数 / 配置");
  L.push("| 项 | 取值 | 备注 |");
  L.push("|---|---|---|");
  L.push("| 生成方式 | "+(v.genMethod||"")+" | edit_image 才有输入图 |");
  L.push("| 尺寸 / 宽高比 | "+(v.ratio||"")+" |  |");
  L.push("| 风格锚点 | "+(v.styleAnchor||"")+" | 越具体越稳 |");
  L.push("| 负面 / 规避 | "+(v.negative||"")+" |  |");
  L.push("| 参考图 | "+(v.refImg||"")+" |  |");
  L.push("| seed / 批次 | "+(v.seed||"")+" |  |");
  L.push("");
  L.push("> [!warning] 图片特有坑");
  L.push("> - GPT-image-2 渲染中文必乱码：图上要精确中文 → 走「诗文图创作」skill 的 Pillow 合成（像素级、零乱码）。");
  L.push("> - `edit_image` 加元素 / 改局部会把整张图重画漂移：能接受整图变化才用。");
  L.push("");
  L.push("## 边界 / 失效条件"); L.push(bullets(v.boundary)); L.push("");
  if(v.related){ L.push("## 关联"); L.push("- 同类 / 互补技巧："+v.related); L.push(""); }
  return L.join("\n");
}
function buildVideo(v){
  const tags=["工作技能沉淀","media-technique","video-gen"]; if(v.candidate) tags.push(v.candidate);
  const L=[];
  L.push("---");
  L.push("title: "+yamlStr(v.title));
  L.push("type: 工作技能沉淀-draft");
  L.push("campaign: 工作技能沉淀-2026");
  L.push("craft_domain: 媒体生成");
  L.push("author: "+(v.author||""));
  L.push("date: "+(v.date||""));
  L.push("kind: 技巧");
  L.push("lesson_type: 工具");
  L.push("modality: video");
  L.push("model: "+(v.model||""));
  L.push("scope: project");
  L.push("status: draft");
  L.push("tags: ["+tags.join(", ")+"]");
  L.push("---"); L.push("");
  L.push("# "+(v.title||"{技巧标题}")); L.push("");
  L.push("## 一句话 TL;DR"); L.push(v.tldr||""); L.push("");
  L.push("## 适用场景 / 触发条件"); L.push(bullets(v.scene)); L.push("");
  L.push("## 核心原理（为什么有效）"); L.push(bullets(v.principle)); L.push("");
  L.push("## 优化前 → 优化后"); L.push("");
  L.push("**❌ 优化前**");
  L.push("- Prompt：`"+(v.beforePrompt||"")+"`");
  L.push('- 视频：<video controls src="'+(v.beforeUrl||"")+'" width="640"></video>');
  L.push("- 问题："+(v.beforeProblem||"")); L.push("");
  L.push("**✅ 优化后**");
  L.push("- Prompt：`"+(v.afterPrompt||"")+"`");
  L.push('- 视频：<video controls src="'+(v.afterUrl||"")+'" width="640"></video>');
  L.push("- 改善："+(v.afterBetter||"")); L.push("");
  L.push("## 参数 / 配置");
  L.push("| 项 | 取值 | 备注 |");
  L.push("|---|---|---|");
  L.push("| 生成方式 | "+(v.genMethod||"")+" | 图生视频才有源图 / poster |");
  L.push("| 时长 | "+(v.duration||"")+" | Veo 8s 带强音轨 |");
  L.push("| 分辨率 | "+(v.resolution||"")+" |  |");
  L.push("| 宽高比 | "+(v.ratio||"")+" |  |");
  L.push("| 运动强度 / 镜头语言 | "+(v.motion||"")+" |  |");
  L.push("| 参考图策略 | "+(v.refStrategy||"")+" | 上限约 1MB，防 nginx 413 |");
  L.push("| seed / 批次 | "+(v.seed||"")+" |  |");
  L.push("");
  L.push("> [!warning] 视频特有坑");
  L.push('> - poster 只能用"本次图生视频的那张源图 URL"；文生视频 / 拿不到源图 → 不加 poster（让浏览器用首帧）。');
  L.push("> - 图生视频参考图先压缩（最长边 640 / JPEG q60），否则被 nginx 413 拦。");
  L.push("");
  L.push("## 边界 / 失效条件"); L.push(bullets(v.boundary)); L.push("");
  if(v.related){ L.push("## 关联"); L.push("- 同类 / 互补技巧："+v.related); L.push(""); }
  return L.join("\n");
}

/* ---------- 三岗字段配置（每岗只露本岗字段枚举） ---------- */
const ROLES={
  copy:{
    name:"文案 / 写作", accent:"var(--w)",
    intro:"把你真写过 / 真改过的稿（脱敏）导成一张技法卡。",
    banner:"铁律：贴你<b>真写过 / 真改过</b>的稿（脱敏），别让 AI 编 before/after —— 编的事后没法验证、防不了回归，等于没填。",
    build:buildCopy,
    groups:[
      {legend:"归属", fields:[
        {id:"author",label:"作者（你的 20_Members 目录名）",type:"author",req:true},
        {id:"date",label:"日期",type:"date"},
        {id:"line",label:"线 / IP",type:"select",options:["IDB","Mnemosyne","通用"],req:true},
        {id:"stage",label:"阶段 stage",type:"select",options:["写作执行","小说创作","评论审稿","剧本","通用"],req:true},
        {id:"dimension",label:"维度 dimension",type:"select",options:["人物","冲突","结构","节奏","开篇","台词","意象","审稿","其他"],req:true},
        {id:"suggest_granularity",label:"建议去向（仅建议，汇总评审定夺）",type:"select",options:["方法论","lesson","作家库/导演库"]},
      ]},
      {legend:"技法本体", fields:[
        {id:"title",label:"技法名（一句话命名）",type:"text",req:true,ph:'如：开篇先抛"反常状态"再交代背景'},
        {id:"oneLine",label:"1. 一句话技法",type:"textarea",rows:2,req:true,hint:"浓缩成一句，让没看过的人秒懂。"},
        {id:"before",label:"2. 真实「优化前」（脱敏原文）",type:"code",rows:5,req:true,hint:"你当时真写出 / 真拿到的草稿，原样贴，别改写。"},
        {id:"after",label:"3. 真实「优化后」（脱敏原文）",type:"code",rows:5,req:true},
        {id:"diagnosis",label:"4. 诊断：优化前差在哪（每行一条，最值钱）",type:"textarea",rows:3,req:true,hint:"你一眼看出、新人看不出的那个点。"},
        {id:"principle",label:"5. 可迁移原则",type:"textarea",rows:2,req:true,hint:"抽象成一条下次别的稿也能用的规则。"},
        {id:"useWhen",label:"6a. ✅ 什么时候用",type:"text",req:true},
        {id:"failWhen",label:"6b. ❌ 什么时候别用 / 会翻车",type:"text",req:true},
        {id:"source",label:"7. 来源（真实故事 + 阶段，脱敏）",type:"text",req:true,ph:"如：[[站台]] 段一开发 · 写作执行 · 2026-05-14"},
      ]},
      {legend:"评审（可选）", fields:[
        {id:"candidate",label:"自认跨项目通用？提名进评审专场队列",type:"select",options:["candidate-team","candidate-methodology"],ph:"不提名"},
      ]},
    ],
  },
  visual:{
    name:"视觉 / 导演", accent:"var(--v)",
    intro:"把你真做过的镜头 / 分镜 / 视觉处理判断（脱敏）导成一张技法卡。",
    banner:"「优化前/后」= 镜头 / 分镜 / 视觉处理描述的<b>草稿 vs 定稿</b>（贴文字描述即可，配图脱敏）。别让 AI 编 —— 编的事后没法验证、防不了回归。",
    build:buildVisual,
    groups:[
      {legend:"归属", fields:[
        {id:"author",label:"作者（你的 20_Members 目录名）",type:"author",req:true},
        {id:"date",label:"日期",type:"date"},
        {id:"line",label:"线 / IP",type:"select",options:["IDB","Mnemosyne","通用"],req:true},
        {id:"stage",label:"阶段 stage",type:"select",options:["视觉风格","角色关系","故事线","分集分场","分镜表","通用"],req:true},
        {id:"dimension",label:"维度 dimension",type:"select",options:["视觉母题","镜头/调度","色彩","分镜节奏","审稿","其他"],req:true},
        {id:"suggest_granularity",label:"建议去向（仅建议，汇总评审定夺）",type:"select",options:["方法论","lesson","作家库/导演库"]},
      ]},
      {legend:"技法本体", fields:[
        {id:"title",label:"技法名（一句话命名）",type:"text",req:true,ph:'如：情绪转折用"越轴"打破安全感'},
        {id:"oneLine",label:"1. 一句话技法",type:"textarea",rows:2,req:true,hint:"浓缩成一句，让没看过的人秒懂。"},
        {id:"before",label:"2. 真实「优化前」镜头 / 分镜描述（脱敏草稿）",type:"code",rows:5,req:true,hint:"你当时真画 / 真定的草稿描述，原样贴，别改写。"},
        {id:"after",label:"3. 真实「优化后」镜头 / 分镜描述（脱敏定稿）",type:"code",rows:5,req:true},
        {id:"diagnosis",label:"4. 诊断：优化前差在哪（每行一条，最值钱）",type:"textarea",rows:3,req:true,hint:"你一眼看出、新人看不出的那个点。"},
        {id:"principle",label:"5. 可迁移原则",type:"textarea",rows:2,req:true,hint:"抽象成一条下次别的镜头也能用的规则。"},
        {id:"useWhen",label:"6a. ✅ 什么时候用",type:"text",req:true},
        {id:"failWhen",label:"6b. ❌ 什么时候别用 / 会翻车",type:"text",req:true},
        {id:"source",label:"7. 来源（真实故事 + 阶段，脱敏）",type:"text",req:true,ph:"如：[[某剧]] 第 3 集分镜 · 分镜表 · 2026-05-20"},
      ]},
      {legend:"评审（可选）", fields:[
        {id:"candidate",label:"自认跨项目通用？提名进评审专场队列",type:"select",options:["candidate-team","candidate-methodology"],ph:"不提名"},
      ]},
    ],
  },
  image:{
    name:"图片生成", accent:"var(--m)",
    intro:"把一条生图技巧（prompt 优化 / 模型脾气）导成卡。",
    banner:"两张图都要<b>真生成</b>（用 Claudian / vault-media 出图），把 COS URL 回填这里；生成同时记进你的 <code>attachments/图片URL.md</code>。",
    build:buildImage,
    groups:[
      {legend:"归属", fields:[
        {id:"author",label:"作者（你的 20_Members 目录名）",type:"author",req:true},
        {id:"date",label:"日期",type:"date"},
        {id:"image_subtype",label:"这条图属哪个生产环节",type:"select",options:["场景搭建","角色搭建","美术分镜(分镜图)","海报/主视觉","概念图","其他"],req:true},
        {id:"model",label:"模型（必填，prompt 随版本腐烂）",type:"select",options:["GPT-image-2","Nano Banana"],req:true},
      ]},
      {legend:"技法本体", fields:[
        {id:"title",label:"技巧标题（一句话命名）",type:"text",req:true,ph:'如：用"材质+光线+镜头"三段式锚定风格'},
        {id:"tldr",label:"一句话 TL;DR",type:"textarea",rows:2,req:true,ph:"在 X 情况下，用 Y 手法，换来 Z 效果。"},
        {id:"scene",label:"适用场景 / 触发条件（每行一条）",type:"textarea",rows:2,req:true},
        {id:"principle",label:"核心原理（为什么有效，最值钱）",type:"textarea",rows:2,req:true,hint:"一句话讲清模型的脾气 —— 这是能迁移到新图的部分。"},
      ]},
      {legend:"优化前 → 优化后（两张图都要真生成）", fields:[
        {id:"beforePrompt",label:"❌ 优化前 Prompt",type:"code",rows:3,req:true},
        {id:"beforeUrl",label:"❌ 优化前 图 COS URL",type:"url",req:true,ph:"https://trbucket-….cos.…/obsidian-media/…"},
        {id:"beforeProblem",label:"❌ 问题（塑料感 / 构图乱 / 跑偏 / 乱码…）",type:"text",req:true},
        {id:"afterPrompt",label:"✅ 优化后 Prompt（与上 diff 越清楚越好）",type:"code",rows:3,req:true},
        {id:"afterUrl",label:"✅ 优化后 图 COS URL",type:"url",req:true},
        {id:"afterBetter",label:"✅ 改善（对应上面那条问题）",type:"text",req:true},
      ]},
      {legend:"参数 / 配置（可选）", fields:[
        {id:"genMethod",label:"生成方式",type:"select",options:["文生图 generate_image","图生图 edit_image"]},
        {id:"ratio",label:"尺寸 / 宽高比",type:"select",options:["1:1","2:3","16:9","9:16"]},
        {id:"styleAnchor",label:"风格锚点（导演 / 画派 / 材质 / 光线 / 焦段）",type:"text"},
        {id:"negative",label:"负面 / 规避",type:"text"},
        {id:"refImg",label:"参考图（edit_image 输入图 URL / 策略）",type:"text"},
        {id:"seed",label:"seed / 批次",type:"text"},
      ]},
      {legend:"边界 & 评审", fields:[
        {id:"boundary",label:"边界 / 失效条件（什么时候翻车，每行一条）",type:"textarea",rows:2,req:true,hint:"这条最能帮后人省下重复踩坑的时间。"},
        {id:"related",label:"关联技巧（可选）",type:"text",ph:"[[相关技巧卡片]]"},
        {id:"candidate",label:"自认跨项目通用？提名进评审队列",type:"select",options:["candidate-team","candidate-methodology"],ph:"不提名"},
      ]},
    ],
  },
  video:{
    name:"视频生成", accent:"var(--m)",
    intro:"把一条生视频技巧导成卡。",
    banner:"两段视频都要<b>真生成</b>（Seedance / Veo），把 COS URL 回填；poster 只能用本次图生视频的源图，文生视频不加 poster。",
    build:buildVideo,
    groups:[
      {legend:"归属", fields:[
        {id:"author",label:"作者（你的 20_Members 目录名）",type:"author",req:true},
        {id:"date",label:"日期",type:"date"},
        {id:"model",label:"模型（必填，prompt 随版本腐烂）",type:"select",options:["Seedance 2.0","Veo 3.1"],req:true},
      ]},
      {legend:"技法本体", fields:[
        {id:"title",label:"技巧标题（一句话命名）",type:"text",req:true,ph:'如：用"运动分层"描述让镜头主体不糊'},
        {id:"tldr",label:"一句话 TL;DR",type:"textarea",rows:2,req:true,ph:"在 X 情况下，用 Y 手法，换来 Z 效果。"},
        {id:"scene",label:"适用场景 / 触发条件（每行一条）",type:"textarea",rows:2,req:true},
        {id:"principle",label:"核心原理（为什么有效，最值钱）",type:"textarea",rows:2,req:true,hint:"一句话讲清模型的脾气 —— 能迁移到新镜头的部分。"},
      ]},
      {legend:"优化前 → 优化后（两段视频都要真生成）", fields:[
        {id:"beforePrompt",label:"❌ 优化前 Prompt",type:"code",rows:3,req:true},
        {id:"beforeUrl",label:"❌ 优化前 视频 COS URL",type:"url",req:true,ph:"https://trbucket-….cos.…/obsidian-media/…"},
        {id:"beforeProblem",label:"❌ 问题（糊 / 漂移 / 不听话 / 节奏不对…）",type:"text",req:true},
        {id:"afterPrompt",label:"✅ 优化后 Prompt（与上 diff 越清楚越好）",type:"code",rows:3,req:true},
        {id:"afterUrl",label:"✅ 优化后 视频 COS URL",type:"url",req:true},
        {id:"afterBetter",label:"✅ 改善（对应上面那条问题）",type:"text",req:true},
      ]},
      {legend:"参数 / 配置（可选）", fields:[
        {id:"genMethod",label:"生成方式",type:"select",options:["文生视频 text_to_video","图生视频 image_to_video"]},
        {id:"duration",label:"时长",type:"select",options:["5s","8s"]},
        {id:"resolution",label:"分辨率",type:"select",options:["720p","1080p"]},
        {id:"ratio",label:"宽高比",type:"select",options:["16:9","9:16","1:1"]},
        {id:"motion",label:"运动强度 / 镜头语言",type:"text",ph:"缓推 / 环绕 / 手持微晃 / 固定…"},
        {id:"refStrategy",label:"参考图策略（如何选 / 压缩源图）",type:"text"},
        {id:"seed",label:"seed / 批次",type:"text"},
      ]},
      {legend:"边界 & 评审", fields:[
        {id:"boundary",label:"边界 / 失效条件（什么时候翻车，每行一条）",type:"textarea",rows:2,req:true},
        {id:"related",label:"关联技巧（可选）",type:"text",ph:"[[相关技巧卡片]]"},
        {id:"candidate",label:"自认跨项目通用？提名进评审队列",type:"select",options:["candidate-team","candidate-methodology"],ph:"不提名"},
      ]},
    ],
  },
};

/* ---------- 渲染 ---------- */
function fieldHTML(f){
  const req=f.req?'<span class="req">*</span>':'';
  const hint=f.hint?'<div class="hint">'+esc(f.hint)+'</div>':'';
  const cid="f_"+f.id, dat='id="'+cid+'" data-f="'+f.id+'"';
  let ctl="";
  if(f.type==="select"){
    ctl='<select '+dat+'><option value="">'+esc(f.ph||"—— 选择 ——")+'</option>'+
      f.options.map(o=>'<option value="'+escAttr(o)+'">'+esc(o)+'</option>').join("")+'</select>';
  }else if(f.type==="textarea"||f.type==="code"){
    ctl='<textarea '+dat+' rows="'+(f.rows||3)+'" placeholder="'+escAttr(f.ph||"")+'"'+(f.type==="code"?' class="mono"':"")+'></textarea>';
  }else if(f.type==="date"){
    ctl='<input type="date" '+dat+'>';
  }else if(f.type==="author"){
    ctl='<input type="text" '+dat+' list="roster" placeholder="'+escAttr(f.ph||"选择或输入你的目录名")+'">';
  }else{
    ctl='<input type="'+(f.type==="url"?"url":"text")+'" '+dat+' placeholder="'+escAttr(f.ph||"")+'">';
  }
  return '<div class="field"><label for="'+cid+'">'+esc(f.label)+' '+req+'</label>'+hint+ctl+'</div>';
}
function collect(){const v={};document.querySelectorAll("[data-f]").forEach(el=>{v[el.dataset.f]=el.value;});return v;}
function missingReq(v){const miss=[];ROLES[ROLE].groups.forEach(g=>g.fields.forEach(f=>{if(f.req&&!(v[f.id]||"").trim())miss.push(f.label);}));return miss;}
function fileBase(v){return sanitize(v.title)||"未命名技法";}

function renderChooser(){
  document.getElementById("sub").textContent="选择你的岗位";
  document.getElementById("wrap").innerHTML=
    '<div class="banner">每个岗位一份专属表单：只露你这岗要填的字段。填完一键复制 / 下载 / 在 Obsidian 创建。</div><div class="chooser">'+
    Object.keys(ROLES).map(k=>{const r=ROLES[k];return '<a href="?role='+k+'"><div class="big" style="color:'+r.accent+'">'+esc(r.name)+'</div><div class="d">'+esc(r.intro)+'</div></a>';}).join("")+
    '</div>';
}
function renderForm(){
  const r=ROLES[ROLE];
  document.getElementById("ttl").innerHTML='工作技能沉淀 · 填报 <span class="pill" style="background:'+r.accent+'">'+esc(r.name)+'</span>';
  document.getElementById("sub").textContent=r.intro;
  const groupsHTML=r.groups.map(g=>'<fieldset><legend>'+esc(g.legend)+'</legend>'+g.fields.map(fieldHTML).join("")+'</fieldset>').join("");
  document.getElementById("wrap").innerHTML=
    '<div class="banner">'+(r.banner||esc(r.intro))+'</div>'+
    '<div class="formwrap">'+
      '<form id="form" autocomplete="off">'+groupsHTML+'</form>'+
      '<div class="right"><div class="pvcard">'+
        '<div class="pvhead"><div><b>预览</b> <span style="font-size:11px;color:var(--muted)">实时生成 · 本页不写盘</span>'+
          '<div class="fname" id="fname"></div></div>'+
          '<div class="actions">'+
            '<button type="button" id="btnCopy">📋 复制</button>'+
            '<button type="button" id="btnDl">⬇ 下载 .md</button>'+
            '<button type="button" class="primary" id="btnObs" title="由 Obsidian 在你自己的 Drafts 里创建该卡">⤓ 在 Obsidian 创建</button>'+
          '</div></div>'+
        '<div id="missing"></div>'+
        '<pre id="pv"></pre>'+
      '</div></div>'+
    '</div>';
  const d=document.getElementById("f_date"); if(d&&!d.value)d.value=META.today;
  const form=document.getElementById("form");
  form.addEventListener("input",update); form.addEventListener("change",update);
  document.getElementById("btnCopy").onclick=onCopy;
  document.getElementById("btnDl").onclick=onDownload;
  document.getElementById("btnObs").onclick=onObsidian;
  update();
}
function update(){
  const v=collect();
  const md=ROLES[ROLE].build(v);
  document.getElementById("pv").textContent=md;
  document.getElementById("fname").textContent="20_Members/"+(v.author||"{你}")+"/Drafts/工作技能沉淀/"+fileBase(v)+".md";
  const miss=missingReq(v);
  const mb=document.getElementById("missing");
  mb.className=miss.length?"missing":"ok-note";
  mb.innerHTML=miss.length?("还差必填：<b>"+miss.map(esc).join("、")+"</b>"):"✓ 必填齐全，可一键创建。";
  document.getElementById("btnObs").disabled=miss.length>0||!(v.author||"").trim()||!(v.title||"").trim();
}
function toast(id,txt){const b=document.getElementById(id);const o=b.textContent;b.textContent=txt;setTimeout(()=>b.textContent=o,1400);}
function onCopy(){navigator.clipboard.writeText(ROLES[ROLE].build(collect())).then(()=>toast("btnCopy","已复制 ✓"),()=>alert("复制失败，请手动选中预览框复制。"));}
function onDownload(){
  const v=collect();const blob=new Blob([ROLES[ROLE].build(v)],{type:"text/markdown;charset=utf-8"});
  const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=fileBase(v)+".md";
  document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),3000);
}
function onObsidian(){
  const v=collect();const md=ROLES[ROLE].build(v);
  const path="20_Members/"+v.author+"/Drafts/工作技能沉淀/"+fileBase(v);
  let url="obsidian://new?file="+encodeURIComponent(path)+"&content="+encodeURIComponent(md);
  if(META.vault_name) url+="&vault="+encodeURIComponent(META.vault_name);
  if(url.length>7000){ if(!confirm("内容较长，个别系统对 obsidian:// 链接长度有限制、可能截断。建议改用「复制」或「下载」。仍要尝试在 Obsidian 创建吗？")) return; }
  location.href=url;
}
async function init(){
  try{ META=await (await fetch("/api/meta")).json(); }
  catch(e){ document.getElementById("wrap").innerHTML='<div class="banner">连不上 /api/meta，请确认工作台服务在运行。</div>'; return; }
  document.getElementById("roster").innerHTML=(META.roster||[]).map(a=>'<option value="'+escAttr(a)+'">').join("");
  document.getElementById("foot").innerHTML="库："+esc(META.vault_name)+" · 本页只生成卡片、<b>不写盘</b> · 「在 Obsidian 创建」由 Obsidian 落到 20_Members/{你}/Drafts/工作技能沉淀/";
  ROLE=new URLSearchParams(location.search).get("role");
  if(!ROLES[ROLE]) renderChooser(); else renderForm();
}
init();
</script>
</body>
</html>
"""

# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(data)
        except BrokenPipeError:
            pass

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            self._send(200, HTML_PAGE, "text/html; charset=utf-8")
        elif path in ("/fill", "/fill/", "/fill.html"):
            self._send(200, FORM_PAGE, "text/html; charset=utf-8")
        elif path == "/api/data":
            try:
                payload = build_payload()
                self._send(200, json.dumps(payload, ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        elif path == "/api/meta":
            try:
                self._send(200, json.dumps(build_meta(), ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        else:
            self._send(404, "not found", "text/plain; charset=utf-8")

    def log_message(self, format, *args):
        pass  # 安静

def main():
    if not MEMBERS_DIR.exists():
        print(f"[!] 找不到 20_Members（VAULT_ROOT={VAULT_ROOT}）。用 VAULT_ROOT=/path python3 server.py 指定。")
        sys.exit(1)
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    n = len(scan_cards())
    print("┏━━ 工作技能沉淀 · 工作台 ━━━━━━━━━━━━━━━━━━━━")
    print(f"┃ vault : {VAULT_ROOT}")
    print(f"┃ 卡片  : 实时扫描到 {n} 张（含 demo）")
    print(f"┃ 打开  : http://127.0.0.1:{PORT}")
    print("┗━━ Ctrl-C 停止 ━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n停止。")
        srv.shutdown()

if __name__ == "__main__":
    main()
