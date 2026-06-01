#!/usr/bin/env python3
"""
quota.py — 服务器权威：按 vmcp_ token 的「每日视频生成秒数」配额 + 熔断。

【为什么在服务器，而不是客户端】
客户端预算（video-studio 的 budget.ts）可被绕过、对不上账单：见
《火山引擎消费排查-2026-05》——本机记 $0.34，火山账单 ¥2,243，差 4 个数量级。
配额只有由 MCP 网关在「真正打火山方舟之前」强制，才有约束力。

【机制】预扣放行 + 失败回退（比 budget.ts 的“成功后记账”更稳，杜绝并发超扣）：
    ok = reserve(token, duration, resolution) 之前累计够 → 预扣并放行；不够 → 拒绝、不打火山
    火山调用失败 → refund(token, charged) 回退，避免误扣

【计量单位】视频 duration 秒数（请求入参、网关直接可见，无需估算成本）。
仅作用于 text_to_video / image_to_video；图片走 apiyi/GPT-image-2，不碰火山、不计。
可选分辨率加权（1080p×2 等），让“秒”贴近“成本”——账单显示 1080P 单价显著更高。

【跨平台】纯 Python 3.9+ 标准库；时区用固定 +08:00（北京时间无 DST），
不依赖 tzdata，Windows / mac / Linux 一致（符合 CLAUDE.md §5.x 跨平台基线）。

【env 配置】
    QUOTA_DB                配额库路径（默认 ./quota.db）
    PER_TOKEN_DAILY_SECONDS 单 token 每天视频秒数上限（默认 500）
    GLOBAL_DAILY_SECONDS    全团队每天总秒数兜底闸（默认 6000）
    QUOTA_RES_WEIGHTS       分辨率加权，默认 "1080p=2.0,720p=1.0,480p=0.6"

【接入】在 text_to_video / image_to_video 工具入口：
    from quota import QUOTA, token_from_authorization
    token = token_from_authorization(request.headers.get("Authorization"))
    r = QUOTA.reserve(token, duration, resolution)
    if not r.ok:
        return business_error(r.message)          # 不打火山，直接业务错误返回
    try:
        result = call_ark_seedance(...)           # 真正打火山方舟
    except Exception:
        QUOTA.refund(token, r.charged)            # 失败回退预扣
        raise

【自检】python quota.py --selftest    （确定性断言，全绿才算没回归）
【查量】python quota.py --status <token>
"""
from __future__ import annotations

import datetime
import hashlib
import logging
import os
import sqlite3
import sys
from dataclasses import dataclass
from pathlib import Path

LOG = logging.getLogger("vault_media.quota")

# 北京时间：固定 +08:00，无夏令时，不依赖 tzdata（跨平台）
CST = datetime.timezone(datetime.timedelta(hours=8), "CST")


def today_cst() -> str:
    """当天日期键（北京时间），对齐火山账单的“天”。"""
    return datetime.datetime.now(CST).strftime("%Y-%m-%d")


def mask(token: str) -> str:
    """日志脱敏：前 8 位 + 短哈希，绝不落完整 token。"""
    if not token:
        return "<none>"
    h = hashlib.sha256(token.encode()).hexdigest()[:8]
    return f"{token[:8]}…{h}"


def token_from_authorization(header_value: str | None) -> str | None:
    """从 'Bearer vmcp_xxx' / 'vmcp_xxx' 取出 token。"""
    if not header_value:
        return None
    parts = header_value.split()
    return parts[-1] if parts else None


def _parse_weights(spec: str | None) -> dict[str, float]:
    out: dict[str, float] = {}
    for part in (spec or "").split(","):
        part = part.strip()
        if not part:
            continue
        key, _, val = part.partition("=")
        try:
            out[key.strip().lower()] = float(val)
        except ValueError:
            LOG.warning("quota: 忽略非法权重片段 %r", part)
    return out


@dataclass
class Reservation:
    ok: bool          # 是否放行
    charged: float    # 实际预扣的（加权后）秒数；被拒时为 0
    used_after: float # 该 token 当天累计秒数（放行后值；被拒时为当前已用）
    message: str      # ok 或 拒绝原因


