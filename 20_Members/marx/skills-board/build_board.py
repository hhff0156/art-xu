#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
skills-board · 看板生成器
- 扫 .claude/skills/*/SKILL.md -> 全量 skill 清单(name + 一句话用途 + 源码里出现的端口)
- 读 PORT-REGISTRY.md 表 -> 权威 端口->skill 分配
- socket 探测每个权威端口当前是否被占用(live)
- 检测三类串台:
    [DUP]   两个权威条目占同一端口
    [DRIFT] 某 skill 源码引用的端口 != 它在分配表里的端口(队友 clone 跑 npm run dev 会撞)
    [BUSY]  权威端口当前被占(只是状态,不一定是错)
- 生成 skills-board.html(可直接 file:// 打开)

纯标准库,跨平台(CLAUDE.md §5.x)。用法:
    python build_board.py            # 在本目录或任意目录跑,自动定位 vault 根
"""
import os, re, sys, glob, html, socket, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
# 从本文件向上找 vault 根(含 .claude/skills)
def find_vault_root(start: Path) -> Path:
    p = start
    for _ in range(8):
        if (p / ".claude" / "skills").is_dir():
            return p
        if p.parent == p:
            break
        p = p.parent
    # 兜底:本仓库已知结构 marx/skills-board -> 上三级
    return start.parents[2] if len(start.parents) >= 3 else start

VAULT = find_vault_root(HERE)
SKILLS_DIR = VAULT / ".claude" / "skills"
REGISTRY_MD = HERE / "PORT-REGISTRY.md"
OUT_HTML = HERE / "skills-board.html"

PORT_RE = re.compile(r'(?:localhost:|127\.0\.0\.1:|PORT[ =]|-p |--port[ =])(\d{4})')

# ---- 1. 扫 skills ----
def first_sentence(desc: str) -> str:
    desc = desc.strip().strip('"')
    # 取第一句(到 。/.  或 触发关键词 之前)
    for sep in ["。", "Use when", "Use this", "触发", ". "]:
        i = desc.find(sep)
        if 0 < i < 160:
            return desc[:i].strip(" .。")
    return desc[:120].strip()

def scan_skills():
    out = []
    for sk in sorted(SKILLS_DIR.glob("*/")):
        name = sk.name
        smd = sk / "SKILL.md"
        desc = ""
        if smd.exists():
            txt = smd.read_text(encoding="utf-8", errors="replace")
            m = re.search(r'^description:\s*(.+)$', txt, re.M)
            if m:
                desc = m.group(1)
        # 该 skill 源码里出现的端口(排 node_modules)
        ports = set()
        for f in sk.rglob("*"):
            if "node_modules" in f.parts or not f.is_file():
                continue
            if f.suffix.lower() in (".md", ".sh", ".py", ".json", ".ts", ".tsx", ".js", ".mjs", ".command", ".txt"):
                try:
                    for mm in PORT_RE.finditer(f.read_text(encoding="utf-8", errors="replace")):
                        ports.add(mm.group(1))
                except Exception:
                    pass
        out.append({"name": name, "desc": first_sentence(desc), "ports": sorted(ports)})
    return out

# ---- 2. 解析端口分配表 ----
def parse_registry():
    rows = []
    if not REGISTRY_MD.exists():
        return rows
    txt = REGISTRY_MD.read_text(encoding="utf-8", errors="replace")
    # 只取「## 当前分配」下、表头为 port|skill|... 的那张表
    seg = txt.split("## 当前分配", 1)
    body = seg[1] if len(seg) > 1 else txt
    body = body.split("## ", 1)[0]
    for line in body.splitlines():
        m = re.match(r'\s*\|\s*(\d{4})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|', line)
        if m:
            rows.append({"port": m.group(1), "skill": m.group(2).strip(),
                         "stack": m.group(3).strip(), "role": m.group(4).strip()})
    return rows

# ---- 3. 探测端口 ----
def is_listening(port: int) -> bool:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()

