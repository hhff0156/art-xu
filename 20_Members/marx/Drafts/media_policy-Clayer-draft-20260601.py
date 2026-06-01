#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
media_policy.py — vault-media 高成本接口策略网关（C 层 · 草稿 2026-06-01）

来源：apiyi/火山/视频盗刷风险 battle（Claude×Codex 收敛）的 R5 落地产物之一。
定位：这是**服务端**强制策略，与 nginx 鉴权(B 层)、score-mcp 进程内背压(P0.5)互补。
放在 CVM vault-media 网关同目录，网关在每个媒体工具 handler 里：
    norm, est, rid = media_policy.check_and_account(token, member, tool, args, scopes, ip, ua)
    # ...用 norm（归一化后的参数）调上游...
    media_policy.reconcile(token, tool, est, actual=真实成本或None, status=..., duration_ms=..., request_id=rid, member=member)

纯标准库（sqlite3/hashlib/json/time/datetime/threading），跨平台，chmod 600 同 .env。

⚠️ 落地前提（battle 未决的 2 条决定性事实）：
  F1 线上 vault-media 网关源码可达 → 才能把下面两个 hook 接进真 handler；拿不到只能 nginx 停整个 /mcp。
  F4 vmcp_ 一人一把 + 带 scope → `scopes` 入参才有意义；当前若全员共享，先去服务器端拆成一人一把。
其余占位需校准：
  - COST 费率是占位，用火山方舟/apiyi 价目表校准（incident doc 实测 1080P 单价≈默认分辨率的 ~2.5x）。
  - scopes 来源 = token 注册表（建议 nginx 注入 X-Vmcp-Scopes，或网关读本地 token→scopes.json）。
