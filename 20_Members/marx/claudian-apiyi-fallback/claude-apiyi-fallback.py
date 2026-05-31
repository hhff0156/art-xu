#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claudian -> apiyi 半自动兜底启动器  (v0.1, 实验性)

作为 Claudian 的 cliPath，夹在 Claudian 与真实 claude 之间。

设计原则：失败安全 + 订阅优先
  - 默认：纯订阅，os.execv 直接替换为真实 claude，零代理、零额外失败面。
  - 兜底窗口激活时：注入 apiyi 凭证后 os.execv（仍是纯透传）。
  - 任何决策逻辑抛异常 -> 一律退回订阅透传（绝不因脚本 bug 卡死 Claudian）。
  - 同一轮对话中途【不会】切换（SDK 持久 stream-json 双向流，中途换凭证会断协议）。
    只能"上一轮触顶 -> 下一轮起改用 apiyi"，滞后一轮。

两种触发"切到 apiyi"的方式：
  A. 手动一键(可靠)：   python3 此脚本 --fallback on [小时]   # 默认 5h
                        python3 此脚本 --fallback off          # 立刻切回订阅
                        python3 此脚本 --fallback status
  B. 自动侦测(实验，默认关)：在凭证文件里写 AUTO_DETECT=1 才启用。
     启动时扫最新 transcript 尾部，命中订阅触顶错误就 arm 兜底窗口。
     ⚠ 误报风险：见 README。未用真实触顶样本校准前，建议保持关闭、用 A。

凭证文件(你自己创建，在 vault 之外、不进 git)：
  ~/.claude/claudian-apiyi.env
    ANTHROPIC_BASE_URL=https://api.apiyi.com
    ANTHROPIC_AUTH_TOKEN=sk-你的apiyi密钥
    # 可选：AUTO_DETECT=1   # 启用实验性自动侦测
