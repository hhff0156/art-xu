#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
evolve.py · 逼一个 skill 进化(攒批 → 三模型评委会 → 提案 → 等人审)

闸②:本脚本**只产出提案**(skill diff + 回归测试建议),**不改 skill 本体**。
默认走远程 score-mcp 的 improve_skill 工具(无需本地 apiyi key,用 .claude/mcp.json 的 vmcp token)。

用法:
  python3 evolve.py <skill名> [--skill-file 路径/SKILL.md] [--min 3] [--no-memory]
流程:
  读 skill 全文 + 队列里 status:queued 的 field reports + 进化记忆
   → improve_skill(三模型各评各的)
   → 写「进化提案-记录」到 队列/{skill}/提案/进化提案-{日期}.md
   → 更新 记忆/evolver-{skill}.MEMORY.md(反复弱项,Hermes 格式)
  人审提案后,手动改 skill + 把回归测试存进 队列/{skill}/evals/(见 SOP)。
"""
import os, sys, json, argparse, datetime, ssl, urllib.request, pathlib, re
from collections import Counter

BASE = pathlib.Path(__file__).resolve().parent.parent     # 平台层-skill进化-Hermes/
DIMS = ["触发准确", "流程完备", "输出正确", "鲁棒性", "清晰可执行", "护栏与安全"]
SEC = "§"
MEM_CAP = 2200


def ssl_context():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        pass
    for caf in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
        if os.path.exists(caf):
            try:
                return ssl.create_default_context(cafile=caf)
            except Exception:
                continue
    return ssl.create_default_context()


_SSL = ssl_context()


def find_mcp_config():
    start = [pathlib.Path.cwd(), *pathlib.Path.cwd().parents,
             pathlib.Path(__file__).resolve(), *pathlib.Path(__file__).resolve().parents]
    for b in start:
        f = b / ".claude" / "mcp.json"
        if f.exists():
            try:
                cfg = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            sv = cfg.get("mcpServers", {})
            if "score-mcp" in sv:
                return sv["score-mcp"]["url"], sv["score-mcp"]["headers"]["Authorization"]
            if "vault-media" in sv:
                return sv["vault-media"]["url"].rsplit("/", 1)[0] + "/score", sv["vault-media"]["headers"]["Authorization"]
    sys.exit("✗ 找不到 .claude/mcp.json(需含 score-mcp 或 vault-media 的 Bearer token)。")


def mcp_improve(url, auth, skill_text, skill_name, reports, rubric, memory):
    H = {"Authorization": auth, "Content-Type": "application/json",
         "Accept": "application/json, text/event-stream"}

    def post(payload, sid=None, timeout=300):
        h = dict(H)
        if sid:
            h["mcp-session-id"] = sid
        req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=h)
        return urllib.request.urlopen(req, timeout=timeout, context=_SSL)

    r = post({"jsonrpc": "2.0", "id": 1, "method": "initialize",
              "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                         "clientInfo": {"name": "evolve.py", "version": "1"}}}, timeout=30)
    sid = r.headers.get("mcp-session-id"); r.read()
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid=sid, timeout=30).read()
    args = {"skill_text": skill_text, "skill_name": skill_name,
            "reports": reports, "rubric": rubric, "memory": memory}
    body = post({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                 "params": {"name": "improve_skill", "arguments": args}}, sid=sid, timeout=300).read().decode("utf-8", "replace")
    result = None
    for line in body.splitlines():
        if line.startswith("data:"):
            try:
                o = json.loads(line[5:].strip())
            except Exception:
                continue
            if o.get("id") == 3 and "result" in o:
                result = o["result"]; break
    if not result:
        sys.exit("✗ 远程返回无法解析:" + body[:300])
    sc = (result.get("structuredContent") or {}).get("critiques")
    if sc is None:
        for c in result.get("content", []):
            if c.get("type") == "text":
                try:
                    sc = json.loads(c["text"]).get("critiques"); break
                except Exception:
                    pass
    order = {"Opus": 0, "GPT": 1, "Gemini": 2}
    return sorted(sc or [], key=lambda x: order.get(x.get("seat"), 9))


def find_skill_text(name, override):
    if override:
        return pathlib.Path(override).read_text(encoding="utf-8"), str(override)
    cands = [pathlib.Path.cwd() / ".claude" / "skills" / name / "SKILL.md",
             pathlib.Path.home() / ".claude" / "skills" / name / "SKILL.md"]
    # 也找 vault 根的 .claude/skills
    for b in pathlib.Path(__file__).resolve().parents:
        cands.append(b / ".claude" / "skills" / name / "SKILL.md")
    for c in cands:
        if c.exists():
            return c.read_text(encoding="utf-8"), str(c)
    sys.exit(f"✗ 找不到 skill「{name}」的 SKILL.md。用 --skill-file 指定路径。\n  试过:{[str(c) for c in cands[:3]]}")


def load_queue(name):
    qdir = BASE / "队列" / name / "field-reports"
    reports = []
    for f in sorted(qdir.glob("*.md")) if qdir.exists() else []:
        t = f.read_text(encoding="utf-8")
        if re.search(r"status:\s*resolved", t):
            continue
        reports.append((f.name, t))
    return reports


# ── 记忆(Hermes 格式;反复弱项 = 进化时务必复核)──
def mem_paths(name):
    d = BASE / "记忆"
    return d / f"evolver-{name}.MEMORY.md", d / f"evolver-{name}.detail.json"


def comp(cr):
    """综合 = 六维之和(/60),由 per-dim 确定性算出,不信模型自报的 composite。"""
    vals = [v for v in (cr or {}).get("scores", {}).values() if isinstance(v, (int, float))]
    return sum(vals) if vals else None


def weak_dims(critiques):
    out = []
    for d in DIMS:
        vals = [(c.get("critique") or {}).get("scores", {}).get(d) for c in critiques]
        vals = [v for v in vals if isinstance(v, (int, float))]
        if vals and sum(vals) / len(vals) < 7:
            out.append(d)
    return out


def update_memory(name, critiques, n_reports):
    md_p, dj_p = mem_paths(name)
    detail = {"skill": name, "rounds": []}
    if dj_p.exists():
        try:
            detail = json.loads(dj_p.read_text(encoding="utf-8"))
        except Exception:
            pass
    comps = [comp(c.get("critique")) for c in critiques]
    detail["rounds"].append({"date": datetime.date.today().isoformat(),
                             "reports": n_reports, "composites": comps,
                             "weak_dims": weak_dims(critiques)})
    wc = Counter(d for r in detail["rounds"] for d in r.get("weak_dims", []))
    recurring = sorted([d for d, k in wc.items() if k >= 2])
    md_p.parent.mkdir(parents=True, exist_ok=True)
    dj_p.write_text(json.dumps(detail, ensure_ascii=False, indent=2), encoding="utf-8")
    head = [f"[skill进化记忆·{name}] 三模型评委会累积·进化时复核"]
    if recurring:
        head.append("反复弱项(≥2 轮·务必确认已修):" + "、".join(recurring))
    lines = [f"{r['date']} 第{i+1}轮 {r['reports']}报告 综合{r.get('composites')} "
             + ("弱:" + "、".join(r["weak_dims"]) if r.get("weak_dims") else "无明显弱维")
             for i, r in enumerate(detail["rounds"])]
    while lines and len("\n".join(SEC + " " + e for e in head + lines)) > MEM_CAP:
        lines.pop(0)
    md_p.write_text("\n".join(SEC + " " + e for e in head + lines), encoding="utf-8")
    return md_p, recurring


def write_proposal(name, skill_path, reports, critiques):
    today = datetime.date.today().isoformat()
    L = [f"---", "文档类型: skill进化提案", f"skill: \"{name}\"", f"date: \"{today}\"",
         f"基于报告: \"{len(reports)} 条\"", "评委: [Opus 4.7, GPT-5.5, Gemini 3.1 Pro]",
         "status: \"待人审\"", "tags: [skill进化, 进化提案]", "---", "",
         f"# {name} · 进化提案 · {today}", "",
         "> 三模型各自独立逼问的产物。**草稿,非改动**——采纳与落地由维护者 review。标准见 [[evals规范]]。", "",
         f"- skill 文件:`{skill_path}`",
         f"- 纳入报告:{', '.join(n for n, _ in reports) or '(无)'}", "",
         "## 1. 三家效果分(各打各的,不聚合)", "",
         "| 维度(0–10) | Opus | GPT | Gemini |", "|---|---|---|---|"]
    cmap = {c.get("seat"): (c.get("critique") or {}) for c in critiques}
    for d in DIMS:
        L.append("| " + d + " | " + " | ".join(str(cmap.get(s, {}).get("scores", {}).get(d, "—")) for s in ("Opus", "GPT", "Gemini")) + " |")
    L.append("| **综合/60** | " + " | ".join(f"**{comp(cmap.get(s, {})) if comp(cmap.get(s, {})) is not None else '—'}**" for s in ("Opus", "GPT", "Gemini")) + " |")
    L.append("")
    for c in critiques:
        cr = c.get("critique")
        L.append(f"### {c.get('seat')} · {c.get('model')}")
        if not cr:
            L += ["⚠ 未能解析,原始返回:", "```", str(c.get("raw"))[:1200], "```", ""]
            continue
        L.append(f"- **为什么不是 10 / 怎么到 10**:{cr.get('why_not_10','')}")
        L.append("- 改法:")
        for e in cr.get("edits", []):
            L.append(f"  - 〔{e.get('from_report','通用')}〕**{e.get('target','')}** → {e.get('change','')}")
        L.append("- 建议回归测试:")
        for t in cr.get("regression_tests", []):
            asrt = t.get("assert")
            L.append(f"  - assert: `{asrt}`" + (f" / 语义:{t.get('semantic')}" if t.get("semantic") else "") + f"（来源:{t.get('from_report','')}）")
        L.append(f"- 一句话:{cr.get('summary','')}")
        L.append("")
    L += ["## 2. 人审 + triage(维护者填)",
          "> 三家都点的改法=高优先级;只一家点的存疑。每条采纳必须配一条回归测试。", "",
          "| 改法 | 判定(skill锅/用户/模型天花板) | 处理 | 回归测试已写 |", "|---|---|---|---|",
          "|  |  |  | ☐ |", "",
          "## 3. 落地签字", "- 维护者:@____  日期:____",
          "- 结论:已落地(版本→v_._)/ 部分采纳 / 驳回",
          "- skill-board 版本日志已更新 ☐ / 对应 reports 改 resolved ☐", ""]
    out = BASE / "队列" / name / "提案" / f"进化提案-{today}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("--skill-file", default=None)
    ap.add_argument("--min", type=int, default=3, help="队列攒够多少条才跑(闸①);--min 1 可强制")
    ap.add_argument("--no-memory", action="store_true")
    a = ap.parse_args()

    skill_text, skill_path = find_skill_text(a.skill, a.skill_file)
    reports = load_queue(a.skill)
    if len(reports) < a.min:
        sys.exit(f"队列只有 {len(reports)} 条(< --min {a.min})。攒够再跑,或 --min {len(reports) or 1} 强制。")

    md_p, _ = mem_paths(a.skill)
    memory = md_p.read_text(encoding="utf-8") if (md_p.exists() and not a.no_memory) else ""
    rubric_f = BASE / "evals规范.md"
    rubric = rubric_f.read_text(encoding="utf-8") if rubric_f.exists() else ""
    reports_blob = "\n\n".join(f"===== 报告 {n} =====\n{t}" for n, t in reports)

    print(f"skill={a.skill} | 队列 {len(reports)} 条 | skill {len(skill_text)} 字 | 记忆 {'有' if memory else '无'}")
    url, auth = find_mcp_config()
    print(f"远程委托 improve_skill({url}) · 三模型逼问(约 2 分钟)…")
    critiques = mcp_improve(url, auth, skill_text, a.skill, reports_blob, rubric, memory)
    for c in critiques:
        cr = c.get("critique")
        print(f"  [{c.get('seat')}] {c.get('model')} {'✓' if cr else '✗'} 综合={(cr or {}).get('composite','—')}")

    out = write_proposal(a.skill, skill_path, reports, critiques)
    print(f"📝 提案已写(待人审):{out}")
    if not a.no_memory:
        mp, recurring = update_memory(a.skill, critiques, len(reports))
        print(f"🧠 进化记忆已更新:{mp}" + (f"(反复弱项:{'、'.join(recurring)})" if recurring else ""))
    print("⚠ 闸②:本脚本不改 skill。请维护者 review 提案后,按 SOP §4 手动落地 + 写回归测试。")


if __name__ == "__main__":
    main()