class Quota:
    def __init__(
        self,
        db_path: str | None = None,
        per_token: float | None = None,
        global_cap: float | None = None,
        weights: dict[str, float] | None = None,
    ) -> None:
        self.db_path = str(db_path or os.getenv("QUOTA_DB", "quota.db"))
        self.per_token = float(
            per_token if per_token is not None else os.getenv("PER_TOKEN_DAILY_SECONDS", "500")
        )
        self.global_cap = float(
            global_cap if global_cap is not None else os.getenv("GLOBAL_DAILY_SECONDS", "6000")
        )
        self.weights = (
            weights
            if weights is not None
            else _parse_weights(os.getenv("QUOTA_RES_WEIGHTS", "1080p=2.0,720p=1.0,480p=0.6"))
        )
        self._init_db()

    # ---- 内部 ----
    def _connect(self) -> sqlite3.Connection:
        p = Path(self.db_path)
        if p.parent and str(p.parent) not in ("", ".") and not p.parent.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path, timeout=10, isolation_level=None)  # 手动事务
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA busy_timeout=10000")
        return conn

    def _init_db(self) -> None:
        conn = self._connect()
        try:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS usage("
                "  day TEXT NOT NULL,"
                "  token_hash TEXT NOT NULL,"
                "  seconds REAL NOT NULL DEFAULT 0,"
                "  PRIMARY KEY(day, token_hash))"
            )
        finally:
            conn.close()

    def _hash(self, token: str) -> str:
        return hashlib.sha256((token or "").encode()).hexdigest()

    def _weigh(self, duration: float, resolution: str | None) -> float:
        w = self.weights.get((resolution or "").lower(), 1.0)
        return round(float(duration) * w, 3)

    # ---- 对外 API ----
    def reserve(self, token: str, duration: float, resolution: str | None = None) -> Reservation:
        """调用前预扣。够→记账并放行(ok=True)；不够→不记账、不放行(ok=False)。"""
        if not token:
            return Reservation(False, 0.0, 0.0, "缺少 token：拒绝")
        if duration is None or float(duration) <= 0:
            return Reservation(False, 0.0, 0.0, f"非法 duration={duration!r}：拒绝")

        charged = self._weigh(duration, resolution)
        token_hash = self._hash(token)
        day = today_cst()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE")  # 串行化并发写，杜绝 SELECT→UPSERT 竞态
            row = conn.execute(
                "SELECT seconds FROM usage WHERE day=? AND token_hash=?", (day, token_hash)
            ).fetchone()
            used = float(row[0]) if row else 0.0
            glob = float(
                conn.execute("SELECT COALESCE(SUM(seconds),0) FROM usage WHERE day=?", (day,)).fetchone()[0]
            )

            if used + charged > self.per_token:
                conn.execute("ROLLBACK")
                extra = f"（×权重→{charged:.0f}s）" if abs(charged - float(duration)) > 1e-9 else ""
                msg = (
                    f"配额熔断：今日已用 {used:.0f}s / 上限 {self.per_token:.0f}s，"
                    f"本次 {float(duration):.0f}s{extra} → 超额"
                )
                LOG.warning("quota_block token=%s %s", mask(token), msg)
                return Reservation(False, 0.0, used, msg)

            if glob + charged > self.global_cap:
                conn.execute("ROLLBACK")
                msg = f"全局熔断：全团队今日 {glob:.0f}s / 总上限 {self.global_cap:.0f}s → 超额"
                LOG.warning("quota_block_global token=%s %s", mask(token), msg)
                return Reservation(False, 0.0, used, msg)

            conn.execute(
                "INSERT INTO usage(day, token_hash, seconds) VALUES(?,?,?) "
                "ON CONFLICT(day, token_hash) DO UPDATE SET seconds = seconds + excluded.seconds",
                (day, token_hash, charged),
            )
            conn.execute("COMMIT")
            LOG.info("quota_reserve token=%s charged=%.1f used_after=%.1f", mask(token), charged, used + charged)
            return Reservation(True, charged, used + charged, "ok")
        except Exception:
            try:
                conn.execute("ROLLBACK")
            except Exception:
                pass
            raise
        finally:
            conn.close()

    def refund(self, token: str, charged: float) -> None:
        """火山调用失败 → 回退预扣，避免误伤配额。charged 传 reserve 返回的 r.charged。"""
        if not token or charged <= 0:
            return
        token_hash = self._hash(token)
        day = today_cst()
        conn = self._connect()
        try:
            conn.execute(
                "UPDATE usage SET seconds = MAX(0, seconds - ?) WHERE day=? AND token_hash=?",
                (charged, day, token_hash),
            )
        finally:
            conn.close()
        LOG.info("quota_refund token=%s charged=%.1f", mask(token), charged)

    def usage(self, token: str, day: str | None = None) -> float:
        """查某 token 当天已用秒数。"""
        token_hash = self._hash(token)
        day = day or today_cst()
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT seconds FROM usage WHERE day=? AND token_hash=?", (day, token_hash)
            ).fetchone()
            return float(row[0]) if row else 0.0
        finally:
            conn.close()

    def global_usage(self, day: str | None = None) -> float:
        """查全团队当天已用秒数。"""
        day = day or today_cst()
        conn = self._connect()
        try:
            return float(
                conn.execute("SELECT COALESCE(SUM(seconds),0) FROM usage WHERE day=?", (day,)).fetchone()[0]
            )
        finally:
            conn.close()


