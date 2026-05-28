#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
score-mcp · gate2 三模型成稿打分 · 远程 MCP 服务

部署在团队 CVM,经 nginx 暴露在 https://mcp.swgn100k.com/score(鉴权复用 vault-media 的
Bearer 白名单)。成员在 Claudian 里像调 vault-media 一样调它,不必各自配 apiyi key。

设计:
- **无密钥内嵌**:APIYI key 从服务器本机 .env / 环境变量读(同 vault-media)。
- **stateless**:只接收 draft/rubric/upstream/context/memory 文本,返回三份独立 scorecard。
  记忆/rubric/打分记录仍由客户端(Claudian + git 仓库)管理——服务器只当"打分引擎"。
- 三模型(Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro)经 apiyi 单 key 并行调用、各打各的、不聚合。
- 镜像 vault-media:fastmcp + transport="http" + 127.0.0.1:本机端口,pm2 管,nginx 600s 超时。

本机依赖(venv):fastmcp、httpx 可选(这里只用 urllib)、python-dotenv、certifi。
"""
import os
import json
import ssl
import urllib.request
import urllib.error
import concurrent.futures as cf
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent / ".env")
except Exception:
    pass

from fastmcp import FastMCP

# ── 三评委(apiyi 上各厂商当前最强推理档;勿用 Flash/mini 速度档)──
PANEL = [
    ("Opus",   "claude-opus-4-7"),       # 注:opus-4-7 经 Bedrock,不接受 temperature
    ("GPT",    "gpt-5.5"),
    ("Gemini", "gemini-3.1-pro-preview"),
]
DIMS = ["结构忠实度", "笔法与声音", "节奏与张力", "人物刻画", "主题与留白", "调性与合规"]

APIYI_KEY = os.environ.get("APIYI_API_KEY")
APIYI_BASE = os.environ.get("APIYI_BASE_URL", "https://api.apiyi.com/v1")
PORT = int(os.environ.get("SCORE_MCP_PORT", "8010"))
MOUNT_PATH = os.environ.get("SCORE_MCP_PATH", "/mcp")  # nginx 直通此路径,无需 rewrite

OUT_SCHEMA = """你必须只输出一个 JSON 对象(不要 markdown 代码块、不要额外解释),结构严格如下:
{
  "scores":  {"结构忠实度":int,"笔法与声音":int,"节奏与张力":int,"人物刻画":int,"主题与留白":int,"调性与合规":int},
  "reasons": {"结构忠实度":"一句话依据(具体到稿中位置/句子)", ...其余五维同样},
  "composite": int,
  "top3": ["最该先改的一处+具体方向","第二处","第三处"],
  "summary": "一句话总评",
  "verdict": "通过" 或 "退回"
}
每维 0-10 整数,严格对照评分标准的四档校准锚点,六维独立,禁止综合分倒推维度分。"""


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


def build_prompt(rubric, draft, upstream, context, memory, story, version, anchors=""):
    up = f"【上游 anchor】\n{upstream}" if upstream else "(未提供上游档案)"
    ctx = f"【IP 审美/经验 context】\n{context}" if context else "(未提供 IP context)"
    mem = memory if memory else "(无历史记忆,本次为首评)"
    anc = anchors if anchors else "(本次未提供校准锚样本——无尺可对,所有分仅供参考)"
    return f"""你是成稿审稿评委之一。请严格按下面的《成稿打分标准》给一篇小说成稿打分。

==================== 评分标准(权威源)====================
{rubric}

==================== 已锁校准锚样本(同 IP 已定档的真实样本 · 打分前先读 · 这是你的刻度)====================
{anc}

==================== IP 审美 / 经验 context ====================
{ctx}

==================== 历史记忆(请重点复核老毛病是否仍在)====================
{mem}

==================== 上游 anchor(打分前必读)====================
{up}

==================== 待评小说成稿:{story} v{version} ====================
{draft}

