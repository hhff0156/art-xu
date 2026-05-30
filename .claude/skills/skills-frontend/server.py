#!/usr/bin/env python3
"""
文案工作台 · 本机 PoC 后端(Python 3 标准库,0 依赖)
==========================================================

启动:
  cd <vault 根目录>
  WORKSTATION_USER=<你在 20_Members 下的目录名> python .claude/skills/skills-frontend/server.py
  → 浏览器打开 http://localhost:8731

提供的 endpoint:
  GET  /                       → serve index.html
  GET  /api/ips                → 列出自动发现的 IP(扫 2-领域 Areas/*-IP/)
  GET  /api/stories?ip=<IP>    → 列出该 IP 下的故事
  GET  /api/state?ip=&story=   → 读 state/current.md + used-experts.md
  GET  /api/skill?name=        → 解析 skill 草稿的 SKILL.md (frontmatter + body)
  GET  /api/dry-run?ip=&story=&skill=
                                → dry-run:列出 skill 会加载什么、写到哪里、canon-lint 结果
  POST /api/lint               → 跑 ip-canon-lint/lint.py {"path": "..."}

设计原则:
- 只读 vault,不写 vault。任何写操作要走治理流程
- 用 vault 根目录(== 启动时 cwd)作为 base path
- 跨平台,Python 3.9+ 标准库
"""
from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Iterator

# ============================================================
# 配置
# ============================================================
PORT_BASE = 8731       # 优先端口
PORT_RANGE = 10        # 试 8731 .. 8740,第一个空闲的赢
PORT = PORT_BASE       # 实际端口,启动时被 pick_port() 改写
CLAUDE_BIN = os.environ.get("CLAUDE_BIN", "claude")
VAULT_ROOT = Path.cwd()
HTML_FILE = Path(__file__).parent / "index.html"
STATE_HTML_FILE = Path(__file__).parent / "state.html"
LESSONS_HTML_FILE = Path(__file__).parent / "lessons.html"

AREAS = VAULT_ROOT / "2-领域 Areas"
PROJECTS = VAULT_ROOT / "1-项目 Projects"
CROSS_IP_TASTE = AREAS / "创作管线方法论" / "作者品味-跨IP.md"
PLATFORM_TALENT = VAULT_ROOT / "3-资源 Resources" / "平台层-人才库"
PLATFORM_METHOD = VAULT_ROOT / "3-资源 Resources" / "平台层-方法论银行"


def detect_user() -> str:
    """确定当前成员目录名:环境变量 > 唯一成员目录自动取 > 留空(UI 提示配置)。"""
    u = os.environ.get("WORKSTATION_USER", "").strip()
    if u:
        return u
    members = VAULT_ROOT / "20_Members"
    if members.is_dir():
        dirs = [d.name for d in members.iterdir() if d.is_dir() and not d.name.startswith(".")]
        if len(dirs) == 1:
            return dirs[0]
    return ""


WORKSTATION_USER = detect_user()
DRAFTS_SKILLS = (
    VAULT_ROOT / "20_Members" / WORKSTATION_USER / "Drafts" / "skills"
    if WORKSTATION_USER else None
)

# IP→项目目录的可选覆盖:同目录 ip-map.json = { "<IP key>": "<1-项目 Projects 下的目录名>" }
_IP_MAP_OVERRIDE: dict = {}
_ip_map_file = Path(__file__).parent / "ip-map.json"
if _ip_map_file.exists():
    try:
        _IP_MAP_OVERRIDE = json.loads(_ip_map_file.read_text(encoding="utf-8"))
    except Exception:
        _IP_MAP_OVERRIDE = {}


def _norm(s: str) -> str:
    return re.sub(r"[-_\s]", "", s)


def _match_project_dir(ip_key: str) -> Path:
    """把 IP key 对到 1-项目 Projects 下的目录:覆盖表 > 精确 > 归一化相等 > 归一化包含;都不中回退 PROJECTS/key。"""
    if ip_key in _IP_MAP_OVERRIDE:
        return PROJECTS / _IP_MAP_OVERRIDE[ip_key]
    fallback = PROJECTS / ip_key
    if not PROJECTS.is_dir():
        return fallback
    if (PROJECTS / ip_key).is_dir():
        return PROJECTS / ip_key
    nk = _norm(ip_key)
    dirs = [d for d in PROJECTS.iterdir() if d.is_dir() and not d.name.startswith(".")]
    for d in dirs:
        if _norm(d.name) == nk:
            return d
    for d in dirs:
        nd = _norm(d.name)
        if nk and (nk in nd or nd in nk):
            return d
    return fallback


