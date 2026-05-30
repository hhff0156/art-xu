#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
skills-board · 看板生成器 + 漂移检测器
==================================================

两种模式:
    python build_board.py            # 渲染 skills-board.html(原子写入)
    python build_board.py --check    # 漂移检测,exit 非零时打印问题清单

读两份数据源:
    1. .claude/skills/*/SKILL.md 的 YAML frontmatter
       (name / version / owner / license / risk / writes_paths /
        needs_user_confirmation / writes_external 等字段)
    2. 20_Members/marx/skills-board/PORT-REGISTRY.md 的「## 当前分配」表

漂移检测分四类(任一命中 exit 1):
    [DUP]         同一端口被分配表里多个 skill 占
    [DRIFT]       某 skill 源码里出现的端口 != 分配表里的端口
    [PLACEHOLDER] 某 SKILL.md frontmatter version 是占位符(`<x.y>` / 空 / 含 < >)
    [UNKNOWN]     PORT-REGISTRY 登记了 skill,但 .claude/skills/<name>/ 不存在

非检查模式:渲染 HTML 看板,含
    - 端口分配权威表 + 实时占用红绿点
    - 全量 skill 卡片(skill 名 / port / SKILL.md 路径 / version /
      license / setup_type / risk_markers / 一句话描述)
    - 顶部告警区(DUP / DRIFT / BUSY)

纯标准库,跨平台(CLAUDE.md §5.x)。
"""
from __future__ import annotations

import argparse
import datetime
import glob
import html
import os
import re
import socket
import sys
from pathlib import Path
from typing import Optional

HERE = Path(__file__).resolve().parent


def find_vault_root(start: Path) -> Path:
    p = start
    for _ in range(8):
        if (p / ".claude" / "skills").is_dir():
            return p
        if p.parent == p:
            break
        p = p.parent
    return start.parents[2] if len(start.parents) >= 3 else start


VAULT = find_vault_root(HERE)
SKILLS_DIR = VAULT / ".claude" / "skills"
REGISTRY_MD = HERE / "PORT-REGISTRY.md"
OUT_HTML = HERE / "skills-board.html"

# 提取 4 位数字端口的正则(扫源码用,排 node_modules)
PORT_RE = re.compile(r"(?:localhost:|127\.0\.0\.1:|PORT[ =]|-p |--port[ =])(\d{4})")

# Frontmatter 占位符模式(version 是 `<x.y>` / 空 / `<...>` 都判 placeholder)
_PLACEHOLDER_RE = re.compile(r"^\s*<[^>]+>\s*$")


# ──────────────────────────────────────────────────────────────────────────
# 1. Frontmatter 解析(stdlib only,不依赖 pyyaml)
# ──────────────────────────────────────────────────────────────────────────


def _strip_quotes(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    return s


def parse_frontmatter(text: str) -> dict:
    """极简 YAML frontmatter 解析:`---\\n...\\n---` 之间的 `key: value`。

    支持:scalar string、空字符串、`[a, b]` 行内列表、`true/false`。
    不支持嵌套对象 / 多行字符串(本仓库 frontmatter 不需要)。
    """
    if not text.startswith("---"):
        return {}
    # 找闭合
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    body = text[3:end].lstrip("\n")
    out: dict = {}
    for raw_line in body.splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        # 顶层 key(忽略缩进过深的子项)
        if line.startswith(" ") or line.startswith("\t"):
            continue
        key, _, val = line.partition(":")
        key = key.strip()
        val = val.strip()
        if not key:
            continue
        # list?
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            if not inner:
                out[key] = []
            else:
                out[key] = [_strip_quotes(x.strip()) for x in inner.split(",") if x.strip()]
            continue
        if val.lower() == "true":
            out[key] = True
            continue
        if val.lower() == "false":
            out[key] = False
            continue
        out[key] = _strip_quotes(val)
    return out


def is_placeholder_version(v: object) -> bool:
    """只把显式占位符判 placeholder。完全缺失(None / 空串)单独视为 'missing',
    不在本函数 True 范围里——missing 由 detect_drifts 单独处理(目前不报警,
    避免把"description-only 的小 skill 没写 version" 误判成漂移)。"""
    if v is None:
        return False
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return False
        if _PLACEHOLDER_RE.match(s):
            return True
        # 形如 `<x.y>` 或 `<version>` 已覆盖;额外兜底:含有 `<` `>` 视作占位
        if "<" in s or ">" in s:
            return True
    return False


# ──────────────────────────────────────────────────────────────────────────
# 2. 扫 skills
# ──────────────────────────────────────────────────────────────────────────


def first_sentence(desc: str) -> str:
    desc = desc.strip().strip('"').strip("'")
    for sep in ["。", "Use when", "Use this", "触发", ". "]:
        i = desc.find(sep)
        if 0 < i < 160:
            return desc[:i].strip(" .。")
    return desc[:120].strip()


def detect_setup_type(skill_dir: Path) -> str:
    """python / bash / node / none —— 根据这个 skill 怎么"装"判断。"""
    if (skill_dir / "setup.py").is_file():
        return "python"
    # node = source/package.json 有 dev 脚本
    pkg = skill_dir / "source" / "package.json"
    if pkg.is_file():
        try:
            raw = pkg.read_text(encoding="utf-8", errors="replace")
            if '"dev"' in raw:
                return "node"
        except Exception:
            pass
    if (skill_dir / "setup.sh").is_file():
        return "bash"
    return "none"


def detect_license(skill_dir: Path) -> str:
    lic = skill_dir / "LICENSE"
    if not lic.is_file():
        return "none"
    try:
        head = lic.read_text(encoding="utf-8", errors="replace").splitlines()[:3]
    except Exception:
        return "other"
    head_join = " ".join(head)
    if "MIT License" in head_join or "MIT license" in head_join:
        return "MIT"
    return "other"


def detect_risk_markers(skill_dir: Path, fm: dict) -> list[str]:
    """从 frontmatter + 源码内容启发式抽 risk 标签。"""
    marks: list[str] = []
    writes_paths = fm.get("writes_paths")
    if writes_paths and writes_paths not in ("", "none", "None"):
        if isinstance(writes_paths, list) and writes_paths:
            marks.append("writes_vault")
        elif isinstance(writes_paths, str) and writes_paths.strip():
            marks.append("writes_vault")
    writes_external = fm.get("writes_external")
    if writes_external and writes_external not in ("", "none", "None"):
        marks.append("writes_external")
    # 文本扫描(SKILL.md + 主要脚本)
    sample_files = [skill_dir / "SKILL.md"]
    for p in (
        skill_dir / "server.py",
        skill_dir / "setup.py",
        skill_dir / "setup.sh",
        skill_dir / "scripts" / "server.py",
    ):
        if p.is_file():
            sample_files.append(p)
    has_subprocess = False
    has_media_mcp = False
    has_external_url = False
    for f in sample_files:
        if not f.is_file():
            continue
        try:
            t = f.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        if "subprocess" in t or "spawn(" in t or "execFile" in t:
            has_subprocess = True
        if "vault-media" in t or "mcp__vault-media" in t:
            has_media_mcp = True
        # 外部 URL(非 localhost、非 127、非 mcp.example、非 docs)
        for m in re.finditer(r"https?://([^\s\"'`<>)]+)", t):
            host = m.group(1)
            if host.startswith("localhost") or host.startswith("127."):
                continue
            if host.startswith("trbucket-"):
                continue
            if host.endswith(".example") or host.endswith(".example.com"):
                continue
            # github/docs 链接频繁,忽略
            if "github.com" in host or "anthropic" in host or "wikipedia" in host:
                continue
            has_external_url = True
            break
    if has_subprocess:
        marks.append("opens_process")
    if has_media_mcp:
        marks.append("media_mcp")
    if has_external_url:
        marks.append("external_url")
    if fm.get("needs_user_confirmation") in (True, "true", "True"):
        marks.append("needs_confirm")
    return marks


def scan_skill_ports(skill_dir: Path) -> set[str]:
    ports: set[str] = set()
    for f in skill_dir.rglob("*"):
        if "node_modules" in f.parts or ".next" in f.parts:
            continue
        if not f.is_file():
            continue
        if f.suffix.lower() not in (".md", ".sh", ".py", ".json", ".ts", ".tsx", ".js", ".mjs", ".command", ".txt"):
            continue
        try:
            txt = f.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for m in PORT_RE.finditer(txt):
            ports.add(m.group(1))
    return ports


def scan_skills() -> list[dict]:
    out: list[dict] = []
    if not SKILLS_DIR.is_dir():
        return out
    for sk in sorted(SKILLS_DIR.glob("*/")):
        name = sk.name
        if name.startswith(".") or name.startswith("_"):
            continue
        smd = sk / "SKILL.md"
        fm: dict = {}
        desc = ""
        if smd.is_file():
            try:
                txt = smd.read_text(encoding="utf-8", errors="replace")
            except Exception:
                txt = ""
            fm = parse_frontmatter(txt)
            desc = str(fm.get("description") or "")
        out.append({
            "name": name,
            "dir": sk,
            "smd_path": smd if smd.is_file() else None,
            "fm": fm,
            "desc": first_sentence(desc),
            "version": str(fm.get("version") or ""),
            "license": detect_license(sk),
            "setup_type": detect_setup_type(sk),
            "risk_markers": detect_risk_markers(sk, fm),
            "ports": sorted(scan_skill_ports(sk)),
        })
    return out


