#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
成稿三模型打分器 (gate2) · 平台层-审稿系统-Hermes

三个异构模型(Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro)各自独立按 成稿打分-rubric-v1.md 打分,
互不通气、不聚合,输出三份独立 scorecard,汇编成一份 打分记录 markdown,并把"反复弱项/校准"
蒸馏进仓库内记忆(随 git 全队共享)。

两种打分通道:
  · 默认 = **远程**:委托已部署的 score-mcp 服务(https://mcp.swgn100k.com/score)。
           成员**无需 apiyi key**,只要 .claude/mcp.json 里的 vmcp Bearer token(与 vault-media 共用)。
  · --local = 本地直连 apiyi(需自备 APIYI_API_KEY,见下)。
无论哪条通道,**记忆的读取/蒸馏/写回都在本地**(留 git、全队共享);远程只承担"调三模型"。

【密钥铁律】本脚本不内嵌任何密钥。--local 时 key 从环境变量 APIYI_API_KEY 读,
或自动从 ~/.hermes/.env 读(chmod 600,仓库外)。脚本本身可安全 push 到 git。

用法:
  # 默认远程(推荐,无需 key,从 vault 根目录跑以便找到 .claude/mcp.json):
  python3 score.py 路径/某故事小说.md --upstream ... --context ... --story 站台 --version 1 --out ...
  # 本地直连(需 key):
  export APIYI_API_KEY=sk-...            # 或写进 ~/.hermes/.env
  python3 score.py --local 路径/某故事小说.md \
      --upstream 路径/某故事鱼骨图.md 路径/某故事写作执行文档.md \
      --context "2-领域 Areas/创作管线方法论/作者品味-跨IP.md" \
      --ip IDB --story 站台 --version 1 \
      --out 路径/站台打分-v1.md

  --upstream  故事级上游(鱼骨图/写执/结构稿审稿),打分必读 anchor
  --context   B·IP 级背景(作者品味-跨IP / lessons 等),帮助校准调性;canon 太大别整篇喂
  --memory    A·记忆文件,默认 仓库内 Hermes成稿打分层/记忆/scorer-{IP}.MEMORY.md
  --no-memory 本次不读写记忆
  --dry-run   不调模型,只打印 prompt 规模(测连通/查装载)

A·记忆(Hermes 格式 · 随仓库全队共享):跨故事累积"反复弱项/校准"到
  仓库内 Hermes成稿打分层/记忆/scorer-{IP}.MEMORY.md(markdown · § 分隔 · ≤2200 字),
  随 git push/pull 流转,成员 pull 即得全队积累;每次打分注入 prompt;逐轮原始分存
  同目录 scorer-{IP}.detail.json。格式对齐真·Hermes,谁跑打分谁 commit 记忆改动。
"""
import os, sys, json, argparse, datetime, pathlib, ssl, urllib.request, urllib.error
import concurrent.futures as cf


def ssl_context():
    """跨机健壮的 CA 解析:certifi → macOS 系统 bundle → 默认。不禁用校验。"""
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        pass
    for caf in ("/etc/ssl/cert.pem", "/usr/local/etc/openssl/cert.pem"):
        if os.path.exists(caf):
            try:
                return ssl.create_default_context(cafile=caf)
            except Exception:
                continue
    return ssl.create_default_context()


_SSL = ssl_context()

# ── 三评委(模型 id = 部署当天 apiyi 上各厂商最强推理档;勿用 Flash/mini 速度档)──
PANEL = [
    ("Opus",   "claude-opus-4-7"),       # Anthropic(深推理可换 claude-opus-4-7-thinking)
    ("GPT",    "gpt-5.5"),               # OpenAI
    ("Gemini", "gemini-3.1-pro-preview"),# Google
]
DIMS = ["结构忠实度", "笔法与声音", "节奏与张力", "人物刻画", "主题与留白", "调性与合规"]

OUT_SCHEMA = """你必须只输出一个 JSON 对象(不要 markdown 代码块、不要任何额外解释),结构严格如下:
{
  "scores":  {"结构忠实度":int, "笔法与声音":int, "节奏与张力":int, "人物刻画":int, "主题与留白":int, "调性与合规":int},
  "reasons": {"结构忠实度":"一句话依据(具体到稿中位置/句子)", ...其余五维同样},
  "composite": int,                // 六维之和,满分 60
  "top3": ["最该先改的一处+具体方向", "第二处", "第三处"],
  "summary": "一句话总评",
  "verdict": "通过" 或 "退回"      // 仅供参考,不作数
}
每维 0-10 整数,必须严格对照评分标准里的四档校准锚点打,六维独立,禁止综合分倒推维度分。"""


def load_key():
    key = os.environ.get("APIYI_API_KEY")
    base = os.environ.get("APIYI_BASE_URL")
    envp = pathlib.Path.home() / ".hermes" / ".env"
    if (not key or not base) and envp.exists():
        for line in envp.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("APIYI_API_KEY=") and not key:
                key = line.split("=", 1)[1].strip()
            if line.startswith("APIYI_BASE_URL=") and not base:
                base = line.split("=", 1)[1].strip()
    base = base or "https://api.apiyi.com/v1"
    if not key:
        sys.exit("✗ 未找到 APIYI_API_KEY。设环境变量,或写入 ~/.hermes/.env(APIYI_API_KEY=sk-...)")
    return key, base


def read(p):
    return pathlib.Path(p).read_text(encoding="utf-8", errors="replace")


def find_rubric():
    # 默认 rubric 在脚本上一级目录;找不到则用内置精简版
    here = pathlib.Path(__file__).resolve().parent
    cand = here.parent / "成稿打分-rubric-v1.md"
    if cand.exists():
        return read(cand)
    return ("六维(各0-10,满分60):1结构忠实度 2笔法与声音 3节奏与张力 4人物刻画 "
            "5主题与留白 6调性与合规。合格线≈7,任一维≤4自动退回。")


# ════════════════════ A · 记忆(Hermes 格式 · 随仓库全队共享)════════════════════
# 格式对齐真·Hermes memory(联网核实 2026-05 · nousresearch/hermes-agent docs):
#   markdown、条目用 § 分隔、上限 ~2200 字符。
# 存放(团队决定):放进仓库 Hermes成稿打分层/记忆/,随 git push/pull 全队共享、口径统一。
#   → 谁跑打分谁负责 commit 记忆改动;文件绝不含密钥(只有故事名 + 分数 + 弱维)。
#   · scorer-{IP}.MEMORY.md   = 蒸馏记忆(反复弱项/校准),每次打分注入 prompt
#   · scorer-{IP}.detail.json = 逐轮原始分,用于蒸馏
# 用 __file__ 相对定位:任何成员 clone 到任何路径都能命中(不写死本机路径)。
MEM_DIR = pathlib.Path(__file__).resolve().parent.parent / "记忆"   # = Hermes成稿打分层/记忆/
MEM_CAP = 2200          # 对齐 Hermes MEMORY.md 字符上限(~800 tokens)
SEC = "§"               # 对齐 Hermes 的条目分隔符


def mem_md_path(ip, override=None):
    return pathlib.Path(override) if override else MEM_DIR / f"scorer-{ip}.MEMORY.md"


def detail_path(ip):
    return MEM_DIR / f"scorer-{ip}.detail.json"


def load_text(p):
    return p.read_text(encoding="utf-8") if p.exists() else ""


def load_detail(p):
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"ip": None, "rounds": []}


def _avg_dims(results, lo=None, hi=None):
    """跨三家求每维均值;返回 <lo(弱) 或 >=hi(强) 的维度名。"""
    out = []
    for d in DIMS:
        vals = [(data or {}).get("scores", {}).get(d) for _, _, data, _ in results]
        vals = [v for v in vals if isinstance(v, (int, float))]
        if not vals:
            continue
        m = sum(vals) / len(vals)
        if (lo is not None and m < lo) or (hi is not None and m >= hi):
            out.append(d)
    return out


def append_detail(detail, ip, story, version, results):
    detail["ip"] = ip
    comps = []
    for seat in ("Opus", "GPT", "Gemini"):
        c = next(((data or {}).get("composite") for s, _, data, _ in results if s == seat), None)
        comps.append(c)
    detail["rounds"].append({
        "story": story, "version": f"v{version}", "date": datetime.date.today().isoformat(),
        "composites": comps,
        "weak_dims": _avg_dims(results, lo=7),
        "strong_dims": _avg_dims(results, hi=9),
        "by_model": {seat: {"composite": (data or {}).get("composite"),
                            "scores": (data or {}).get("scores", {})}
                     for seat, _, data, _ in results},
    })
    return detail


def rebuild_memory_md(ip, detail):
    """从 detail 蒸馏出 Hermes 格式(§ 分隔、≤2200 字符)的 MEMORY.md。"""
    from collections import Counter
    wc = Counter(d for r in detail["rounds"] for d in r.get("weak_dims", []))
    sc = Counter(d for r in detail["rounds"] for d in r.get("strong_dims", []))
    rw = sorted([d for d, n in wc.items() if n >= 2])
    rs = sorted([d for d, n in sc.items() if n >= 2])
    head = [f"[审稿记忆·{ip}] 三模型评委会({'/'.join(m for _, m in PANEL)})累积·脚本与 Hermes 共读本文件"]
    if rw:
        head.append("反复弱项(≥2 稿出现·打分时务必复核是否仍在):" + "、".join(rw))
    if rs:
        head.append("稳定强项:" + "、".join(rs))
    rounds = []
    for r in detail["rounds"]:
        comps = "/".join(str(c) for c in r.get("composites", []))
        wd = ("弱:" + "、".join(r["weak_dims"])) if r.get("weak_dims") else "无明显弱维"
        rounds.append(f"{r['story']} {r['version']} 综合[{comps}](Opus/GPT/Gemini) {wd}")

    def assemble(rlines):
        return "\n".join(SEC + " " + e for e in head + rlines)

    while rounds and len(assemble(rounds)) > MEM_CAP:   # 超限先裁最旧的逐轮行,头部(蒸馏)永远保留
        rounds.pop(0)
    return assemble(rounds)


def save_memory(ip, mem_p, detail, results, story, version):
    MEM_DIR.mkdir(parents=True, exist_ok=True)
    append_detail(detail, ip, story, version, results)
    detail_path(ip).write_text(json.dumps(detail, ensure_ascii=False, indent=2), encoding="utf-8")
    md = rebuild_memory_md(ip, detail)
    mem_p.write_text(md, encoding="utf-8")
    return md


# ════════════════════ prompt 组装(含 B·context + A·memory)════════════════════
def build_prompt(rubric, draft, upstream, context, mem_hint, story, version):
    up = "\n\n".join(f"【上游 anchor:{n}】\n{c}" for n, c in upstream) if upstream else "(本次未提供上游档案)"
    ctx = "\n\n".join(f"【IP 审美/经验 context:{n}】\n{c}" for n, c in context) if context else "(本次未提供 IP context)"
    return f"""你是成稿审稿评委之一。请严格按下面的《成稿打分标准》给一篇小说成稿打分。

==================== 评分标准(权威源)====================
{rubric}

==================== IP 审美 / 经验 context(B·背景,帮助你校准调性)====================
{ctx}

==================== 历史记忆(A·本 IP 累积,请重点复核老毛病是否仍在)====================
{mem_hint}

==================== 上游 anchor(打分前必读)====================
{up}

==================== 待评小说成稿:{story} v{version} ====================
{draft}

==================== 你的任务 ====================
按上面标准的六维 + 四档校准锚点逐维打分。各打各的,不要揣测其他评委。
若历史记忆里点了某维老毛病,请在该维 reason 里明确说"是否仍存在"。
{OUT_SCHEMA}"""


def call_model(base, key, model, prompt):
    # 不传 temperature:部分推理模型(如经 Bedrock 的 opus-4-7)会因该参数 400
    # max_tokens 给足:推理模型(Gemini/GPT)会先烧 reasoning token,4000 会把 JSON 截断
    body = json.dumps({
        "model": model, "max_tokens": 8000,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        base.rstrip("/") + "/chat/completions", data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=240, context=_SSL) as r:
        o = json.loads(r.read().decode("utf-8"))
    msg = o["choices"][0]["message"]
    return msg.get("content") or msg.get("reasoning_content") or ""


def extract_json(txt):
    s, e = txt.find("{"), txt.rfind("}")
    if s >= 0 and e > s:
        try:
            return json.loads(txt[s:e + 1])
        except Exception:
            pass
    return None


def score_one(base, key, seat, model, prompt):
    try:
        raw = call_model(base, key, model, prompt)
        data = extract_json(raw)
        return seat, model, data, raw
    except urllib.error.HTTPError as ex:
        return seat, model, None, f"HTTPError {ex.code}: {ex.read().decode('utf-8','replace')[:300]}"
    except Exception as ex:
        return seat, model, None, f"ERROR: {ex}"


# ════════════════════ 远程模式:委托已部署的 score-mcp 服务(默认)════════════════════
# 成员无需 apiyi key,只要 .claude/mcp.json 里的 vmcp Bearer token(与 vault-media 共用)。
# 记忆/落盘仍在本地(留 git、全队共享);只把"调三模型"这步交给服务器。

def find_mcp_config():
    """从 .claude/mcp.json(cwd 向上找)取 score-mcp(优先)/vault-media 的 url + Authorization。"""
    start = [pathlib.Path.cwd(), *pathlib.Path.cwd().parents,
             pathlib.Path(__file__).resolve(), *pathlib.Path(__file__).resolve().parents]
    cfg = None
    for base in start:
        f = base / ".claude" / "mcp.json"
        if f.exists():
            try:
                cfg = json.loads(f.read_text(encoding="utf-8")); break
            except Exception:
                continue
    if not cfg:
        sys.exit("✗ 远程模式需要 .claude/mcp.json(含 score-mcp 或 vault-media 的 Bearer token)。或加 --local 走本地 apiyi。")
    sv = cfg.get("mcpServers", {})
    if "score-mcp" in sv:
        return sv["score-mcp"]["url"], sv["score-mcp"]["headers"]["Authorization"]
    if "vault-media" in sv:  # 复用同一把 vmcp token,端点换成 /score
        return sv["vault-media"]["url"].rsplit("/", 1)[0] + "/score", sv["vault-media"]["headers"]["Authorization"]
    sys.exit("✗ .claude/mcp.json 里既无 score-mcp 也无 vault-media。")


def _sse_result(body, call_id):
    for line in body.splitlines():
        if line.startswith("data:"):
            try:
                o = json.loads(line[5:].strip())
            except Exception:
                continue
            if o.get("id") == call_id and "result" in o:
                return o["result"]
    try:
        return json.loads(body).get("result")
    except Exception:
        return None


def remote_score(url, auth, draft, rubric, upstream, context, memory, story, version, anchors=""):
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
                         "clientInfo": {"name": "score.py", "version": "1"}}}, timeout=30)
    sid = r.headers.get("mcp-session-id")
    r.read()
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid=sid, timeout=30).read()
    args = {"draft": draft, "rubric": rubric, "upstream": upstream, "context": context,
            "memory": memory, "story": story, "version": str(version), "anchors": anchors}
    body = post({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                 "params": {"name": "score_draft", "arguments": args}}, sid=sid, timeout=300).read().decode("utf-8", "replace")
    result = _sse_result(body, 3)
    if not result:
        sys.exit("✗ 远程返回无法解析:" + body[:300])
    sc = (result.get("structuredContent") or {}).get("scorecards")
    if sc is None:
        for c in result.get("content", []):
            if c.get("type") == "text":
                try:
                    sc = json.loads(c["text"]).get("scorecards"); break
                except Exception:
                    pass
    results = [(it.get("seat"), it.get("model"), it.get("scorecard"), it.get("raw")) for it in (sc or [])]
    order = {"Opus": 0, "GPT": 1, "Gemini": 2}
    results.sort(key=lambda r: order.get(r[0], 9))
    return results


def to_markdown(results, story, version, draft_path, ip):
    today = datetime.date.today().isoformat()
    L = [f"---", f"文档类型: 成稿打分记录", f"故事: {story}", f"稿件版本: v{version}",
         f"rubric版本: v1.0", f"打分日期: {today}",
         "评委: [" + ", ".join(f"{s}({m})" for s, m in PANEL) + "]",
         "tags: [审稿系统, hermes, 打分记录]", "---", "",
         f"# {story} · 成稿打分 · v{version}", "",
         "> 三评委各打各的、互不通气、不聚合。标准见 [[成稿打分-rubric-v1]]。", "",
         f"- 稿件:`{draft_path}`", f"- 打分日期:{today}", "",
         "## 1. 三份独立 scorecard", "",
         "| 维度(满分10) | Opus | GPT | Gemini |", "|---|---|---|---|"]
    by = {seat: data for seat, model, data, raw in results}
    for d in DIMS:
        row = [f"| {d} "]
        for seat in ("Opus", "GPT", "Gemini"):
            v = (by.get(seat) or {}).get("scores", {}).get(d, "—")
            row.append(f"| {v} ")
        L.append("".join(row) + "|")
    comp = ["| **综合 /60** "]
    verd = ["| 自判(仅参考) "]
    for seat in ("Opus", "GPT", "Gemini"):
        dat = by.get(seat) or {}
        comp.append(f"| **{dat.get('composite','—')}** ")
        verd.append(f"| {dat.get('verdict','—')} ")
    L.append("".join(comp) + "|")
    L.append("".join(verd) + "|")
    L.append("")
    for seat, model, data, raw in results:
        L.append(f"### {seat} · {model}")
        if data:
            for d in DIMS:
                L.append(f"- {d}:{data.get('scores',{}).get(d,'?')} — {data.get('reasons',{}).get(d,'')}")
            L.append("- Top3 改稿优先级:")
            for i, t in enumerate(data.get("top3", []), 1):
                L.append(f"  {i}. {t}")
            L.append(f"- 一句话总评:{data.get('summary','')}")
        else:
            L.append("⚠ 未能解析为 JSON,原始返回:")
            L.append("```")
            L.append(str(raw)[:1500])
            L.append("```")
        L.append("")
    # 达标判定
    comps = [(by.get(s) or {}).get("composite") for s in ("Opus", "GPT", "Gemini")]
    comps_ok = [c for c in comps if isinstance(c, int)]
    pass_line = all(c >= 48 for c in comps_ok) and len(comps_ok) == 3
    L += ["## 2. 达标判定(对照 rubric §4 · 人工最终拍板)",
          f"- 三家综合都 ≥ 48/60:{'✅' if pass_line else '❌'}(实际 {comps})",
          "- 是否放行由人工看三份分 + 稿子签字,脚本不自动签。", "",
          "## 3. 人工拍板", "- 决定:继续 loop ☐ / 通过升 canonical ☐ / 退回 ☐",
          "- 签字人:@____  日期:____", ""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--upstream", nargs="*", default=[], help="故事级上游:鱼骨图/写执/结构稿审稿")
    ap.add_argument("--context", nargs="*", default=[], help="B·IP级背景:作者品味-跨IP/lessons 等")
    ap.add_argument("--anchors", nargs="*", default=[], help="校准锚样本(校准基准集);默认仓库内 校准锚-{IP}.md")
    ap.add_argument("--ip", default="IDB")
    ap.add_argument("--story", default=None)
    ap.add_argument("--version", default="1")
    ap.add_argument("--out", default=None)
    ap.add_argument("--memory", default=None, help="A·记忆文件;默认 仓库内 记忆/scorer-{IP}.MEMORY.md")
    ap.add_argument("--no-memory", action="store_true", help="不读写记忆")
    ap.add_argument("--local", action="store_true", help="本地直连 apiyi(需自备 key);默认走远程 score-mcp 服务(无需 key)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    story = a.story or pathlib.Path(a.draft).stem
    rubric = find_rubric()
    draft = read(a.draft)
    upstream = [(pathlib.Path(p).name, read(p)) for p in a.upstream]
    context = [(pathlib.Path(p).name, read(p)) for p in a.context]
    anchors = [(pathlib.Path(p).name, read(p)) for p in a.anchors]

    mem_p = None if a.no_memory else mem_md_path(a.ip, a.memory)
    detail = load_detail(detail_path(a.ip)) if mem_p else {"rounds": []}
    hint = (load_text(mem_p) or "(无历史记忆,本次为首评)") if mem_p else "(本次禁用记忆)"

    prompt = build_prompt(rubric, draft, upstream, context, hint, story, a.version)

    print(f"故事={story} v{a.version} | 稿 {len(draft)} 字 | 上游 {len(upstream)} | context {len(context)} | "
          f"记忆 {len(detail.get('rounds', []))} 轮 | prompt≈{len(prompt)} 字")
    if mem_p and mem_p.exists():
        print(f"  ↪ 注入记忆 {mem_p}({len(hint)} 字)")
    if a.dry_run:
        print("--- dry-run,不调模型。评委:", [m for _, m in PANEL]); return

    if a.local:
        key, base = load_key()
        print("本地直连 apiyi · 评委并行打分(Opus / GPT / Gemini,各打各的)…")
        results = []
        with cf.ThreadPoolExecutor(max_workers=3) as ex:
            futs = [ex.submit(score_one, base, key, seat, model, prompt) for seat, model in PANEL]
            for f in cf.as_completed(futs):
                seat, model, data, raw = f.result()
                print(f"  [{seat}] {model} {'✓JSON' if data else '✗解析失败'} 综合={data.get('composite') if data else '—'}")
                results.append((seat, model, data, raw))
        order = {"Opus": 0, "GPT": 1, "Gemini": 2}
        results.sort(key=lambda r: order.get(r[0], 9))
    else:
        url, auth = find_mcp_config()
        up_str = "\n\n".join(f"【上游 anchor:{n}】\n{c}" for n, c in upstream)
        ctx_str = "\n\n".join(f"【IP context:{n}】\n{c}" for n, c in context)
        anc_str = "\n\n".join(f"【校准锚:{n}】\n{c}" for n, c in anchors)
        mem_arg = hint if (mem_p and mem_p.exists()) else ""
        print(f"远程委托 score-mcp 服务({url}) · 三模型并行打分(约 2 分钟,无需本地 apiyi key)…")
        results = remote_score(url, auth, draft, rubric, up_str, ctx_str, mem_arg, story, a.version, anc_str)
        for seat, model, data, raw in results:
            print(f"  [{seat}] {model} {'✓' if data else '✗'} 综合={(data or {}).get('composite', '—')}")

    # A·更新记忆(只记客观事件:分数/弱维/日期;蒸馏出 Hermes 格式 MEMORY.md)
    if mem_p:
        save_memory(a.ip, mem_p, detail, results, story, a.version)
        print(f"记忆已更新(Hermes 格式):{mem_p} | 明细:{detail_path(a.ip)}")

    md = to_markdown(results, story, a.version, a.draft, a.ip)
    if a.out:
        pathlib.Path(a.out).write_text(md, encoding="utf-8")
        print(f"已写入:{a.out}")
    else:
        print("\n" + md)


if __name__ == "__main__":
    main()