def discover_ips() -> dict:
    """扫 2-领域 Areas/*-IP/,自动发现 IP + canon 模式(canon=A / 超canon=B)+ 项目目录。"""
    out: dict = {}
    if not AREAS.is_dir():
        return out
    for area in sorted(AREAS.iterdir()):
        if not area.is_dir() or not area.name.endswith("-IP"):
            continue
        key = area.name[:-3]  # 去掉结尾 "-IP"
        if (area / "canon").is_dir():
            canon_dir, canon_mode = area / "canon", "A"
        elif (area / "超canon").is_dir():
            canon_dir, canon_mode = area / "超canon", "B"
        else:
            canon_dir, canon_mode = None, None
        proj = _match_project_dir(key)
        out[key] = {
            "area_dir": area,
            "canon_dir": canon_dir,
            "canon_mode": canon_mode,
            "method_bank": area / "方法论银行",
            "projects": proj,
            "project_name": proj.name,
        }
    return out


IP_DIRS = discover_ips()
IP_DIR_NAME = {k: v["project_name"] for k, v in IP_DIRS.items()}


# ============================================================
# 工具函数
# ============================================================
def parse_frontmatter(text: str) -> tuple[dict, str]:
    """极简 frontmatter 解析(只支持 key: value 与 key: [a, b])"""
    if not text.startswith("---\n"):
        return {}, text
    try:
        end = text.index("\n---\n", 4)
    except ValueError:
        return {}, text
    fm_raw = text[4:end]
    body = text[end + 5 :]
    fm: dict = {}
    for line in fm_raw.split("\n"):
        line = line.rstrip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        fm[key.strip()] = val.strip()
    return fm, body


def list_stories(ip: str) -> list[str]:
    proj = IP_DIRS[ip]["projects"]
    if not proj.exists():
        return []
    out = []
    for child in sorted(proj.iterdir()):
        if child.is_dir() and not child.name.startswith("."):
            out.append(child.name)
    return out


def read_story_state(ip: str, story: str) -> dict:
    base = IP_DIRS[ip]["projects"] / story
    state_dir = base / "state"
    used_md = state_dir / "used-experts.md"
    current_md = state_dir / "current.md"

    artifacts = {}
    for f in base.iterdir() if base.exists() else []:
        if f.is_file() and f.suffix == ".md":
            artifacts[f.name] = f.stat().st_size

    state = {
        "ip": ip,
        "story": story,
        "story_dir": str(base.relative_to(VAULT_ROOT)) if base.exists() else None,
        "story_dir_exists": base.exists(),
        "state_dir_exists": state_dir.exists(),
        "current": None,
        "used_experts": [],
        "artifacts": artifacts,
        "work_files": [],
    }

    if current_md.exists():
        fm, _ = parse_frontmatter(current_md.read_text(encoding="utf-8"))
        state["current"] = fm
    if used_md.exists():
        fm, _ = parse_frontmatter(used_md.read_text(encoding="utf-8"))
        state["used_experts"] = fm.get("used", [])

    work_dir = base / ".work"
    if work_dir.exists():
        state["work_files"] = sorted(p.name for p in work_dir.iterdir() if p.is_file())

    return state


def read_skill(name: str) -> dict:
    """读 skill(优先团队 .claude/skills/,fallback 当前成员 Drafts/skills/)"""
    candidates = [VAULT_ROOT / ".claude" / "skills" / name / "SKILL.md"]
    if DRAFTS_SKILLS:
        candidates.append(DRAFTS_SKILLS / name / "SKILL.md")
    for p in candidates:
        if p.exists():
            text = p.read_text(encoding="utf-8")
            fm, body = parse_frontmatter(text)
            return {
                "name": name,
                "found": True,
                "source": str(p.relative_to(VAULT_ROOT)),
                "frontmatter": fm,
                "body": body,
            }
    return {"name": name, "found": False, "source": None}


def run_canon_lint(target_path: str) -> dict:
    """跑 ip-canon-lint/lint.py"""
    lint_py = VAULT_ROOT / ".claude" / "skills" / "ip-canon-lint" / "lint.py"
    if not lint_py.exists() and DRAFTS_SKILLS:
        lint_py = DRAFTS_SKILLS / "ip-canon-lint" / "lint.py"
    if not lint_py.exists():
        return {"ok": False, "code": -1, "stdout": "", "stderr": "lint.py 找不到"}
    r = subprocess.run(
        [sys.executable, str(lint_py), target_path],
        capture_output=True,
        text=True,
        timeout=5,
    )
    return {
        "ok": r.returncode == 0,
        "code": r.returncode,
        "stdout": r.stdout.strip(),
        "stderr": r.stderr.strip(),
    }