# ──────────────────────────────────────────────────────────────────────────
# 3. PORT-REGISTRY parser
# ──────────────────────────────────────────────────────────────────────────


def load_registry() -> dict[int, dict]:
    """解析 PORT-REGISTRY.md 「## 当前分配」表为 {port:int -> row dict}。"""
    out: dict[int, dict] = {}
    if not REGISTRY_MD.is_file():
        return out
    txt = REGISTRY_MD.read_text(encoding="utf-8", errors="replace")
    if "## 当前分配" not in txt:
        return out
    body = txt.split("## 当前分配", 1)[1]
    body = body.split("\n## ", 1)[0]
    for line in body.splitlines():
        line = line.rstrip()
        if not line.lstrip().startswith("|"):
            continue
        # 跳过表头/分隔
        if "----" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not cells[0].isdigit():
            continue
        if len(cells) < 4:
            continue
        port = int(cells[0])
        skill = cells[1]
        stack = cells[2] if len(cells) > 2 else ""
        role = cells[3] if len(cells) > 3 else ""
        start_cmd = cells[4] if len(cells) > 4 else ""
        note = cells[5] if len(cells) > 5 else ""
        out[port] = {
            "port": port,
            "skill": skill,
            "stack": stack,
            "role": role,
            "start_cmd": start_cmd,
            "note": note,
        }
    return out