==================== 你的任务 ====================
按上面标准的六维 + 四档校准锚点逐维打分。各打各的,不要揣测其他评委。
【打分前必读 · 两条硬规则】
1) 先读【已锁校准锚样本】,逐维找到最接近的锚样本,先定位本稿在该维的"档位"(对标哪一篇),再给分;不得脱离锚样本凭印象打分。
2) 任一维度若给不出稿中"具体场号/段落/句子"作依据,该维禁止给到 7 分及以上(最高 6)——杜绝无证据的"中间安全分"。
{OUT_SCHEMA}"""


def call_model(model, prompt):
    # 不传 temperature:opus-4-7 等经 Bedrock 的模型会因该参数 400
    # max_tokens 给足 8000:推理模型(Gemini/GPT)先烧 reasoning token,4000 会把 JSON 截断
    body = json.dumps({
        "model": model, "max_tokens": 8000,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        APIYI_BASE.rstrip("/") + "/chat/completions", data=body,
        headers={"Authorization": f"Bearer {APIYI_KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300, context=_SSL) as r:
        o = json.loads(r.read().decode("utf-8"))
    m = o["choices"][0]["message"]
    return m.get("content") or m.get("reasoning_content") or ""


def extract_json(txt):
    s, e = txt.find("{"), txt.rfind("}")
    if s >= 0 and e > s:
        try:
            return json.loads(txt[s:e + 1])
        except Exception:
            pass
    return None


def score_one(seat, model, prompt):
    try:
        raw = call_model(model, prompt)
        data = extract_json(raw)
        return {"seat": seat, "model": model, "ok": data is not None,
                "scorecard": data, "raw": None if data else raw[:1500]}
    except urllib.error.HTTPError as ex:
        return {"seat": seat, "model": model, "ok": False, "scorecard": None,
                "raw": f"HTTPError {ex.code}: {ex.read().decode('utf-8','replace')[:300]}"}
    except Exception as ex:
        return {"seat": seat, "model": model, "ok": False, "scorecard": None, "raw": f"ERROR: {ex}"}


mcp = FastMCP("score-mcp")


@mcp.tool
def score_draft(draft: str, rubric: str, upstream: str = "", context: str = "",
                memory: str = "", story: str = "story", version: str = "1",
                anchors: str = "") -> dict:
    """三模型(Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro)各自独立按 rubric 给一篇小说成稿打分。
    各打各的、不聚合,返回三份 scorecard(六维分 + Top3 改稿优先级 + 总评)。
    入参均为文本:draft=小说稿;rubric=成稿打分-rubric-v1 全文;upstream=鱼骨图/写执等;
    context=作者品味等;memory=历史记忆(MEMORY.md 内容);anchors=已锁校准锚样本(校准基准集,作打分刻度)。记忆/落盘由客户端管。"""
    if not APIYI_KEY:
        return {"error": "服务器未配置 APIYI_API_KEY"}
    prompt = build_prompt(rubric, draft, upstream, context, memory, story, version, anchors)
    results = []
    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        futs = [ex.submit(score_one, s, m, prompt) for s, m in PANEL]
        for f in cf.as_completed(futs):
            results.append(f.result())
    order = {"Opus": 0, "GPT": 1, "Gemini": 2}
    results.sort(key=lambda r: order.get(r["seat"], 9))
    return {"story": story, "version": version,
            "panel": [m for _, m in PANEL], "dims": DIMS, "scorecards": results}


@mcp.tool
def health() -> dict:
    """探活:返回面板与 key 是否就位(不返回 key 值)。"""
    return {"service": "score-mcp", "panel": [m for _, m in PANEL],
            "apiyi_key_set": bool(APIYI_KEY), "base": APIYI_BASE}


# ════════════════════ skill 进化:improve_skill(同面板,逼 skill 进化)════════════════════
SKILL_DIMS = ["触发准确", "流程完备", "输出正确", "鲁棒性", "清晰可执行", "护栏与安全"]

IMPROVE_SCHEMA = """只输出一个 JSON(不要代码块/解释),结构:
{
  "scores": {"触发准确":int,"流程完备":int,"输出正确":int,"鲁棒性":int,"清晰可执行":int,"护栏与安全":int},
  "why_not_10": "为什么不是10分 + 要怎么才能到10",
  "edits": [{"target":"skill 的哪段","change":"怎么改","from_report":"对应哪条报告(通用填'通用')"}],
  "regression_tests": [{"assert":"可机器判定的确定性断言(没有填 null)","semantic":"语义判据(可选)","from_report":"来源报告"}],
  "composite": int,
  "summary": "一句话总评"
}
每维 0-10。务必针对报告里的真实 I/O 失败给出具体改法,每条尽量配一条确定性断言。"""


def build_improve_prompt(skill_text, skill_name, reports, rubric, memory):
    rb = rubric or "六维(各0-10):触发准确/流程完备/输出正确/鲁棒性/清晰可执行/护栏与安全"
    mem = memory or "(无历史进化记忆)"
    return f"""你是 skill 进化评委之一。目标是**逼这个 skill 进化得更好**,不是单纯打分。

==================== 效果 rubric ====================
{rb}

==================== 历史进化记忆(反复弱项,重点复核是否仍在)====================
{mem}

==================== 待进化 skill:{skill_name}(全文)====================
{skill_text}

==================== 真实使用反馈(带真实输入/输出,这是评判依据)====================
{reports}

==================== 你的任务 ====================
对照上面真实 I/O,按六维打分,并回答"为什么不是 10?怎么才能到 10?";给**排序的具体改法**(改 skill 哪段、怎么改);每条尽量配一条**确定性回归断言**。各评各的,不揣测其他评委。
{IMPROVE_SCHEMA}"""


def improve_one(seat, model, prompt):
    try:
        raw = call_model(model, prompt)
        data = extract_json(raw)
        return {"seat": seat, "model": model, "ok": data is not None,
                "critique": data, "raw": None if data else raw[:1500]}
    except urllib.error.HTTPError as ex:
        return {"seat": seat, "model": model, "ok": False, "critique": None,
                "raw": f"HTTPError {ex.code}: {ex.read().decode('utf-8','replace')[:300]}"}
    except Exception as ex:
        return {"seat": seat, "model": model, "ok": False, "critique": None, "raw": f"ERROR: {ex}"}


@mcp.tool
def improve_skill(skill_text: str, skill_name: str, reports: str,
                  rubric: str = "", memory: str = "") -> dict:
    """三模型各自独立**逼一个 skill 进化**:看 skill 全文 + 真实使用反馈(带真实 I/O),
    按效果 rubric 打分 + 答"为什么不是10/怎么到10" + 给具体改法 + 建议回归断言。
    各评各的、不聚合;客户端(evolve.py)负责综合成提案、等人审、落地。
    reports = 一批 field report 的拼接文本(每条含真实输入/实际输出/哪里不对/期望)。"""
    if not APIYI_KEY:
        return {"error": "服务器未配置 APIYI_API_KEY"}
    prompt = build_improve_prompt(skill_text, skill_name, reports, rubric, memory)
    results = []
    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        futs = [ex.submit(improve_one, s, m, prompt) for s, m in PANEL]
        for f in cf.as_completed(futs):
            results.append(f.result())
    order = {"Opus": 0, "GPT": 1, "Gemini": 2}
    results.sort(key=lambda r: order.get(r["seat"], 9))
    return {"skill": skill_name, "panel": [m for _, m in PANEL],
            "dims": SKILL_DIMS, "critiques": results}


if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=PORT, path=MOUNT_PATH)