# ============================================================
# Dry-run:模拟一次 skill 调度
# ============================================================
# 每个 expert skill 对应的「会加载哪些文件」清单(基于 SKILL.md §1)
EXPERT_LOAD_PLAN: dict[str, dict] = {
    "ip-expert-reviewer": {
        "phase": "P1",
        "stage": 5,
        "expert": "评论审稿大师",
        "standards": [
            "3-资源 Resources/平台层-人才库/评论审稿大师.md",
            "3-资源 Resources/平台层-方法论银行/审稿方法.md",
        ],
        "manuscript_required": ["{story}树状图.md", "{story}鱼骨图.md"],
        "write_target": "1-项目 Projects/{ip_dir}/{story}/.work/{story}-审稿-{timestamp}.md",
    },
    "ip-expert-writer": {
        "phase": "P2",
        "stage": 6,
        "expert": "写作执行大师",
        "standards": [
            "3-资源 Resources/平台层-人才库/写作执行大师.md",
            "3-资源 Resources/平台层-人才库/作家风格大师.md",
            "3-资源 Resources/平台层-方法论银行/人物方法.md",
            "3-资源 Resources/平台层-方法论银行/冲突方法.md",
            "3-资源 Resources/平台层-方法论银行/结构方法.md",
        ],
        "manuscript_required": [
            "{story}树状图.md",
            "{story}鱼骨图.md",
            "{story}审稿.md",
        ],
        "write_target": "1-项目 Projects/{ip_dir}/{story}/.work/{story}写作执行文档-v{N}.md",
    },
    "ip-expert-editor": {
        "phase": "P3",
        "stage": 12,
        "expert": "责编大师",
        "standards": [
            "3-资源 Resources/平台层-人才库/责编大师.md",
            "3-资源 Resources/平台层-方法论银行/审稿方法.md",
            "3-资源 Resources/平台层-方法论银行/节奏方法.md",
            "3-资源 Resources/平台层-方法论银行/人物方法.md",
        ],
        "manuscript_required": ["{story}小说.md"],
        "write_target": "1-项目 Projects/{ip_dir}/{story}/.work/{story}小说责编-v{N}.md",
    },
}

# 触发语 → skill 名 的关键词匹配表
# 顺序敏感:先匹配到的赢
TRIGGER_PATTERNS = [
    ("ip-expert-reviewer", ["结构稿提交审稿", "开始审稿", "跑审稿大师", "审稿大师"]),
    ("ip-expert-writer",   ["开始写作执行", "跑写作执行", "跑写执", "写作执行大师"]),
    ("ip-expert-editor",   ["进入责编", "跑责编大师", "跑责编", "责编大师"]),
]


def parse_trigger(message: str) -> str | None:
    for skill_name, kws in TRIGGER_PATTERNS:
        for kw in kws:
            if kw in message:
                return skill_name
    return None


# ============================================================
# Lessons 查看/编辑
# ============================================================
def _lesson_roots(ip: str, story: str | None) -> list[tuple[str, Path]]:
    """返回当前 IP / 故事的 lessons 候选目录(scope_label, abs_path)。"""
    if ip not in IP_DIRS:
        return []
    roots: list[tuple[str, Path]] = []
    # IP 层(canon 边的 task/lessons)
    ip_lessons = IP_DIRS[ip]["area_dir"] / "task" / "lessons"
    roots.append(("ip", ip_lessons))
    # 故事层
    if story:
        story_lessons = IP_DIRS[ip]["projects"] / story / "task" / "lessons"
        roots.append(("story", story_lessons))
    return roots


def list_lessons(ip: str, story: str | None) -> dict:
    if ip not in IP_DIRS:
        return {"error": "未知 IP", "groups": []}
    groups = []
    for scope, root in _lesson_roots(ip, story):
        items: list[dict] = []
        exists = root.exists()
        if exists:
            for p in sorted(root.iterdir()):
                if p.is_file() and p.suffix == ".md":
                    fm, _ = parse_frontmatter(p.read_text(encoding="utf-8", errors="replace"))
                    items.append({
                        "filename": p.name,
                        "rel_path": str(p.relative_to(VAULT_ROOT)),
                        "size": p.stat().st_size,
                        "mtime": int(p.stat().st_mtime),
                        "tags": fm.get("tags", ""),
                        "scope": fm.get("scope", ""),
                    })
        groups.append({
            "scope": scope,
            "root": str(root.relative_to(VAULT_ROOT)) if root.is_relative_to(VAULT_ROOT) else str(root),
            "exists": exists,
            "items": items,
        })
    return {"ip": ip, "story": story, "groups": groups}


def _safe_lesson_path(rel_path: str, ip: str, story: str | None) -> Path | None:
    """把前端发过来的相对路径校验到当前 IP / 故事允许的 lessons 目录里;非法返回 None。"""
    if not rel_path or ".." in rel_path.split("/") or rel_path.startswith("/"):
        return None
    if not rel_path.endswith(".md"):
        return None
    candidate = (VAULT_ROOT / rel_path).resolve()
    for _, root in _lesson_roots(ip, story):
        try:
            root_resolved = root.resolve()
        except FileNotFoundError:
            # 父目录可能不存在(允许新建),但仍可校验前缀
            root_resolved = root
        try:
            candidate.relative_to(root_resolved)
            return candidate
        except ValueError:
            continue
    return None