"""
import os
import json
import time
import sqlite3
import hashlib
import datetime
import threading
import logging

log = logging.getLogger("media-policy")

DB = os.environ.get("MEDIA_POLICY_DB", "/var/lib/vault-media/policy.sqlite")
AUDIT = os.environ.get("MEDIA_AUDIT_LOG", "/var/log/vault-media/audit.jsonl")
_lock = threading.Lock()  # 同进程线程间；跨进程一致性靠下面的 BEGIN IMMEDIATE 事务

# ── 预算（¥/天），env 可调；per-token 先于 global（Codex R2）──
PER_TOKEN_VIDEO_DAILY  = float(os.environ.get("BUDGET_PER_TOKEN_VIDEO_CNY",  "50"))   # marx 拍板#4 推荐
PER_MEMBER_VIDEO_DAILY = float(os.environ.get("BUDGET_PER_MEMBER_VIDEO_CNY", "80"))
GLOBAL_VIDEO_DAILY     = float(os.environ.get("BUDGET_GLOBAL_VIDEO_CNY",     "800"))  # 仅灾难阀
MAX_PENDING_PER_TOKEN  = int(os.environ.get("MAX_PENDING_PER_TOKEN", "2"))

# ── 成本模型（¥/次，占位，待校准）──
COST_IMAGE_BASE = 0.30
SIZE_MULT = {"1024x1024": 1.0, "1536x1024": 1.5, "2048x2048": 2.0, "3840x2160": 4.0}
VIDEO_PER_SEC = {"720p": 1.2, "1080p": 3.0, "480p": 0.8}

VIDEO_TOOLS = {"text_to_video", "image_to_video"}
IMAGE_TOOLS = {"generate_image", "edit_image"}
KNOWN_TOOLS = VIDEO_TOOLS | IMAGE_TOOLS


class Denied(Exception):
    """策略拒绝。code 为稳定机器码（TOKEN_BUDGET / NO_VIDEO_SCOPE / …），便于客户端判别 + 审计。"""
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code = code


def _today():
    return datetime.date.today().isoformat()   # 服务器本地日；跨日自动滚动


def _tid(token):
    return hashlib.sha256((token or "").encode()).hexdigest()[:16]   # token 绝不明文落库/落日志


def _hash12(s):
    return hashlib.sha256((s or "").encode()).hexdigest()[:12] if s else ""


def _connect():
    c = sqlite3.connect(DB, timeout=10)
    c.execute("CREATE TABLE IF NOT EXISTS spend(day TEXT, scope TEXT, key TEXT, cny REAL, "
              "PRIMARY KEY(day, scope, key))")
    c.execute("CREATE TABLE IF NOT EXISTS pending(token TEXT PRIMARY KEY, n INTEGER)")
    return c


def normalize(tool, args, scopes):
    """强制覆盖参数（不是“校验后相信客户端”）。未知工具/参数→拒。返回 (归一化args, 估算¥)。"""
    if tool not in KNOWN_TOOLS:
        raise Denied("UNKNOWN_TOOL", f"未知工具 {tool}（防别名绕过）")
    a = dict(args or {})
    if tool in VIDEO_TOOLS:
        high = "video:generate:high" in scopes
        if not high and "video:generate:low" not in scopes:
            raise Denied("NO_VIDEO_SCOPE", "无视频权限（默认不发 video scope）")
        dur = int(a.get("duration", 5) or 5)
        if not high:
            a["resolution"] = "720p"            # 强制
            a["duration"] = min(dur, 5)         # 强制
        else:
            if a.get("resolution") not in ("480p", "720p", "1080p"):
                a["resolution"] = "720p"
            a["duration"] = min(dur, 15)
            if a["resolution"] == "1080p" and not a.get("_approved"):
                raise Denied("NEEDS_APPROVAL", "1080p 需审批票据（high scope 亦不自动放行）")
        est = VIDEO_PER_SEC.get(a["resolution"], 1.2) * float(a["duration"])
    else:
        if "image:generate" not in scopes:
            raise Denied("NO_IMAGE_SCOPE", "无生图权限")
        size = a.get("size", "1024x1024")
        if size not in SIZE_MULT:
            a["size"] = "1024x1024"             # 未知尺寸→强制最小
            size = "1024x1024"
        est = COST_IMAGE_BASE * SIZE_MULT[size]
    return a, round(est, 4)


def _spent(c, scope, key):
    r = c.execute("SELECT cny FROM spend WHERE day=? AND scope=? AND key=?",
                  (_today(), scope, key)).fetchone()
    return r[0] if r else 0.0


def check_and_account(token, member, tool, args, scopes, ip="", ua="", request_id=""):
    """调上游前调用：scope→归一化→预算(per-token先于global)→并发占坑。
    通过返回 (norm_args, est_cny, request_id)；否则 raise Denied（网关映射成 JSON-RPC error，非 200）。"""
    rid = request_id or f"req_{int(time.monotonic_ns())}"
    if member in (None, "", "?"):
        member = "member_unknown"
        log.warning("member_unknown rid=%s（X-Vmcp-Member 缺失→nginx注入/读取失效，需告警）", rid)

    norm, est = normalize(tool, args, scopes)   # 非视频也要 scope 检查；抛 Denied 即拒

    if tool in VIDEO_TOOLS:
        tid = _tid(token)
        with _lock:
            c = _connect()
            try:
                c.isolation_level = None
                c.execute("BEGIN IMMEDIATE")     # 跨进程原子：check-then-deduct 不被并发 worker 超卖
                if _spent(c, "token", tid) + est > PER_TOKEN_VIDEO_DAILY:
                    raise Denied("TOKEN_BUDGET", f"per-token 日预算 ¥{PER_TOKEN_VIDEO_DAILY} 已满")
                if _spent(c, "member", member) + est > PER_MEMBER_VIDEO_DAILY:
                    raise Denied("MEMBER_BUDGET", f"per-member 日预算 ¥{PER_MEMBER_VIDEO_DAILY} 已满")
                if _spent(c, "global", "video") + est > GLOBAL_VIDEO_DAILY:
                    raise Denied("GLOBAL_BREAKER", "全局视频日熔断（灾难阀）；score/生图不受影响")
                p = c.execute("SELECT n FROM pending WHERE token=?", (tid,)).fetchone()
                if (p[0] if p else 0) >= MAX_PENDING_PER_TOKEN:
                    raise Denied("TOO_MANY_PENDING", f"未完成视频任务超 {MAX_PENDING_PER_TOKEN}")
                for sc, key in (("token", tid), ("member", member), ("global", "video")):
                    c.execute("INSERT INTO spend(day,scope,key,cny) VALUES(?,?,?,?) "
                              "ON CONFLICT(day,scope,key) DO UPDATE SET cny=cny+?",
                              (_today(), sc, key, est, est))
                c.execute("INSERT INTO pending(token,n) VALUES(?,1) "
                          "ON CONFLICT(token) DO UPDATE SET n=n+1", (tid,))
                c.execute("COMMIT")
            except Denied:
                c.execute("ROLLBACK")
                _audit(rid, member, tool, norm, est, "denied", ip, ua, token)
                raise
            finally:
                c.close()

    _audit(rid, member, tool, norm, est, "admitted", ip, ua, token)
    return norm, est, rid


def reconcile(token, tool, est, actual=None, status="ok", error_code="",
              duration_ms=0, request_id="", member=""):
    """上游返回后调用：释放并发占坑；若拿到真实成本则用真实值修正预扣差额。"""
    if tool in VIDEO_TOOLS:
        tid = _tid(token)
        with _lock:
            c = _connect()
            try:
                c.isolation_level = None
                c.execute("BEGIN IMMEDIATE")
                c.execute("UPDATE pending SET n=MAX(0,n-1) WHERE token=?", (tid,))
                if actual is not None and abs(actual - est) > 1e-6:
                    d = actual - est
                    for sc, key in (("token", tid), ("member", member or "member_unknown"),
                                    ("global", "video")):
                        c.execute("UPDATE spend SET cny=cny+? WHERE day=? AND scope=? AND key=?",
                                  (d, _today(), sc, key))
                c.execute("COMMIT")
            finally:
                c.close()
    _audit(request_id, member, tool, {}, actual if actual is not None else est,
           status, "", "", token, error_code, duration_ms)


def _audit(rid, member, tool, params, cny, status, ip, ua, token, error_code="", duration_ms=0):
    rec = {"ts": time.time(), "request_id": rid, "token_id_hash": _tid(token) if token else "",
           "member": member, "tool": tool, "normalized_params": params,
           "estimated_cost_cny": cny, "status": status, "error_code": error_code,
           "duration_ms": duration_ms, "ip_hash": _hash12(ip), "ua_hash": _hash12(ua)}
    try:
        with open(AUDIT, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as e:
        log.warning("audit write fail: %s", e)


# ── 网关接入示意（伪代码，待 F1 拿到真 handler 后照此包裹）──
# @mcp.tool()
# def image_to_video(image_path, prompt="", duration=5, resolution="720p", ratio="16:9", ...):
#     token, member, scopes, ip, ua = _ctx()      # 来自 nginx 注入头 / 网关上下文
#     try:
#         norm, est, rid = check_and_account(token, member, "image_to_video",
#             {"duration": duration, "resolution": resolution, "ratio": ratio}, scopes, ip, ua)
#     except Denied as d:
#         return {"error": f"{d.code}: {d}"}        # 或映射 JSON-RPC error（推荐，避免自动化误判 200）
#     t0 = time.monotonic()
#     try:
#         result = _run_video(... 用 norm["resolution"]/norm["duration"] ...)
#         reconcile(token, "image_to_video", est, actual=None, status="ok",
#                   duration_ms=int((time.monotonic()-t0)*1000), request_id=rid, member=member)
#         return result
#     except Exception as ex:
#         reconcile(token, "image_to_video", est, actual=0.0, status="error",
#                   error_code=type(ex).__name__, duration_ms=int((time.monotonic()-t0)*1000),
#                   request_id=rid, member=member)
#         raise