"""

import os
import sys
import glob
import json
import time
import re
from pathlib import Path

HOME = Path.home()
REAL_CLAUDE = os.environ.get("CLAUDIAN_REAL_CLAUDE") or str(HOME / ".local" / "bin" / "claude")
CREDS_FILE = Path(os.environ.get("CLAUDIAN_APIYI_ENV") or (HOME / ".claude" / "claudian-apiyi.env"))
MARKER = HOME / ".claude" / "claudian-apiyi.fallback.json"
LOG = HOME / ".claude" / "claudian-apiyi.log"

DEFAULT_WINDOW = 5 * 3600  # 订阅一般 ~5h 滚动窗口；解析不到精确 reset 时用它

# 仅匹配 Anthropic 订阅触顶的特定措辞，尽量避免误报（普通"rate limit"字样不算）
LIMIT_RE = re.compile(r"usage limit reached|claude usage limit", re.IGNORECASE)
TRANSCRIPT_FRESH_SECONDS = 600  # 只看 10 分钟内被改过的 transcript


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write("%d %s\n" % (int(time.time()), msg))
    except Exception:
        pass


def read_creds():
    creds = {}
    try:
        if CREDS_FILE.exists():
            for ln in CREDS_FILE.read_text(encoding="utf-8").splitlines():
                ln = ln.strip()
                if ln and not ln.startswith("#") and "=" in ln:
                    k, v = ln.split("=", 1)
                    creds[k.strip()] = v.strip()
    except Exception as e:
        log("read_creds error: %s" % e)
    return creds


def apiyi_env(creds):
    """只挑 ANTHROPIC_* 注入，其余(AUTO_DETECT 等)不进环境。"""
    return {k: v for k, v in creds.items() if k.startswith("ANTHROPIC_")}


def fallback_active():
    try:
        d = json.loads(MARKER.read_text(encoding="utf-8"))
        return time.time() < float(d.get("until", 0))
    except Exception:
        return False


def arm_fallback(seconds, reason="manual"):
    try:
        MARKER.parent.mkdir(parents=True, exist_ok=True)
        MARKER.write_text(json.dumps(
            {"until": time.time() + seconds, "armed_at": int(time.time()), "reason": reason}
        ), encoding="utf-8")
        log("fallback armed %ds (%s)" % (int(seconds), reason))
    except Exception as e:
        log("arm error: %s" % e)


def disarm_fallback():
    try:
        if MARKER.exists():
            MARKER.unlink()
        log("fallback disarmed")
    except Exception as e:
        log("disarm error: %s" % e)


def project_dir_for_cwd():
    # Claude Code 把 cwd 的路径分隔符换成 '-' 作为 project 目录名
    return HOME / ".claude" / "projects" / os.getcwd().replace(os.sep, "-")


def detect_recent_limit():
    """扫最新 transcript 尾部，找订阅触顶信号。返回 True/False。保守：只认特定措辞 + 仅看错误类记录。"""
    try:
        pd = project_dir_for_cwd()
        files = sorted(pd.glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
        if not files:
            return False
        newest = files[0]
        if time.time() - newest.stat().st_mtime > TRANSCRIPT_FRESH_SECONDS:
            return False
        tail = newest.read_text(encoding="utf-8", errors="ignore").splitlines()[-60:]
        for ln in tail:
            ln = ln.strip()
            if not ln:
                continue
            try:
                rec = json.loads(ln)
            except Exception:
                continue
            # 只在"非用户/助手正文"的记录里找，避免命中本对话里讨论"usage limit"的文本（误报源头）
            rtype = rec.get("type", "")
            if rtype in ("user", "assistant"):
                continue
            if rec.get("isApiError") or rec.get("is_error") or rtype in ("system", "result", "error"):
                if LIMIT_RE.search(json.dumps(rec, ensure_ascii=False)):
                    log("detect: limit signal in %s (type=%s)" % (newest.name, rtype))
                    return True
    except Exception as e:
        log("detect error: %s" % e)
    return False


def exec_real(extra_env=None):
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    os.execve(REAL_CLAUDE, [REAL_CLAUDE] + sys.argv[1:], env)


def handle_control():
    """python3 此脚本 --fallback on|off|status —— 仅人工调用，不经 Claudian。"""
    sub = sys.argv[2] if len(sys.argv) > 2 else "status"
    creds = read_creds()
    has_apiyi = bool(creds.get("ANTHROPIC_AUTH_TOKEN") or creds.get("ANTHROPIC_API_KEY"))
    if sub == "on":
        hours = float(sys.argv[3]) if len(sys.argv) > 3 else (DEFAULT_WINDOW / 3600)
        arm_fallback(hours * 3600, reason="manual")
        print("✅ 已切到 apiyi，%g 小时后自动回订阅。新开对话生效。" % hours)
    elif sub == "off":
        disarm_fallback()
        print("✅ 已切回订阅。新开对话生效。")
    else:  # status
        active = fallback_active()
        until = "-"
        try:
            until = time.strftime("%Y-%m-%d %H:%M", time.localtime(json.loads(MARKER.read_text())["until"]))
        except Exception:
            pass
        print("real claude : %s (%s)" % (REAL_CLAUDE, "存在" if Path(REAL_CLAUDE).exists() else "缺失!"))
        print("creds 文件  : %s (%s)" % (CREDS_FILE, "已配 apiyi" if has_apiyi else "未配/缺失"))
        print("AUTO_DETECT : %s" % ("on" if creds.get("AUTO_DETECT") == "1" else "off (默认)"))
        print("当前模式    : %s%s" % ("apiyi 兜底中" if active else "订阅",
                                       ("，至 " + until) if active else ""))


def main():
    # 人工控制子命令（Claudian 永远不会用 --fallback 调它）
    if len(sys.argv) > 1 and sys.argv[1] == "--fallback":
        handle_control()
        return

    try:
        creds = read_creds()
        has_apiyi = bool(creds.get("ANTHROPIC_AUTH_TOKEN") or creds.get("ANTHROPIC_API_KEY"))
        if not has_apiyi:
            exec_real()  # 没配 apiyi -> 纯订阅
            return
        if fallback_active():
            exec_real(apiyi_env(creds))  # 兜底窗口内 -> apiyi
            return
        if creds.get("AUTO_DETECT") == "1" and detect_recent_limit():
            arm_fallback(DEFAULT_WINDOW, reason="auto-detect")
            exec_real(apiyi_env(creds))  # 刚侦测到触顶 -> 这轮起 apiyi
            return
        exec_real()  # 订阅正常 -> 订阅
    except Exception as e:
        log("main fallthrough -> subscription: %s" % e)
        try:
            exec_real()  # 失败安全
        except Exception as e2:
            sys.stderr.write("claude-apiyi-fallback fatal: %s\n" % e2)
            sys.exit(127)


if __name__ == "__main__":
    main()