# ---- 4. 组装 + 串台检测 ----
def build():
    skills = scan_skills()
    reg = parse_registry()
    by_skill = {s["name"]: s for s in skills}

    # DUP: 权威表里端口重号
    seen = {}
    dups = []
    for r in reg:
        seen.setdefault(r["port"], []).append(r["skill"])
    for p, names in seen.items():
        if len(names) > 1:
            dups.append((p, names))

    # DRIFT: skill 源码端口 != 分配端口
    reg_by_skill = {r["skill"]: r["port"] for r in reg}
    drifts = []
    for r in reg:
        sk = by_skill.get(r["skill"])
        if not sk:
            continue
        src_ports = [p for p in sk["ports"] if p in {"3000", "3001", "3010", "3020", "3030", "7878", "8731", "8740"}]
        # 漂移:源码出现了别的已分配端口、或出现 3000 但分配的不是 3000
        bad = [p for p in src_ports if p != r["port"]]
        if bad:
            drifts.append({"skill": r["skill"], "assigned": r["port"], "src": sorted(set(bad))})

    # live 探测
    for r in reg:
        r["live"] = is_listening(int(r["port"]))

    return skills, reg, dups, drifts

# ---- 5. 渲染 ----
def render(skills, reg, dups, drifts):
    e = html.escape
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    alerts = []
    for p, names in dups:
        alerts.append(("DUP", f"端口 {p} 被分配表里多个 skill 占用:{', '.join(names)} — 必须改表"))
    for d in drifts:
        alerts.append(("DRIFT", f"{d['skill']} 分配端口 {d['assigned']},但源码里还引用了 {', '.join(d['src'])} — 队友 clone 跑会撞,需同步源码"))
    for r in reg:
        if r["live"]:
            alerts.append(("BUSY", f"端口 {r['port']} ({r['skill']}) 当前正在被占用 — 正常,说明它在跑"))

    # 分类
    def cat(name):
        n = name.lower()
        if name in {r["skill"] for r in reg}:
            return "本机 web 工作台"
        if n.startswith("ip-"):
            return "IP 创作流程"
        if any(k in n for k in ["poster", "video", "movie", "concept", "media", "image", "storyboard", "prompt-craft"]):
            return "媒体生成"
        if any(k in n for k in ["obsidian", "revealjs", "html", "canvas", "mermaid", "excalidraw", "documenter", "readme"]):
            return "文档/可视化"
        if any(k in n for k in ["deploy", "cvm", "alipay", "apikey", "mcp-setup", "bridge", "feishu"]):
            return "部署/集成"
        if any(k in n for k in ["tutor", "scholar"]):
            return "学习"
        if any(k in n for k in ["music", "lyric"]):
            return "音乐/词"
        if any(k in n for k in ["follow-builders", "claude-api", "skill-board", "dependency", "pm-gantt", "mercury", "frontend-design"]):
            return "工具/工程"
        return "其他"

    cats = {}
    for s in skills:
        cats.setdefault(cat(s["name"]), []).append(s)
    order = ["本机 web 工作台", "媒体生成", "IP 创作流程", "文档/可视化", "音乐/词",
             "部署/集成", "学习", "工具/工程", "其他"]

    css = """
    :root{--bg:#faf6ef;--card:#fff;--ink:#2d2a26;--mut:#8b8378;--line:#e7ddcd;
          --accent:#c8742a;--ok:#3a8a5f;--warn:#c2410c;--dup:#b91c1c;--busy:#7c5fb8;}
    *{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
      font-family:-apple-system,"PingFang SC","Segoe UI",sans-serif;padding:28px 32px;line-height:1.5}
    h1{font-size:22px;margin:0 0 4px}.sub{color:var(--mut);font-size:13px;margin-bottom:22px}
    h2{font-size:15px;margin:26px 0 10px;border-bottom:1px solid var(--line);padding-bottom:6px}
    .alerts{display:flex;flex-direction:column;gap:6px;margin-bottom:18px}
    .al{font-size:13px;padding:8px 12px;border-radius:8px;border:1px solid}
    .al .tag{font-weight:700;margin-right:8px;font-size:11px;letter-spacing:.5px}
    .DUP{background:#fef2f2;border-color:#fecaca;color:var(--dup)}
    .DRIFT{background:#fff7ed;border-color:#fed7aa;color:var(--warn)}
    .BUSY{background:#f5f3ff;border-color:#ddd6fe;color:var(--busy)}
    .none{color:var(--ok);font-size:13px;padding:8px 12px;background:#ecfdf5;border:1px solid #bbf7d0;border-radius:8px}
    table{border-collapse:collapse;width:100%;font-size:13px;margin-bottom:8px}
    th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line)}
    th{color:var(--mut);font-weight:600;font-size:12px}
    .port{font-family:ui-monospace,Menlo,monospace;font-weight:700;color:var(--accent)}
    .dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}
    .on{background:var(--ok)}.off{background:#cbd5c0}
    .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px}
    .card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:11px 13px}
    .card b{font-size:13px}.card .d{color:var(--mut);font-size:12px;margin-top:4px}
    .pchip{display:inline-block;font-family:ui-monospace,monospace;font-size:11px;background:#fdebd9;
           color:var(--accent);padding:1px 6px;border-radius:5px;margin-left:6px}
    .count{color:var(--mut);font-weight:400;font-size:13px}
    """

    H = ['<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>Skills 看板 · 端口隔离</title><style>{css}</style></head><body>',
         '<h1>🗂️ Skills 看板 · localhost 端口隔离</h1>',
         f'<div class="sub">单一数据源:PORT-REGISTRY.md · 共 {len(skills)} 个 skill · 生成于 {now}（live 状态是生成那一刻的快照）</div>']

    # 告警区
    H.append('<h2>⚠️ 串台检测</h2><div class="alerts">')
    real = [a for a in alerts if a[0] in ("DUP", "DRIFT")]
    if not real:
        H.append('<div class="none">✓ 无重号、无源码端口漂移。各本机 web 工作台端口互不冲突。</div>')
    for tag, msg in alerts:
        H.append(f'<div class="al {tag}"><span class="tag">{tag}</span>{e(msg)}</div>')
    H.append('</div>')

    # 端口分配表
    H.append('<h2>🔌 本机端口分配（权威）</h2><table>')
    H.append('<tr><th>端口</th><th>实时</th><th>skill</th><th>栈</th><th>用途</th></tr>')
    for r in reg:
        dot = '<span class="dot on"></span>占用中' if r["live"] else '<span class="dot off"></span>空闲'
        H.append(f'<tr><td class="port">:{e(r["port"])}</td><td>{dot}</td>'
                 f'<td>{e(r["skill"])}</td><td>{e(r["stack"])}</td><td>{e(r["role"])}</td></tr>')
    H.append('</table>')

    # 全量 skill 清单
    H.append(f'<h2>📚 全量 skill 清单 <span class="count">({len(skills)})</span></h2>')
    for c in order:
        items = cats.get(c)
        if not items:
            continue
        H.append(f'<h2 style="border:none;color:var(--accent);font-size:14px;margin:18px 0 8px">{e(c)} <span class="count">({len(items)})</span></h2>')
        H.append('<div class="grid">')
        for s in items:
            chips = "".join(f'<span class="pchip">:{e(p)}</span>' for p in s["ports"])
            H.append(f'<div class="card"><b>{e(s["name"])}</b>{chips}<div class="d">{e(s["desc"]) or "—"}</div></div>')
        H.append('</div>')

    H.append('</body></html>')
    return "".join(H)

def main():
    if not SKILLS_DIR.is_dir():
        print(f"找不到 {SKILLS_DIR}", file=sys.stderr)
        sys.exit(1)
    skills, reg, dups, drifts = build()
    OUT_HTML.write_text(render(skills, reg, dups, drifts), encoding="utf-8")
    print(f"看板已生成: {OUT_HTML}")
    print(f"  skill 总数: {len(skills)}  端口条目: {len(reg)}")
    if dups:  print(f"  [DUP] 重号: {dups}")
    if drifts: print(f"  [DRIFT] 源码端口漂移: {drifts}")
    busy = [r['port'] for r in reg if r['live']]
    print(f"  当前占用端口: {busy or '无'}")

if __name__ == "__main__":
    main()
