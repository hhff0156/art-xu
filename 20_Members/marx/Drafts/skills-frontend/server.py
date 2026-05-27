#!/usr/bin/env python3
"""
IP 创作操作台 · 本机 PoC 后端(Python 3 标准库,0 依赖)
==========================================================

启动:
  cd <vault 根目录>
  python 20_Members/marx/Drafts/skills-frontend/server.py
  → 浏览器打开 http://localhost:8731

提供的 endpoint:
  GET  /                       → serve index.html
  GET  /api/ips                → 列出 IP
  GET  /api/stories?ip=IDB     → 列出该 IP 下的故事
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
import re
import subprocess
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# ============================================================
# 配置
# ============================================================
PORT = 8731
VAULT_ROOT = Path.cwd()
HTML_FILE = Path(__file__).parent / "index.html"
DRAFTS_SKILLS = VAULT_ROOT / "20_Members" / "marx" / "Drafts" / "skills"

# 两个 IP 的目录映射
IP_DIRS = {
    "IDB": {
        "canon": VAULT_ROOT / "2-领域 Areas" / "IDB-IP" / "canon",
        "method_bank": VAULT_ROOT / "2-领域 Areas" / "IDB-IP" / "方法论银行",
        "projects": VAULT_ROOT / "1-项目 Projects" / "IDB",
    },
    "Mnemosyne": {
        "super_canon": VAULT_ROOT / "2-领域 Areas" / "Mnemosyne银河遗纪-IP" / "超canon",
        "method_bank": VAULT_ROOT / "2-领域 Areas" / "Mnemosyne银河遗纪-IP" / "方法论银行",
        "projects": VAULT_ROOT / "1-项目 Projects" / "Mnemosyne-银河遗纪",
    },
}

PLATFORM_TALENT = VAULT_ROOT / "3-资源 Resources" / "平台层-人才库"
PLATFORM_METHOD = VAULT_ROOT / "3-资源 Resources" / "平台层-方法论银行"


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
    """读 skill 草稿(优先 Drafts/skills/,fallback .claude/skills/)"""
    candidates = [
        DRAFTS_SKILLS / name / "SKILL.md",
        VAULT_ROOT / ".claude" / "skills" / name / "SKILL.md",
    ]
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
    lint_py = DRAFTS_SKILLS / "ip-canon-lint" / "lint.py"
    if not lint_py.exists():
        lint_py = VAULT_ROOT / ".claude" / "skills" / "ip-canon-lint" / "lint.py"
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
        "novel_idb": [
            "2-领域 Areas/IDB-IP/canon/IDB世界观-主-v2.1.md",
            "2-领域 Areas/IDB-IP/canon/lessons-IDB特定.md",
            "2-领域 Areas/IDB-IP/canon/永久不解释清单-IDB-v1.1.md",
            "2-领域 Areas/IDB-IP/canon/名词索引-IDB-v1.1.md",
        ],
        "novel_mnm": [
            "2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/README.md",
            "2-领域 Areas/Mnemosyne银河遗纪-IP/方法论银行/Mnemosyne-方法论银行-MOC.md",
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
        "novel_idb": [
            "2-领域 Areas/IDB-IP/canon/IDB世界观-主-v2.1.md",
            "2-领域 Areas/创作管线方法论/作者品味-跨IP.md",
        ],
        "novel_mnm": [
            "2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/README.md",
            "2-领域 Areas/创作管线方法论/作者品味-跨IP.md",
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
        "novel_idb": [
            "2-领域 Areas/IDB-IP/canon/IDB世界观-主-v2.1.md",
            "2-领域 Areas/创作管线方法论/作者品味-跨IP.md",
        ],
        "novel_mnm": [
            "2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/README.md",
        ],
        "manuscript_required": ["{story}小说.md"],
        "write_target": "1-项目 Projects/{ip_dir}/{story}/.work/{story}小说责编-v{N}.md",
    },
}

IP_DIR_NAME = {"IDB": "IDB", "Mnemosyne": "Mnemosyne-银河遗纪"}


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
    novel = plan["novel_idb"] if ip == "IDB" else plan["novel_mnm"]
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
        elif path == "/api/ips":
            self._send_json({"ips": list(IP_DIRS.keys())})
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
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write(f"[server] {fmt % args}\n")


# ============================================================
# 入口
# ============================================================
def main():
    print(f"VAULT_ROOT = {VAULT_ROOT}")
    print(f"DRAFTS_SKILLS = {DRAFTS_SKILLS} {'(exists)' if DRAFTS_SKILLS.exists() else '(MISSING)'}")
    print(f"Listening on http://localhost:{PORT}")
    print(f"Open in browser: http://localhost:{PORT}/")
    print()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
        server.server_close()


if __name__ == "__main__":
    main()