def read_lesson(rel_path: str, ip: str, story: str | None) -> dict:
    p = _safe_lesson_path(rel_path, ip, story)
    if p is None:
        return {"ok": False, "error": "路径不在当前 IP / 故事的 lessons 目录范围内"}
    if not p.exists():
        return {"ok": False, "error": "文件不存在"}
    text = p.read_text(encoding="utf-8", errors="replace")
    return {
        "ok": True,
        "rel_path": rel_path,
        "size": p.stat().st_size,
        "mtime": int(p.stat().st_mtime),
        "content": text,
    }


def write_lesson(rel_path: str, content: str, ip: str, story: str | None) -> dict:
    p = _safe_lesson_path(rel_path, ip, story)
    if p is None:
        return {"ok": False, "error": "路径不在当前 IP / 故事的 lessons 目录范围内"}
    if not isinstance(content, str):
        return {"ok": False, "error": "content 必须是字符串"}
    # 父目录可能不存在(故事层第一条 lesson),先建
    p.parent.mkdir(parents=True, exist_ok=True)
    # 备份原文(如果有)到 .work/ 下,避免误覆盖无法回滚
    if p.exists():
        try:
            _buser = WORKSTATION_USER or "_shared"
            backup_dir = VAULT_ROOT / "20_Members" / _buser / ".workstation" / "skills-frontend-lesson-backups"
            backup_dir.mkdir(parents=True, exist_ok=True)
            import datetime as _dt
            stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            (backup_dir / f"{stamp}-{p.name}").write_text(
                p.read_text(encoding="utf-8", errors="replace"), encoding="utf-8"
            )
        except Exception:
            pass
    p.write_text(content, encoding="utf-8")
    return {
        "ok": True,
        "rel_path": str(p.relative_to(VAULT_ROOT)),
        "size": p.stat().st_size,
        "mtime": int(p.stat().st_mtime),
    }


def create_story(ip: str, story: str) -> dict:
    """新建一个故事:创建 state/ timeline/ .work/ 子目录 + 初始 current.md / history.md"""
    if ip not in IP_DIR_NAME:
        return {"ok": False, "error": f"未知 IP: {ip}"}
    if not story or any(c in story for c in '\\/:*?"<>|'):
        return {"ok": False, "error": "故事名为空或含非法字符"}
    proj_dir = IP_DIRS[ip]["projects"] / story
    if proj_dir.exists():
        return {"ok": False, "error": f"已存在: {proj_dir.relative_to(VAULT_ROOT)}"}
    # 创建目录
    (proj_dir / "state").mkdir(parents=True, exist_ok=True)
    (proj_dir / "timeline").mkdir(parents=True, exist_ok=True)
    (proj_dir / ".work").mkdir(parents=True, exist_ok=True)
    # 初始 state/current.md
    current_md = proj_dir / "state" / "current.md"
    current_md.write_text(
        f"""---
story: {story}
ip: {ip}
stage: 1
phase: P1
created: {__import__('datetime').datetime.now().isoformat(timespec='seconds')}
---

# {story} · 状态笔记

由 文案工作台 PoC 自动初始化。每次通过 gate 后,本文件 frontmatter 由对应 skill 更新。
""",
        encoding="utf-8",
    )
    # 初始 timeline/history.md
    history_md = proj_dir / "timeline" / "history.md"
    history_md.write_text(
        f"""---
story: {story}
ip: {ip}
type: timeline-history
---

# {story} · 阶段流转日志

(每次 stage 推进 / gate 通过会在此追加一行)
""",
        encoding="utf-8",
    )
    return {
        "ok": True,
        "story": story,
        "created": [
            str((proj_dir / "state" / "current.md").relative_to(VAULT_ROOT)),
            str((proj_dir / "timeline" / "history.md").relative_to(VAULT_ROOT)),
            str((proj_dir / ".work").relative_to(VAULT_ROOT)) + "/",
        ],
    }


# ============================================================
# Claude CLI 实时流(镜像 transmodal-workstation 的实现)
# ============================================================
def build_current_context(ip: str, story: str) -> str:
    """显式告诉 claude 当前操作的 IP × Story —— 必须每轮都新拼,不能依赖静态 system prompt"""
    ip_dir = IP_DIR_NAME.get(ip, ip)
    return f"""

[CURRENT WORK CONTEXT · 每轮都重新设定 · 绝对权威]
==================================================
本轮对话的**当前操作目标**:
  - Active IP    : {ip}
  - Active Story : {story}
  - Story dir    : 1-项目 Projects/{ip_dir}/{story}/

所有 SKILL.md、CLAUDE.md、对话中出现的 `{{故事}}` / `{{IP}}` / `[故事名]` 占位符,
**一律解释为上面这个 Active Story / Active IP**,不许擅自换成其它故事。

特别注意:
- 即使 vault 里其它故事有更齐备的产物,也**不准跑去读它们的目录**
- 即使触发语没显式带故事名(比如用户只说"开始写作执行"),也按 Active Story = **{story}** 解释
- 跨故事读取(比如想参考别的故事的鱼骨图)必须先**显式问用户**确认
=================================================="""


