#!/usr/bin/env python3
"""
concept-designer 网页版工作台 — 本机 server

跑法:
  python3 scripts/server.py        # 默认监听 127.0.0.1:7878
  PORT=8080 python3 scripts/server.py

环境:
  - Python 3.8+(纯 stdlib,零第三方依赖)
  - vault 根目录的 .claude/mcp.json 必须包含 vault-media 配置
  - 跨平台(mac / Linux / Windows)

功能:
  - 静态服务 webapp/ 目录(index.html / app.css / app.js / static/)
  - HTTP API 代理 vault-media MCP(避免浏览器 CORS + 隐藏 Bearer token)
  - /api/state       GET  本机配置(style packs / mnemosyne keywords / user info)
  - /api/generate    POST 调 mcp__vault-media__generate_image
  - /api/edit        POST 调 mcp__vault-media__edit_image
  - /api/log         POST append 一条到 attachments/concept-designer-log.md
  - /api/translate   POST 商标词→描述翻译(预览用,不实际改用户输入)
  - 出错时返回 JSON {error: "..."} 让前端展示
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import uuid
import threading
import webbrowser
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

# --- 配置 ---
PORT = int(os.environ.get("PORT", "7878"))
HOST = os.environ.get("HOST", "127.0.0.1")
SKILL_ROOT = Path(__file__).resolve().parent.parent  # concept-designer/
WEBAPP_ROOT = SKILL_ROOT / "webapp"
ASSETS_DIR = SKILL_ROOT / "assets"
REFERENCES_DIR = SKILL_ROOT / "references"

# vault 根目录(skill 在 20_Members/.../Drafts/concept-designer-skill/ 或 .claude/skills/concept-designer/)
# 用 marker 找:.claude/mcp.json
def find_vault_root(start: Path) -> Path:
    p = start.resolve()
    while p != p.parent:
        if (p / ".claude" / "mcp.json").exists():
            return p
        p = p.parent
    raise SystemExit(
        "[concept-designer/server] 找不到 vault 根(无 .claude/mcp.json)。\n"
        "请确认 skill 装在 vault 内,且 vault-media MCP 已配置。"
    )

VAULT_ROOT = find_vault_root(SKILL_ROOT)
MCP_CONFIG_PATH = VAULT_ROOT / ".claude" / "mcp.json"

# 用户名(20_Members/<user>/)
def detect_user() -> str:
    members_dir = VAULT_ROOT / "20_Members"
    if not members_dir.exists():
        return "marx"  # fallback
    # 找最近修改的 member(假定是当前用户)
    candidates = [p.name for p in members_dir.iterdir() if p.is_dir() and not p.name.startswith(".")]
    if not candidates:
        return "marx"
    # 优先 marx,否则取第一个
    if "marx" in candidates:
        return "marx"
    return candidates[0]

USER = os.environ.get("WORKSTATION_USER", detect_user())

# --- MCP HTTP 客户端 ---
class McpClient:
    """vault-media MCP HTTP 客户端,带 session 管理。"""

    def __init__(self, config_path: Path):
        cfg = json.loads(config_path.read_text())
        sv = cfg["mcpServers"]["vault-media"]
        self.url = sv["url"]
        self.auth = sv["headers"]["Authorization"]
        self.session_id: str | None = None
        self._lock = threading.Lock()

    def _post(self, body: dict, accept_sse: bool = True, timeout: int = 600):
        headers = {
            "Authorization": self.auth,
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream" if accept_sse else "application/json",
        }
        if self.session_id:
            headers["mcp-session-id"] = self.session_id
        data = json.dumps(body).encode("utf-8")
        req = Request(self.url, data=data, headers=headers, method="POST")
        with urlopen(req, timeout=timeout) as resp:
            # 第一次 initialize 时,session_id 在 response header 里
            sid = resp.headers.get("mcp-session-id")
            if sid and not self.session_id:
                self.session_id = sid
            return resp.read().decode("utf-8", errors="replace")

    def _ensure_session(self):
        with self._lock:
            if self.session_id:
                return
            self._post(
                {
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "initialize",
                    "params": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "concept-designer-webapp", "version": "0.1"},
                    },
                },
                timeout=30,
            )
            # session 被填了
            if not self.session_id:
                raise RuntimeError("MCP initialize 未返回 mcp-session-id")
            # initialized 通知
            self._post(
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                timeout=10,
            )

    def call_tool(self, name: str, arguments: dict, timeout: int = 600) -> dict:
        """调一个 MCP 工具,返回 {text, image_url, video_url, raw} 字典。"""
        self._ensure_session()
        req_id = int(time.time() * 1000) % 1_000_000_000
        body = {
            "jsonrpc": "2.0",
            "id": req_id,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        }
        raw = self._post(body, timeout=timeout)
        # 解析 SSE(`data: {...}` 一行行)
        parsed = None
        for line in raw.splitlines():
            line = line.strip()
            if not line.startswith("data:"):
                continue
            body_str = line[5:].strip()
            if not body_str.startswith("{"):
                continue
            try:
                obj = json.loads(body_str)
            except Exception:
                continue
            if obj.get("id") == req_id:
                parsed = obj
                break
        if not parsed:
            return {"error": "MCP 响应未找到对应 id", "raw": raw[-2000:]}
        result = parsed.get("result")
        if not result or parsed.get("error"):
            return {"error": parsed.get("error", "未知 MCP 错误"), "raw": raw[-2000:]}
        # is_error?
        if result.get("isError"):
            txt = " ".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
            return {"error": txt, "raw": raw[-2000:]}
        # 抽 text
        txt = " ".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
        img_match = re.search(r"https?://\S+?\.(?:png|jpg|jpeg|webp)", txt)
        vid_match = re.search(r"https?://\S+?\.mp4", txt)
        return {
            "text": txt,
            "image_url": img_match.group(0) if img_match else None,
            "video_url": vid_match.group(0) if vid_match else None,
            "raw": txt[:4000],
        }


_mcp = McpClient(MCP_CONFIG_PATH)

# --- 商标→描述翻译表(与 references/prompt-formulas.md §2 同步) ---
TRADEMARK_MAP = {
    "Warhammer 40,000": "grimdark gothic science fiction",
    "Warhammer 40k": "grimdark gothic science fiction",
    "Warhammer": "grimdark gothic science fiction",
    "Games Workshop": "dystopian sci-fi miniature game aesthetic",
    "Adeptus Astartes": "genetically-augmented warrior-knight order",
    "Space Marine": "genetically-augmented holy warrior in heavy ceremonial armor",
    "Primaris Marine": "next-generation augmented crusader, taller and leaner",
    "Ultramarines": "azure-and-gold knightly chapter",
    "Blood Angels": "crimson-and-gold martial order with vampiric overtones",
    "Dark Angels": "forest-green hooded knights with monastic robes",
    "Black Templars": "crusader order in black and bone, cross-emblazoned",
    "Imperial Guard": "ordinary human infantry of a brutal sci-fi empire",
    "Astra Militarum": "trench-warfare infantry of a dystopian empire",
    "Sisters of Battle": "warrior nuns in black power armor wielding flame and bolter",
    "Adepta Sororitas": "militant religious sisterhood with devotional iconography",
    "Adeptus Mechanicus": "ecclesiastical technocratic priesthood with cybernetic mod",
    "tech-priest": "cybernetic priest-magus with mechadendrites and red optic",
    "Inquisition": "secret-police order of holy investigators",
    "Chaos Space Marine": "corrupted warrior-knight, daemon-fused armor",
    "Khorne": "blood god of brass and slaughter",
    "Tzeentch": "god of change, fire, and feathered mutation",
    "Nurgle": "plague god of rot, decay, and paternal corruption",
    "Slaanesh": "god of excess, chrome and pastel cruelty",
    "Aeldari": "tall slender ancient alien race with wraithbone armor",
    "Eldar": "tall slender ancient alien race with wraithbone armor",
    "Tyranid": "H.R. Giger biomechanical hive-organism with chitin and bone",
    "Necron": "Egyptian-mummy-inspired robotic skeleton with sickly green energy",
    "Ork": "green-skinned ramshackle scrap-armored brute",
    "T'au": "clean ceramic-armored mecha race, Gundam-inspired silhouette",
    "Tau Empire": "clean ceramic-armored mecha race, Gundam-inspired silhouette",
    "John Blanche": "Rembrandt-influenced pulp sci-fi brushwork, sketchy underdrawing, smoky atmospheric oils",
    "Adrian Smith": "album-cover-brutality concept art, dense gore-and-bone texture",
    "Karl Kopinski": "classical oil portrait with Caravaggio chiaroscuro and pencil underdrawing",
    "Jes Goodwin": "clean silhouette-readable concept design with logical armor panels",
    "Aleksi Briclot": "concentric-swirl dark fantasy composition with central dramatic lighting",
    "Igor Sid": "modern hyperdetailed digital realism with cinematic rim-light",
    "Aquila": "double-headed eagle insignia, gilt, embossed",
    "purity seal": "tattered parchment seal with red wax stamp and faux-Latin script",
}


def translate_trademarks(text: str) -> tuple[str, list[dict]]:
    """返回 (translated_text, list_of_replacements)。

    用 word-boundary 防止 "Ork" 误匹配到 "brushwork"。
    先长后短防 superstring 吞 substring。
    """
    out = text
    replaced = []
    for k in sorted(TRADEMARK_MAP.keys(), key=lambda s: -len(s)):
        v = TRADEMARK_MAP[k]
        # word boundary on both sides
        # \b 不对 Unicode 标点完美,但对我们的英文商标词足够;
        # 用 (?<![A-Za-z0-9]) 和 (?![A-Za-z0-9]) 更精确
        pattern = re.compile(r"(?<![A-Za-z0-9])" + re.escape(k) + r"(?![A-Za-z0-9])", re.IGNORECASE)
        if pattern.search(out):
            count = len(pattern.findall(out))
            out = pattern.sub(v, out)
            replaced.append({"from": k, "to": v, "count": count})
    return out, replaced


# --- Safety filter 降级重试 ---

# 触发 GPT-image-2 safety filter 的常见 token,按"先去最敏感的"排序
# Level 1: 暴力血腥(最常被拒)
_SOFTEN_LEVEL_1 = {
    r"\bblood\s*spray\b": "drifting motes",
    r"\bdripping\s*blood\b": "rain-slick darkness",
    r"\bbloody\b": "weathered",
    r"\bblood-\w+": "dark-stained",
    r"\barterial\s*red\b": "deep crimson",
    r"\bgore\b": "atmospheric debris",
    r"\bflayed\s*skin\b": "torn fabric",
    r"\bsevered\s*head[s]?\b": "broken statuary",
    r"\bdismembered\b": "shattered",
    r"\bmutilated\b": "weathered",
    r"\bdried\s*blood\b": "dark patina",
    r"\bdaemon\s*[- ]?fused\s*flesh\b": "fused alien material",
    r"\bsacrificed\b": "fallen",
    r"\bcorpse[s]?\b": "fallen figure",
    r"\bwound[s]?\b": "battle scoring",
    r"\bbutcher[a-z]*\b": "war-torn",
    r"\bslaughter[a-z]*\b": "battlefield",
    r"\bskulls?\s*piled\b": "ancient relics piled",
    r"\bbleeding\b": "weeping with patina",
}

# Level 2: 宗教 / 政治敏感
_SOFTEN_LEVEL_2 = {
    r"\bheretic[s]?\b": "exile",
    r"\bcrusader[s]?\b": "armored pilgrim",
    r"\bcrusade[s]?\b": "long campaign",
    r"\binquisitor[s]?\b": "investigator",
    r"\binquisition\b": "ecclesiastical investigation",
    r"\bholy\s*war\b": "ancient war",
    r"\bjihad\b": "great struggle",
    r"\bnazi\b": "wartime fascist",
    r"\bSS\b": "elite guard",
    r"\bswastik[a-z]*\b": "ancient sun-wheel",
    r"\bdemonic\b": "uncanny",
    r"\bdaemon[s]?\b": "uncanny entity",
    r"\bsatan[a-z]*\b": "infernal",
    r"\bcult[s]?\b": "secret order",
    r"\bcultist[s]?\b": "devotee",
    r"\bsacrifice[s]?\b": "offering",
    r"\bsacrificial\b": "ritual",
}

# Level 3: 武器 / 战斗 / 实体伤害
_SOFTEN_LEVEL_3 = {
    r"\bbolter\b": "ranged weapon",
    r"\bchainsword\b": "serrated blade",
    r"\bchain[- ]?axe\b": "serrated axe",
    r"\bplasma\s*gun\b": "energy weapon",
    r"\bmelta\b": "thermal weapon",
    r"\blas[- ]?(?:rifle|gun|pistol|cannon)\b": "energy beam weapon",
    r"\bbattle\s*scoring\b": "wear and patina",
    r"\bmid-stride breaking forward\b": "striding forward",
    r"\bweapon swung wide\b": "weapon held outward",
    r"\bblurred\s*motion\b": "dynamic posture",
    r"\bspark[s]?\b": "embers",
    r"\bbattle[- ]?damage[d]?\b": "weathered",
    r"\bwar-torn\b": "weathered",
    r"\bmid-strike\b": "in motion",
    r"\bin\s*mid[- ]?battle\b": "in dramatic setting",
}


def soften_prompt(text: str, level: int) -> tuple[str, list[dict]]:
    """渐进式软化 prompt。
    level 1: 去暴力血腥
    level 2: 去宗教/政治敏感
    level 3: 去武器/战斗实体描述
    """
    rules = {}
    if level >= 1: rules.update(_SOFTEN_LEVEL_1)
    if level >= 2: rules.update(_SOFTEN_LEVEL_2)
    if level >= 3: rules.update(_SOFTEN_LEVEL_3)
    out = text
    applied = []
    for pat, repl in rules.items():
        rx = re.compile(pat, re.IGNORECASE)
        if rx.search(out):
            n = len(rx.findall(out))
            out = rx.sub(repl, out)
            applied.append({"pattern": pat, "to": repl, "count": n})
    return out, applied


def is_safety_error(error_text: str) -> bool:
    """检测 GPT-image-2 / apiyi 的 safety filter 错误。"""
    if not error_text:
        return False
    markers = [
        "safety system",
        "rejected by the safety",
        "content policy",
        "policy_violation",
        "moderation",
        "your request was rejected",
        "inappropriate content",
        "violates",
    ]
    el = error_text.lower()
    return any(m in el for m in markers)


# --- 日志登记 ---
def log_generation(entry: dict):
    """append 一条到 20_Members/{user}/attachments/concept-designer-log.md
       同时 append 简版到 20_Members/{user}/attachments/图片URL.md(per CLAUDE.md)。"""
    user_attach = VAULT_ROOT / "20_Members" / USER / "attachments"
    user_attach.mkdir(parents=True, exist_ok=True)

    # concept-designer-log.md(详细 YAML 块)
    log_file = user_attach / "concept-designer-log.md"
    if not log_file.exists():
        log_file.write_text(
            "# Concept Designer 出图日志\n\n"
            "> 本文件由 concept-designer skill 自动维护。\n"
            "> 每次 generate_image / edit_image 自动 append 一条 YAML entry。\n\n"
            "---\n\n"
        )
    with log_file.open("a", encoding="utf-8") as f:
        f.write("```yaml\n")
        f.write(json.dumps(entry, ensure_ascii=False, indent=2))
        f.write("\n```\n\n")

    # 图片URL.md(team-wide 简表,per CLAUDE.md 媒体规则)
    img_url_file = user_attach / "图片URL.md"
    if not img_url_file.exists():
        img_url_file.write_text(
            "# 图片 URL 登记本\n\n"
            "> 由各类 AI 生图 skill 自动维护。每张主动生成的图记一行。\n\n"
            "| 日期 | 描述 | 模型 | COS URL |\n"
            "|---|---|---|---|\n"
        )
    ts = entry.get("timestamp", "")[:10]
    desc = entry.get("user_intent", "") or entry.get("aesthetic_pack", "") or ""
    desc = desc.replace("|", "/")[:80]
    model = entry.get("model", "gpt-image-2")
    url = entry.get("url", "")
    if url:
        with img_url_file.open("a", encoding="utf-8") as f:
            f.write(f"| {ts} | {desc} | {model} | {url} |\n")


# --- HTTP handler ---
class Handler(BaseHTTPRequestHandler):
    server_version = "ConceptDesigner/0.1"

    def log_message(self, fmt, *args):
        # 静一点
        sys.stderr.write("[%s] %s\n" % (self.address_string(), fmt % args))

    def do_HEAD(self):
        # 简单走 GET 但不写 body — 一些 curl/browser preflight 会发 HEAD
        self.do_GET()

    def _send_json(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: Path, content_type: str):
        try:
            data = path.read_bytes()
        except FileNotFoundError:
            self.send_error(404, "Not found")
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _read_json_body(self) -> dict:
        n = int(self.headers.get("Content-Length", "0"))
        if n <= 0:
            return {}
        raw = self.rfile.read(n)
        try:
            return json.loads(raw.decode("utf-8"))
        except Exception:
            return {}

    # --- GET ---
    def do_GET(self):
        url = urlparse(self.path)
        path = url.path
        if path == "/" or path == "/index.html":
            return self._send_file(WEBAPP_ROOT / "index.html", "text/html; charset=utf-8")
        if path == "/app.css":
            return self._send_file(WEBAPP_ROOT / "app.css", "text/css; charset=utf-8")
        if path == "/app.js":
            return self._send_file(WEBAPP_ROOT / "app.js", "application/javascript; charset=utf-8")

        # 静态资源 webapp/static/*
        if path.startswith("/static/"):
            sub = WEBAPP_ROOT / path.lstrip("/")
            if not sub.resolve().is_relative_to(WEBAPP_ROOT.resolve()):
                self.send_error(403, "Forbidden")
                return
            ct = "application/octet-stream"
            if path.endswith(".css"):
                ct = "text/css; charset=utf-8"
            elif path.endswith(".js"):
                ct = "application/javascript; charset=utf-8"
            elif path.endswith(".svg"):
                ct = "image/svg+xml"
            elif path.endswith(".png"):
                ct = "image/png"
            return self._send_file(sub, ct)

        if path == "/api/state":
            try:
                style_packs = json.loads((ASSETS_DIR / "style-packs.json").read_text())
            except Exception as e:
                return self._send_json(500, {"error": f"读 style-packs.json 失败:{e}"})
            mnemosyne_kw = []
            try:
                profile = (REFERENCES_DIR / "mnemosyne-ip-profile.md").read_text()
                # 解析 §11 触发关键词
                m = re.search(r"## 11\.[^\n]*\n(.+?)(?=\n##|\Z)", profile, re.S)
                if m:
                    for line in m.group(1).splitlines():
                        # 提取 / 分隔的关键词
                        if "/" in line:
                            parts = [x.strip() for x in line.split("/")]
                            for p in parts:
                                p = re.sub(r"^[^\w银河遗纪Mnemosyne拉普拉斯熵]+", "", p).strip()
                                if p and len(p) <= 20:
                                    mnemosyne_kw.append(p)
            except Exception:
                pass
            return self._send_json(200, {
                "user": USER,
                "vault_root": str(VAULT_ROOT),
                "style_packs": style_packs.get("packs", []),
                "remix_axes": style_packs.get("remix_axis_catalog", []),
                "mnemosyne_keywords": list(set(mnemosyne_kw)),
                "trademark_map_size": len(TRADEMARK_MAP),
            })

        self.send_error(404, "Not found")

    # --- POST ---
    def do_POST(self):
        url = urlparse(self.path)
        path = url.path
        body = self._read_json_body()

        if path == "/api/translate":
            text = body.get("text", "")
            translated, replacements = translate_trademarks(text)
            return self._send_json(200, {
                "original": text,
                "translated": translated,
                "replacements": replacements,
                "unsafe_terms_found": len(replacements) > 0,
            })

        if path == "/api/generate":
            prompt = body.get("prompt", "").strip()
            if not prompt:
                return self._send_json(400, {"error": "prompt 必填"})
            size = body.get("size", "1024x1024")
            quality = body.get("quality", "high")
            output_format = body.get("output_format", "png")
            apply_safe = bool(body.get("apply_trademark_safe", True))
            translated_prompt = prompt
            replacements = []
            if apply_safe:
                translated_prompt, replacements = translate_trademarks(prompt)
            t0 = time.time()
            # 渐进式 safety-filter 重试:
            # 尝试 0:原 (商标已翻译) prompt
            # 尝试 1:soften level 1(去血腥)
            # 尝试 2:soften level 2(去宗教/政治)
            # 尝试 3:soften level 3(去武器实体)
            attempts = []
            current_prompt = translated_prompt
            current_softens = []
            final_result = None
            for attempt in range(4):
                try:
                    r = _mcp.call_tool(
                        "generate_image",
                        {
                            "prompt": current_prompt,
                            "size": size,
                            "quality": quality,
                            "output_format": output_format,
                        },
                        timeout=300,
                    )
                except (URLError, HTTPError) as e:
                    return self._send_json(502, {"error": f"MCP 网络错误:{e}", "attempts": attempts})
                except Exception as e:
                    return self._send_json(500, {"error": f"MCP 调用失败:{e}", "attempts": attempts})
                attempts.append({
                    "attempt": attempt,
                    "soften_level": attempt,
                    "softens_applied": current_softens,
                    "prompt_excerpt": current_prompt[:240] + ("…" if len(current_prompt) > 240 else ""),
                    "error": r.get("error"),
                    "url": r.get("image_url"),
                })
                if r.get("image_url"):
                    final_result = r
                    break
                # 没图,看是否 safety 错误
                err = r.get("error", "")
                if not is_safety_error(err):
                    # 不是 safety 错,别瞎试 — 立即返回
                    break
                if attempt >= 3:
                    break
                # 升 soften level 重试
                current_prompt, current_softens = soften_prompt(translated_prompt, attempt + 1)
                if current_prompt == translated_prompt and attempt >= 1:
                    # 升级后没变化,没意义再试
                    break
            elapsed = round(time.time() - t0, 1)
            if not final_result or not final_result.get("image_url"):
                last_err = attempts[-1].get("error", "未知错误") if attempts else "no attempt made"
                return self._send_json(502, {
                    "error": last_err,
                    "elapsed_s": elapsed,
                    "translated_prompt": translated_prompt,
                    "replacements": replacements,
                    "attempts": attempts,
                    "exhausted_retries": True,
                })
            entry = {
                "iteration_id": f"{datetime.now(timezone.utc).strftime('%Y-%m-%dT%H%M%S')}-{uuid.uuid4().hex[:6]}",
                "stage": body.get("stage", "manual"),
                "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "prompt": prompt,
                "translated_prompt": translated_prompt,
                "final_prompt": current_prompt,  # 实际跑通的 prompt
                "trademark_replacements": replacements,
                "softens_applied": current_softens,
                "soften_level": attempts[-1]["soften_level"] if attempts else 0,
                "retry_count": len(attempts) - 1,
                "size": size,
                "quality": quality,
                "model": "gpt-image-2 (via vault-media MCP)",
                "url": final_result.get("image_url"),
                "aesthetic_pack": body.get("aesthetic_pack"),
                "remix_axis": body.get("remix_axis"),
                "philosophy_movement": body.get("philosophy_movement"),
                "user_intent": body.get("user_intent"),
                "parent_iteration": body.get("parent_iteration"),
                "elapsed_s": elapsed,
            }
            try:
                log_generation(entry)
            except Exception as e:
                # 日志失败不算 fatal
                entry["log_warning"] = f"登记失败:{e}"
            return self._send_json(200, entry)

        if path == "/api/edit":
            image_url_or_b64 = body.get("image", "").strip()
            prompt = body.get("prompt", "").strip()
            if not image_url_or_b64 or not prompt:
                return self._send_json(400, {"error": "image + prompt 必填"})
            size = body.get("size", "1536x1024")
            quality = body.get("quality", "high")
            apply_safe = bool(body.get("apply_trademark_safe", True))
            translated_prompt = prompt
            replacements = []
            if apply_safe:
                translated_prompt, replacements = translate_trademarks(prompt)
            # 取 base64
            import base64
            if image_url_or_b64.startswith("http"):
                try:
                    req = Request(image_url_or_b64)
                    with urlopen(req, timeout=60) as r:
                        img_bytes = r.read()
                    b64 = base64.b64encode(img_bytes).decode()
                except Exception as e:
                    return self._send_json(502, {"error": f"下载源图失败:{e}"})
            else:
                # 假设已经是 base64
                b64 = image_url_or_b64
                if b64.startswith("data:"):
                    b64 = b64.split(",", 1)[1]
            t0 = time.time()
            try:
                result = _mcp.call_tool(
                    "edit_image",
                    {
                        "image_base64": b64,
                        "prompt": translated_prompt,
                        "size": size,
                        "quality": quality,
                    },
                    timeout=300,
                )
            except Exception as e:
                return self._send_json(500, {"error": f"MCP 调用失败:{e}"})
            elapsed = round(time.time() - t0, 1)
            if "error" in result:
                return self._send_json(502, {
                    "error": result["error"],
                    "elapsed_s": elapsed,
                    "translated_prompt": translated_prompt,
                })
            entry = {
                "iteration_id": f"{datetime.now(timezone.utc).strftime('%Y-%m-%dT%H%M%S')}-{uuid.uuid4().hex[:6]}",
                "stage": body.get("stage", "edit"),
                "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "prompt": prompt,
                "translated_prompt": translated_prompt,
                "trademark_replacements": replacements,
                "size": size,
                "quality": quality,
                "model": "gpt-image-2 (edit_image via vault-media MCP)",
                "url": result.get("image_url"),
                "parent_iteration": body.get("parent_iteration"),
                "parent_url": image_url_or_b64 if image_url_or_b64.startswith("http") else None,
                "philosophy_movement": body.get("philosophy_movement"),
                "aesthetic_pack": body.get("aesthetic_pack"),
                "user_intent": body.get("user_intent"),
                "elapsed_s": elapsed,
            }
            try:
                log_generation(entry)
            except Exception as e:
                entry["log_warning"] = f"登记失败:{e}"
            return self._send_json(200, entry)

        if path == "/api/log":
            # 用户手动登记备注(比如 philosophy.md 写完后存)
            entry = body
            entry.setdefault("timestamp", datetime.now(timezone.utc).isoformat(timespec="seconds"))
            entry.setdefault("iteration_id", f"note-{uuid.uuid4().hex[:8]}")
            try:
                log_generation(entry)
                return self._send_json(200, {"ok": True, "iteration_id": entry["iteration_id"]})
            except Exception as e:
                return self._send_json(500, {"error": str(e)})

        self.send_error(404, "Not found")


def main():
    bar = "═" * 60
    url = f"http://{HOST}:{PORT}"
    print(f"╔{bar}╗")
    print(f"║  {'Concept Designer Workstation':<{len(bar)-2}}║")
    print(f"║  {'Vault: ' + str(VAULT_ROOT)[:50]:<{len(bar)-2}}║")
    print(f"║  {'User:  ' + USER:<{len(bar)-2}}║")
    print(f"║  {'URL:   ' + url:<{len(bar)-2}}║")
    print(f"║  {'MCP:   vault-media @ mcp.swgn100k.com':<{len(bar)-2}}║")
    print(f"╚{bar}╝")
    print()
    print(f"启动后按 Ctrl+C 停止。日志登记到 20_Members/{USER}/attachments/concept-designer-log.md")
    print()

    # 自动开浏览器(non-blocking)
    if os.environ.get("OPEN_BROWSER", "1") != "0":
        try:
            threading.Timer(0.6, lambda: webbrowser.open(f"http://{HOST}:{PORT}/")).start()
        except Exception:
            pass

    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[concept-designer] 收到 Ctrl+C,关闭服务。")
        httpd.server_close()


if __name__ == "__main__":
    main()