# 默认单例：业务侧直接 `from quota import QUOTA`
QUOTA = Quota()


# ----------------------------- 自检 / CLI -----------------------------
def _selftest() -> int:
    import tempfile

    tmp = tempfile.mkdtemp()
    db = os.path.join(tmp, "q.db")
    weights = {"1080p": 2.0, "720p": 1.0, "480p": 0.6}

    q = Quota(db_path=db, per_token=500, global_cap=6000, weights=weights)
    A = "vmcp_alice_aaaaaaaa"

    # 1) 正常预扣
    r = q.reserve(A, 100, "720p")
    assert r.ok and r.charged == 100 and r.used_after == 100, r

    # 2) 累计
    r = q.reserve(A, 300, "720p")
    assert r.ok and r.used_after == 400, r

    # 3) 触顶熔断：400+200=600 > 500 → 拒绝，且不记账（仍 400）
    r = q.reserve(A, 200, "720p")
    assert (not r.ok) and r.charged == 0 and r.used_after == 400, r
    assert q.usage(A) == 400, q.usage(A)

    # 4) 失败回退：先预扣 50 → 450，再 refund → 回到 400
    r = q.reserve(A, 50, "720p")
    assert r.ok and r.used_after == 450, r
    q.refund(A, r.charged)
    assert q.usage(A) == 400, q.usage(A)

    # 5) 分辨率加权：1080p×2 → 100s 实扣 200s；400+200=600>500 → 该用户被熔断
    r = q.reserve(A, 100, "1080p")
    assert (not r.ok), ("1080p 应因加权触顶被拒", r)

    # 6) 新 token 不受 A 的用量影响；1080p 100s 实扣 200s 放行
    B = "vmcp_bob_bbbbbbbb"
    r = q.reserve(B, 100, "1080p")
    assert r.ok and r.charged == 200 and r.used_after == 200, r

    # 7) 缺 token / 非法 duration → 拒绝
    assert not q.reserve("", 100, "720p").ok
    assert not q.reserve(A, 0, "720p").ok
    assert not q.reserve(A, -5, "720p").ok

    # 8) 全局兜底闸：per_token 很大、global 很小 → 第二人被全局熔断
    db2 = os.path.join(tmp, "q2.db")
    qg = Quota(db_path=db2, per_token=100000, global_cap=300, weights=weights)
    assert qg.reserve("vmcp_c", 200, "720p").ok
    rg = qg.reserve("vmcp_d", 200, "720p")
    assert (not rg.ok) and "全局" in rg.message, rg

    # 9) 日期键格式
    assert len(today_cst()) == 10 and today_cst()[4] == "-", today_cst()

    print("✅ quota selftest 全绿（9 组断言）")
    return 0


def _main(argv: list[str]) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    if "--selftest" in argv:
        return _selftest()
    if "--status" in argv:
        i = argv.index("--status")
        token = argv[i + 1] if i + 1 < len(argv) else ""
        if not token:
            print("用法：python quota.py --status <token>", file=sys.stderr)
            return 2
        print(f"token={mask(token)} 今日已用 {QUOTA.usage(token):.0f}s / 上限 {QUOTA.per_token:.0f}s")
        print(f"全团队今日 {QUOTA.global_usage():.0f}s / 总上限 {QUOTA.global_cap:.0f}s")
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv[1:]))