def build_claude_args(
    *,
    ip: str,
    story: str,
    session_id: str | None,
    model: str | None,
    effort: str | None,
    yolo: bool,
) -> list[str]:
    full_system_prompt = system_prompt() + build_current_context(ip, story)
    args = [
        "-p",
        "--input-format", "stream-json",
        "--output-format", "stream-json",
        "--include-partial-messages",
        "--verbose",
        "--permission-mode", "bypassPermissions" if yolo else "acceptEdits",
        "--add-dir", str(VAULT_ROOT),
        "--append-system-prompt", full_system_prompt,
    ]
    mcp_cfg = VAULT_ROOT / ".claude" / "mcp.json"
    if mcp_cfg.exists():
        args += ["--mcp-config", str(mcp_cfg)]
    if session_id:
        args += ["--resume", session_id]
    if model:
        args += ["--model", model]
    if effort:
        args += ["--effort", effort]
    return args


def system_prompt() -> str:
    """运行时构建系统提示:用自动发现的 IP 列表 + 当前成员,不写死任何 IP / 用户名。"""
    ip_list = " / ".join(IP_DIRS.keys()) or "(尚未发现 IP — 检查 2-领域 Areas/*-IP/)"
    user = WORKSTATION_USER or "(未设置 — 请设 WORKSTATION_USER 环境变量)"
    return f"""[文案工作台 · runtime context]
You are inside {user}'s Obsidian vault at {VAULT_ROOT}.
Current user: {user} (workspace: 20_Members/{user}/).

This vault drives narrative IP production. IPs auto-discovered in this vault: {ip_list}.
Strict workflow conventions live in CLAUDE.md — read it ONCE per session if you haven't seen it in the transcript yet.

[Skills — read on demand; prefer .claude/skills/<name>/, fallback 20_Members/{user}/Drafts/skills/<name>/]
When the user sends a trigger phrase, FIRST read the matching SKILL.md, THEN follow its loading order:
- "结构稿提交审稿" / "开始审稿"   → ip-expert-reviewer
- "开始写作执行" / "跑写执"        → ip-expert-writer
- "进入责编" / "跑责编"            → ip-expert-editor
Supporting skills (read when relevant): ip-canon-lint (+ lint.py), ip-experts-roster, ip-pipeline-router.

[Hard rules — never violate]
1. Canon path protection: NEVER write to paths matching CLAUDE.md "Canon 路径的特殊保护" — `canon` / `超canon` / `_canon-*`. If unsure, run ip-canon-lint's lint.py on the target first.
2. Governance class changes (CLAUDE.md / SOUL.md / canon files / .gitignore / team-shared configs): only DRAFT to 20_Members/{user}/Drafts/, never directly Edit/Write.
3. L-011: same expert cannot be reused within one story. Check `{{故事}}/state/used-experts.md` before invoking an expert role.
4. Skill outputs go to `{{故事}}/.work/` first, NEVER directly to `{{故事}}/`. Only the user moves them out.

[Response style]
- 简洁、结构化、中文为主
- 用表格/列表说明,避免大段散文
- 不主动总结闲聊
"""