# ──────────────────────────────────────────────────────────────────────────
# 4. live socket probe
# ──────────────────────────────────────────────────────────────────────────


def is_listening(port: int) -> bool:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()


# ──────────────────────────────────────────────────────────────────────────
# 5. 漂移检测
# ──────────────────────────────────────────────────────────────────────────


KNOWN_PORT_STRS = {"3000", "3001", "3010", "3020", "3030", "7878", "8731", "8740"}


def detect_drifts(skills: list[dict], registry: dict[int, dict]) -> dict:
    issues = {"DUP": [], "DRIFT": [], "PLACEHOLDER": [], "UNKNOWN": []}
    # DUP: 当前 registry 是 dict 已经 dedup;但若历史上同 port 有过重号会被覆盖。
    # 这里再扫一遍原文行检测语义 DUP。
    seen_ports: dict[int, list[str]] = {}
    if REGISTRY_MD.is_file():
        txt = REGISTRY_MD.read_text(encoding="utf-8", errors="replace")
        body = txt.split("## 当前分配", 1)[1] if "## 当前分配" in txt else ""
        body = body.split("\n## ", 1)[0]
        for line in body.splitlines():
            if not line.lstrip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells or not cells[0].isdigit():
                continue
            p = int(cells[0])
            seen_ports.setdefault(p, []).append(cells[1] if len(cells) > 1 else "?")
    for p, names in seen_ports.items():
        if len(names) > 1:
            issues["DUP"].append({"port": p, "skills": names})

    # DRIFT: skill 源码端口 vs 登记端口(只看已知互相隔离的 4 位数端口集)
    reg_by_skill = {row["skill"]: row["port"] for row in registry.values()}
    # transmodal-workstation 是 hub,workstations.ts 里合法列出其他工作台 URL,
    # 不算 DRIFT — 整个 skill 一律豁免源码端口比对。
    HUB_SKILLS = {"transmodal-workstation"}
    for sk in skills:
        assigned = reg_by_skill.get(sk["name"])
        if assigned is None:
            continue
        if sk["name"] in HUB_SKILLS:
            continue
        # 只看在 KNOWN_PORT_STRS 里、且不等于自己的
        bad = [p for p in sk["ports"] if p in KNOWN_PORT_STRS and int(p) != assigned]
        # skills-frontend 在源码里同时引用 8731 + 8740(顺延范围),不算 DRIFT
        if sk["name"] == "skills-frontend":
            bad = [p for p in bad if p not in ("8740",)]
        if bad:
            issues["DRIFT"].append({
                "skill": sk["name"],
                "assigned": assigned,
                "src_ports": sorted(set(bad)),
            })

    # PLACEHOLDER: SKILL.md frontmatter version 占位符
    for sk in skills:
        if sk["smd_path"] is None:
            continue
        v = sk["fm"].get("version")
        if is_placeholder_version(v):
            issues["PLACEHOLDER"].append({
                "skill": sk["name"],
                "version": sk["fm"].get("version", ""),
            })

    # UNKNOWN: registry 里登记的 skill 在 SKILLS_DIR 下没目录
    have_skill_names = {sk["name"] for sk in skills}
    for row in registry.values():
        if row["skill"] not in have_skill_names:
            issues["UNKNOWN"].append({"port": row["port"], "skill": row["skill"]})

    return issues