def claude_stream(
    user_message: str,
    images: list[dict] | None,
    session_id: str | None,
    model: str | None,
    effort: str | None,
    yolo: bool,
    ip: str = "",
    story: str = "",
) -> Iterator[bytes]:
    """spawn claude CLI,把 stdout 解析后产出 NDJSON bytes(直接给前端)"""
    images = images or []
    args = [CLAUDE_BIN] + build_claude_args(
        ip=ip, story=story,
        session_id=session_id, model=model, effort=effort, yolo=yolo,
    )

    def emit(obj: dict) -> bytes:
        return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")

    try:
        proc = subprocess.Popen(
            args,
            cwd=str(VAULT_ROOT),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            bufsize=0,
            env={**os.environ},
        )
    except FileNotFoundError:
        yield emit({"error": f"找不到 claude CLI(尝试设置 CLAUDE_BIN 环境变量)"})
        return
    except Exception as e:
        yield emit({"error": f"spawn 失败: {e}"})
        return

    # 构造 user 事件
    if images:
        content: list = [{"type": "text", "text": user_message}]
        for img in images:
            content.append({
                "type": "image",
                "source": {"type": "base64", "media_type": img["media_type"], "data": img["data"]},
            })
    else:
        content = user_message  # type: ignore
    user_event = {"type": "user", "message": {"role": "user", "content": content}}

    try:
        proc.stdin.write((json.dumps(user_event, ensure_ascii=False) + "\n").encode("utf-8"))
        proc.stdin.close()
    except Exception as e:
        yield emit({"error": f"写 stdin 失败: {e}"})
        try: proc.kill()
        except: pass
        return

    # stderr 后台收(出错时回显)
    stderr_chunks: list[str] = []
    def drain_stderr():
        try:
            for chunk in iter(lambda: proc.stderr.read(4096), b""):
                stderr_chunks.append(chunk.decode("utf-8", errors="replace"))
        except Exception:
            pass
    t = threading.Thread(target=drain_stderr, daemon=True)
    t.start()

    first_session_emitted = bool(session_id)

    # 解析 stdout line-by-line
    try:
        for raw in proc.stdout:
            line = raw.decode("utf-8", errors="replace").strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            for out in process_claude_event(ev, first_session_emitted):
                if "session_id" in out:
                    first_session_emitted = True
                yield emit(out)
    except Exception as e:
        yield emit({"error": f"读 stdout 异常: {e}"})

    code = proc.wait()
    if code != 0:
        detail = ("".join(stderr_chunks))[-800:].strip() or f"exit {code}"
        yield emit({"error": f"claude 退出 ({code}): {detail}"})
    yield emit({"done": True})


def process_claude_event(ev: dict, first_session_emitted: bool) -> Iterator[dict]:
    """把 claude stream-json 事件翻译成前端用的简化 NDJSON 事件"""
    t = ev.get("type")
    if t == "system":
        if ev.get("subtype") == "init" and not first_session_emitted and ev.get("session_id"):
            yield {"session_id": ev["session_id"]}
    elif t == "stream_event":
        inner = ev.get("event") or {}
        if inner.get("type") == "content_block_delta":
            delta = inner.get("delta") or {}
            if delta.get("type") == "text_delta" and isinstance(delta.get("text"), str):
                yield {"delta": delta["text"]}
    elif t == "assistant":
        msg = ev.get("message") or {}
        for block in msg.get("content") or []:
            if block.get("type") == "tool_use" and block.get("id") and block.get("name"):
                yield {
                    "tool_use": {
                        "id": block["id"],
                        "name": block["name"],
                        "input": block.get("input", {}),
                    }
                }
    elif t == "user":
        msg = ev.get("message") or {}
        for block in msg.get("content") or []:
            if block.get("type") == "tool_result" and block.get("tool_use_id"):
                raw = block.get("content")
                if not isinstance(raw, str):
                    raw = json.dumps(raw, ensure_ascii=False)
                yield {
                    "tool_result": {
                        "tool_use_id": block["tool_use_id"],
                        "content": raw,
                        "is_error": bool(block.get("is_error")),
                    }
                }
    elif t == "result":
        usage = ev.get("usage") or {}
        model_usage = ev.get("modelUsage") or {}
        if usage and model_usage:
            first_model = next(iter(model_usage), None)
            ctx = (model_usage.get(first_model) or {}).get("contextWindow", 0) if first_model else 0
            if ctx > 0:
                used = (
                    (usage.get("input_tokens") or 0)
                    + (usage.get("cache_creation_input_tokens") or 0)
                    + (usage.get("cache_read_input_tokens") or 0)
                    + (usage.get("output_tokens") or 0)
                )
                yield {
                    "usage": {
                        "contextPercent": min(100.0, used / ctx * 100),
                        "model": first_model,
                    }
                }


def handle_chat(ip: str, story: str, message: str) -> dict:
    """对话入口:目前 PoC 只做 dry-run,未来可换成 spawn claude CLI"""
    skill = parse_trigger(message)
    if skill:
        dr = dry_run(ip, story, skill)
        if dr.get("ok") is False and "reason" in dr:
            return {
                "type": "text-error",
                "content": dr["reason"],
            }
        return {"type": "dry-run", "dry_run": dr}
    # 未识别触发语 → 提示
    return {
        "type": "text",
        "content": (
            "未识别到已注册的触发语。当前 PoC 支持的关键词:\n"
            "  · P1 审稿:结构稿提交审稿 / 开始审稿 / 跑审稿大师\n"
            "  · P2 写执:开始写作执行 / 跑写执 / 跑写作执行大师\n"
            "  · P3 责编:进入责编 / 跑责编大师 / 跑责编\n\n"
            "提示:可以直接点上方的 P1/P2/P3 三个按钮,会自动拼好触发语再发送。\n\n"
            "(PoC 期发送都是 dry-run 模拟,不实际调用 Claude。)"
        ),
    }