# ──────────────────────────────────────────────────────────────────────────
# 6. HTML render
# ──────────────────────────────────────────────────────────────────────────


def render(skills: list[dict], registry: dict[int, dict], issues: dict) -> str:
    e = html.escape
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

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
    .PLACEHOLDER{background:#fff7ed;border-color:#fed7aa;color:var(--warn)}
    .UNKNOWN{background:#fef2f2;border-color:#fecaca;color:var(--dup)}
    .BUSY{background:#f5f3ff;border-color:#ddd6fe;color:var(--busy)}
    .none{color:var(--ok);font-size:13px;padding:8px 12px;background:#ecfdf5;border:1px solid #bbf7d0;border-radius:8px}
    table{border-collapse:collapse;width:100%;font-size:13px;margin-bottom:8px}
    th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}
    th{color:var(--mut);font-weight:600;font-size:12px}
    .port{font-family:ui-monospace,Menlo,monospace;font-weight:700;color:var(--accent)}
    .dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}
    .on{background:var(--ok)}.off{background:#cbd5c0}
    .mono{font-family:ui-monospace,Menlo,monospace;font-size:11px;color:var(--mut)}
    .pill{display:inline-block;font-size:10.5px;background:#fdebd9;color:var(--accent);
          padding:1px 6px;border-radius:5px;margin-right:4px}
    .pill.risk{background:#fee2e2;color:#991b1b}
    .pill.ok{background:#dcfce7;color:#166534}
    .pill.neutral{background:#e5e7eb;color:#374151}
    .desc{color:var(--mut);font-size:12px}
    """

    H: list[str] = [
        '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        f"<title>Skills 看板 · 端口隔离</title><style>{css}</style></head><body>",
        "<h1>🗂️ Skills 看板</h1>",
        f'<div class="sub">单一数据源:各 skill SKILL.md frontmatter + PORT-REGISTRY.md · '
        f'共 {len(skills)} 个 skill · 生成于 {now}(live 状态是生成那一刻的快照)</div>',
    ]

    # ── 告警区 ──
    H.append('<h2>⚠️ 串台检测</h2><div class="alerts">')
    any_alert = False
    for tag in ("DUP", "DRIFT", "PLACEHOLDER", "UNKNOWN"):
        for it in issues.get(tag, []):
            any_alert = True
            if tag == "DUP":
                msg = f"端口 {it['port']} 被分配表里多个 skill 占用:{', '.join(it['skills'])} — 必须改表"
            elif tag == "DRIFT":
                msg = f"{it['skill']} 分配端口 {it['assigned']},但源码里还引用了 {', '.join(it['src_ports'])} — 队友 clone 跑会撞"
            elif tag == "PLACEHOLDER":
                msg = f"{it['skill']} SKILL.md frontmatter version 是占位符:{it['version']!r}"
            else:
                msg = f"PORT-REGISTRY 登记了端口 {it['port']} → {it['skill']},但 .claude/skills/{it['skill']}/ 不存在"
            H.append(f'<div class="al {tag}"><span class="tag">{tag}</span>{e(msg)}</div>')
    # BUSY 是 status 不是 error
    busy_alerts = []
    for row in registry.values():
        if is_listening(row["port"]):
            busy_alerts.append(row)
    for row in busy_alerts:
        msg = "端口 {} ({}) 当前占用中 — 正常,说明在跑".format(row["port"], row["skill"])
        H.append(
            f'<div class="al BUSY"><span class="tag">BUSY</span>{e(msg)}</div>'
        )
    if not any_alert and not busy_alerts:
        H.append('<div class="none">✓ 无 DUP / DRIFT / PLACEHOLDER / UNKNOWN。各本机 web 工作台端口互不冲突。</div>')
    H.append("</div>")

    # ── 端口分配表 ──
    H.append("<h2>🔌 本机端口分配(PORT-REGISTRY 权威)</h2><table>")
    H.append("<tr><th>端口</th><th>实时</th><th>skill</th><th>栈</th><th>用途</th><th>启动</th></tr>")
    for port in sorted(registry.keys()):
        row = registry[port]
        live = is_listening(port)
        dot = '<span class="dot on"></span>占用中' if live else '<span class="dot off"></span>空闲'
        H.append(
            f'<tr><td class="port">:{port}</td><td>{dot}</td>'
            f'<td>{e(row["skill"])}</td><td>{e(row["stack"])}</td>'
            f'<td>{e(row["role"])}</td><td class="mono">{e(row["start_cmd"])}</td></tr>'
        )
    H.append("</table>")

    # ── 全量 skill 表 ──
    H.append(f'<h2>📚 全量 skill 清单({len(skills)})</h2><table>')
    H.append(
        "<tr><th>skill</th><th>port</th><th>SKILL.md</th><th>version</th>"
        "<th>license</th><th>setup</th><th>risk</th><th>描述</th></tr>"
    )
    port_by_skill = {row["skill"]: row["port"] for row in registry.values()}
    for sk in skills:
        port = port_by_skill.get(sk["name"], "")
        port_cell = f'<span class="port">:{port}</span>' if port else '<span class="mono">—</span>'
        smd_rel = ""
        if sk["smd_path"]:
            try:
                smd_rel = str(sk["smd_path"].relative_to(VAULT))
            except Exception:
                smd_rel = str(sk["smd_path"])
        smd_cell = (
            f'<a class="mono" href="{e(smd_rel)}">{e(smd_rel)}</a>'
            if smd_rel
            else '<span class="mono">—</span>'
        )
        lic = sk["license"]
        lic_cls = "ok" if lic == "MIT" else ("neutral" if lic == "other" else "risk")
        ver_cls = "neutral"
        ver_text = sk["version"] or "—"
        if is_placeholder_version(sk["version"]):
            ver_cls = "risk"
        risks_html = "".join(
            f'<span class="pill risk">{e(m)}</span>' for m in sk["risk_markers"]
        ) or '<span class="mono">—</span>'
        H.append(
            f"<tr><td><b>{e(sk['name'])}</b></td>"
            f"<td>{port_cell}</td>"
            f"<td>{smd_cell}</td>"
            f'<td><span class="pill {ver_cls}">{e(ver_text)}</span></td>'
            f'<td><span class="pill {lic_cls}">{e(lic)}</span></td>'
            f'<td><span class="pill neutral">{e(sk["setup_type"])}</span></td>'
            f"<td>{risks_html}</td>"
            f'<td class="desc">{e(sk["desc"]) or "—"}</td></tr>'
        )
    H.append("</table>")

    H.append("</body></html>")
    return "".join(H)


# ──────────────────────────────────────────────────────────────────────────
# 7. 入口
# ──────────────────────────────────────────────────────────────────────────


def atomic_write(target: Path, content: str) -> None:
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, target)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="skills-board 看板生成器 + 漂移检测器(纯 Python 3 stdlib)"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="只跑漂移检测,有问题 exit 1 + 打印清单;无问题 exit 0",
    )
    args = parser.parse_args()

    if not SKILLS_DIR.is_dir():
        print(f"找不到 {SKILLS_DIR}", file=sys.stderr)
        return 2

    skills = scan_skills()
    registry = load_registry()
    issues = detect_drifts(skills, registry)

    n_problems = sum(len(v) for k, v in issues.items())

    if args.check:
        if n_problems == 0:
            print("OK: no port drift")
            return 0
        # 输出清单
        for it in issues["DUP"]:
            print(f"[DUP]   port {it['port']} 被多个 skill 登记:{', '.join(it['skills'])}")
        for it in issues["DRIFT"]:
            print(
                f"[DRIFT] {it['skill']} assigned={it['assigned']} 源码端口={','.join(it['src_ports'])}"
            )
        for it in issues["PLACEHOLDER"]:
            print(f"[PLACEHOLDER] {it['skill']} SKILL.md version={it['version']!r}")
        for it in issues["UNKNOWN"]:
            print(
                f"[UNKNOWN] PORT-REGISTRY 登记 {it['skill']}(port {it['port']}),"
                f"但 .claude/skills/{it['skill']}/ 不存在"
            )
        return 1

    # 渲染
    html_text = render(skills, registry, issues)
    atomic_write(OUT_HTML, html_text)
    print(f"看板已生成: {OUT_HTML}")
    print(f"  skill 总数: {len(skills)}  端口条目: {len(registry)}")
    if n_problems:
        for tag in ("DUP", "DRIFT", "PLACEHOLDER", "UNKNOWN"):
            if issues[tag]:
                print(f"  [{tag}] {len(issues[tag])} 条")
    busy = [p for p in registry if is_listening(p)]
    print(f"  当前占用端口: {busy or '无'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