def novel_for_ip(ip: str) -> list[str]:
    """该 IP 的 canon 语境:动态列出 canon/超canon 目录下的 .md + 跨 IP 品味文件(若存在)。"""
    info = IP_DIRS.get(ip) or {}
    out: list[str] = []
    canon_dir = info.get("canon_dir")
    if canon_dir and Path(canon_dir).is_dir():
        for p in sorted(Path(canon_dir).glob("*.md")):
            out.append(str(p.relative_to(VAULT_ROOT)))
    if CROSS_IP_TASTE.exists():
        out.append(str(CROSS_IP_TASTE.relative_to(VAULT_ROOT)))
    return out


def dry_run(ip: str, story: str, skill_name: str) -> dict:
    plan = EXPERT_LOAD_PLAN.get(skill_name)
    if not plan:
        return {"ok": False, "reason": f"未知 skill: {skill_name}"}

    ip_dir = IP_DIR_NAME[ip]
    state = read_story_state(ip, story)

    # === 校验 ===
    checks = []

    # L-011
    used_names = [u.get("expert") if isinstance(u, dict) else None for u in state["used_experts"]]
    l011 = plan["expert"] in used_names
    checks.append({
        "name": "L-011 同故事不复用专家",
        "ok": not l011,
        "detail": f"{plan['expert']} 已用过" if l011 else f"{plan['expert']} 未用过",
    })

    # Manuscript required
    artifacts = state["artifacts"]
    missing = []
    required_filled = []
    for req in plan["manuscript_required"]:
        actual = req.replace("{story}", story)
        if actual in artifacts:
            required_filled.append({"name": actual, "size": artifacts[actual]})
        else:
            missing.append(actual)
    checks.append({
        "name": "MANUSCRIPTS 前置产物",
        "ok": not missing,
        "detail": f"全部存在({len(required_filled)} 个)" if not missing else f"缺失:{', '.join(missing)}",
    })

    # === canon-lint on write target ===
    write_target = plan["write_target"].replace("{ip_dir}", ip_dir).replace("{story}", story).replace("{N}", "1").replace("{timestamp}", "20260527-XXXX")
    lint = run_canon_lint(write_target)
    checks.append({
        "name": "canon-lint(写入目标)",
        "ok": lint["ok"],
        "detail": lint["stdout"] or lint["stderr"],
    })

    # === Load plan ===
    novel = novel_for_ip(ip)
    loaded = {
        "STANDARDS": [{"path": p, "exists": (VAULT_ROOT / p).exists()} for p in plan["standards"]],
        "NOVEL": [{"path": p, "exists": (VAULT_ROOT / p).exists()} for p in novel],
        "MANUSCRIPTS": [{"path": f"1-项目 Projects/{ip_dir}/{story}/{f['name']}", "exists": True, "size": f["size"]} for f in required_filled],
    }

    all_ok = all(c["ok"] for c in checks)

    return {
        "ok": all_ok,
        "skill": skill_name,
        "ip": ip,
        "story": story,
        "phase": plan["phase"],
        "stage": plan["stage"],
        "expert": plan["expert"],
        "checks": checks,
        "loaded": loaded,
        "write_target": write_target,
        "verdict": (
            "✓ Dry-run 全通过,可以让真实 Claude 跑这个 skill"
            if all_ok
            else "✗ 有 gate 不通过,先解决上述问题再跑"
        ),
    }


# ============================================================
# HTTP Handler
# ============================================================
class Handler(BaseHTTPRequestHandler):
    def _send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, path: Path):
        if not path.exists():
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"index.html not found")
            return
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        path = parsed.path

        if path == "/" or path == "/index.html":
            self._send_html(HTML_FILE)
        elif path == "/state.html":
            self._send_html(STATE_HTML_FILE)
        elif path == "/lessons.html":
            self._send_html(LESSONS_HTML_FILE)
        elif path == "/api/ips":
            self._send_json({"ips": list(IP_DIRS.keys()), "ip_dirs": IP_DIR_NAME})
        elif path == "/api/stories":
            ip = qs.get("ip", [""])[0]
            if ip not in IP_DIRS:
                self._send_json({"error": "未知 IP"}, 400)
                return
            self._send_json({"ip": ip, "stories": list_stories(ip)})
        elif path == "/api/state":
            ip = qs.get("ip", [""])[0]
            story = qs.get("story", [""])[0]
            if ip not in IP_DIRS or not story:
                self._send_json({"error": "缺 ip 或 story"}, 400)
                return
            self._send_json(read_story_state(ip, story))
        elif path == "/api/skill":
            name = qs.get("name", [""])[0]
            self._send_json(read_skill(name))
        elif path == "/api/lessons":
            ip = qs.get("ip", [""])[0]
            story = qs.get("story", [""])[0] or None
            if ip not in IP_DIRS:
                self._send_json({"error": "未知 IP"}, 400)
                return
            self._send_json(list_lessons(ip, story))
        elif path == "/api/lesson":
            ip = qs.get("ip", [""])[0]
            story = qs.get("story", [""])[0] or None
            rp = qs.get("path", [""])[0]
            if ip not in IP_DIRS or not rp:
                self._send_json({"ok": False, "error": "缺 ip / path"}, 400)
                return
            self._send_json(read_lesson(rp, ip, story))
        elif path == "/api/dry-run":
            ip = qs.get("ip", [""])[0]
            story = qs.get("story", [""])[0]
            skill = qs.get("skill", [""])[0]
            self._send_json(dry_run(ip, story, skill))
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b""
        try:
            data = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            self._send_json({"error": "bad json"}, 400)
            return

        if parsed.path == "/api/lint":
            target = data.get("path", "")
            if not target:
                self._send_json({"error": "缺 path"}, 400)
                return
            self._send_json(run_canon_lint(target))
        elif parsed.path == "/api/chat":
            ip = data.get("ip", "")
            story = data.get("story", "")
            message = data.get("message", "")
            if not ip or not story or not message:
                self._send_json({"error": "缺 ip / story / message"}, 400)
                return
            self._send_json(handle_chat(ip, story, message))
        elif parsed.path == "/api/chat-stream":
            # 真接 claude CLI · NDJSON 流式
            ip = data.get("ip", "")
            story = data.get("story", "")
            message = data.get("message", "")
            if not ip or not story or not message:
                self._send_json({"error": "缺 ip / story / message"}, 400)
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("X-Accel-Buffering", "no")
            self.send_header("Connection", "close")
            self.end_headers()
            try:
                for chunk in claude_stream(
                    user_message=message,
                    images=data.get("images"),
                    session_id=data.get("sessionId"),
                    model=data.get("model"),
                    effort=data.get("effort"),
                    yolo=data.get("yolo", True),
                    ip=ip,
                    story=story,
                ):
                    self.wfile.write(chunk)
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                pass  # 客户端断开
            return
        elif parsed.path == "/api/lesson":
            ip = data.get("ip", "")
            story = data.get("story") or None
            rp = data.get("path", "")
            content = data.get("content", "")
            if ip not in IP_DIRS or not rp:
                self._send_json({"ok": False, "error": "缺 ip / path"}, 400)
                return
            self._send_json(write_lesson(rp, content, ip, story))
        elif parsed.path == "/api/create-story":
            ip = data.get("ip", "")
            story = data.get("story", "")
            self._send_json(create_story(ip, story))
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write(f"[server] {fmt % args}\n")


# ============================================================
# 入口
# ============================================================
def pick_port() -> int:
    """从 PORT_BASE 起,顺序试 PORT_RANGE 个端口,返回第一个空闲的。都被占就抛"""
    for offset in range(PORT_RANGE):
        p = PORT_BASE + offset
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    raise RuntimeError(
        f"端口 {PORT_BASE}..{PORT_BASE + PORT_RANGE - 1} 全被占;请释放后再跑,"
        f"或调大 server.py 顶部的 PORT_RANGE"
    )


class LoopbackOnlyServer(ThreadingHTTPServer):
    """ThreadingHTTPServer with SO_REUSEADDR set.

    Always bound to 127.0.0.1 only — no external exposure, no auth.
    """
    allow_reuse_address = True


def main():
    global PORT
    PORT = pick_port()

    # 健康检查 + 大字提示
    drafts_ok = bool(DRAFTS_SKILLS and DRAFTS_SKILLS.exists())
    vault_looks_right = (VAULT_ROOT / "CLAUDE.md").exists()
    ip_summary = " / ".join(IP_DIRS.keys()) or "(none — 检查 2-领域 Areas/*-IP/)"

    bar = "=" * 60
    print(bar)
    print(f"  文案工作台 · PoC")
    print(bar)
    print(f"  VAULT_ROOT   = {VAULT_ROOT}")
    print(f"  CLAUDE.md    = {'✓ 找到(像 vault 根目录)' if vault_looks_right else '✗ 没找到 ← cwd 可能不对!'}")
    print(f"  WORKSTATION_USER = {WORKSTATION_USER or '✗ 未设置 ← 设 WORKSTATION_USER 环境变量(成员相关功能受限)'}")
    print(f"  发现的 IP     = {ip_summary}")
    print(f"  Drafts/skills = {'✓ 找到' if drafts_ok else '— 未用到(团队 .claude/skills/ 优先)'}")
    print(bar)
    print(f"")
    print(f"   👉  在浏览器打开:  http://localhost:{PORT}/")
    print(f"")
    print(f"  (按 Ctrl-C 停)")
    print(bar)
    sys.stdout.flush()

    server = LoopbackOnlyServer(("127.0.0.1", PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
        server.server_close()


if __name__ == "__main__":
    main()
