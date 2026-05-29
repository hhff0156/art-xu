#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
verify-digest.py — Follow Builders 每日 digest 确定性自检闸门

目的:在无头 `claude -p` 生成 digest 之后、文件正式留在 vault 之前,
用"不靠 LLM、纯代码"的方式核对 digest 是否真实有效准确。
专治 2026-05-29 那次事故:agent 工具链被 thinking-block API 错误打断后,
退回训练记忆瞎编了 8 条假 URL 的英文 digest 并直接落库。

设计原则:
- 只读、零副作用(不动任何文件)。只打印报告 + 最后一行 VERDICT,并用退出码表态。
  退出码:0 = PASS;2 = FAIL(有硬伤);3 = 脚本自身出错(无法判定)。
  → 隔离/通知/写失败笔记这些"动作"交给 run-digest.sh 按退出码处理,
    这样本脚本可以随时安全地拿历史文件回归测试。
- 真相来源是 feed(prepare-digest.js 的 JSON 输出),不是模型的自述。

检查项(任一硬伤即 FAIL):
  1. 单一 frontmatter      —— 顶部只能有一个 `---...---`(防 double frontmatter)
  2. URL 溯源(核心)        —— digest 里每个外链都必须能在 feed 里找到;找不到=虚构
  3. 假 URL 指纹           —— status/19xxxxxxxxxxx、watch?v=xxx2026、example\d+ 等
  4. 语言合规             —— config.language=bilingual 必须中英都够量;zh 必须有中文
  5. 内容真实性边界        —— feed 为空却列了条目 = 虚构;feed 有料却一个真链接都没有 = 可疑

用法:
  python3 verify-digest.py --digest "<digest.md>" \
      [--feed "<feed-snapshot.json>"] [--config "<config.json>"] \
      [--skill-dir "<~/.claude/skills/follow-builders>"]
若不给 --feed,脚本会尝试 `node prepare-digest.js`(在 --skill-dir 下)现取一份。
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
DEFAULT_SKILL_DIR = HOME / ".claude" / "skills" / "follow-builders"
DEFAULT_CONFIG = HOME / ".follow-builders" / "config.json"

# 这些非 feed 来源的链接是 skill 自带 boilerplate,豁免溯源
URL_WHITELIST_SUBSTR = (
    "github.com/zarazhangrui/follow-builders",
)

URL_RE = re.compile(r"https?://[^\s)\]>\"'`，。、）】]+", re.IGNORECASE)
CJK_RE = re.compile(r"[一-鿿]")
LATIN_RE = re.compile(r"[A-Za-z]")

# 已知虚构指纹
FAKE_PATTERNS = [
    (re.compile(r"/status/19\d{11}\b"), "顺序假推文 ID(status/19000000xxxxx)"),
    (re.compile(r"/status/example\d*", re.I), "占位推文 ID(status/example)"),
    (re.compile(r"watch\?v=[A-Za-z]*20\d\d\b"), "拼造的 YouTube ID(watch?v=...2026)"),
    (re.compile(r"watch\?v=example\d*", re.I), "占位 YouTube ID(watch?v=example)"),
    (re.compile(r"/status/\d{1,6}\b"), "过短的假推文 ID"),
]


def norm_url(u: str) -> str:
    """规整化以做等值比较,避免好稿被误判:
    - 去尾部标点 / fragment / 末尾斜杠
    - scheme 统一 https(http/https 视为同一)
    - host 小写、去 www./m./mobile. 前缀、twitter.com 视同 x.com
    - path/query 保留大小写(youtube 的 ?v= 和推文 status id 大小写敏感)
    """
    u = u.strip().rstrip(".,;:!?)]}>\"'`")
    u = u.split("#", 1)[0]
    m = re.match(r"https?://([^/]+)(.*)$", u, re.I)
    if not m:
        return u.rstrip("/").lower()
    host = m.group(1).lower()
    rest = m.group(2).rstrip("/")
    for pre in ("www.", "m.", "mobile."):
        if host.startswith(pre):
            host = host[len(pre):]
            break
    if host == "twitter.com":
        host = "x.com"
    return "https://" + host + rest


def collect_feed_urls(obj, acc):
    """递归把 feed JSON 里所有像 URL 的字符串收进 acc(集合)。"""
    if isinstance(obj, dict):
        for v in obj.values():
            collect_feed_urls(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            collect_feed_urls(v, acc)
    elif isinstance(obj, str):
        for m in URL_RE.findall(obj):
            acc.add(norm_url(m))


def load_feed(feed_path, skill_dir):
    """优先读快照;没有则现跑 prepare-digest.js。返回 (feed_dict, source_desc)。"""
    if feed_path and Path(feed_path).is_file():
        txt = Path(feed_path).read_text(encoding="utf-8", errors="replace")
        return json.loads(txt), f"snapshot:{feed_path}"
    # fallback: 现取
    script = Path(skill_dir) / "scripts" / "prepare-digest.js"
    if not script.is_file():
        raise FileNotFoundError(f"找不到 feed 快照,也找不到 prepare-digest.js: {script}")
    res = subprocess.run(
        ["node", "prepare-digest.js"],
        cwd=str(Path(skill_dir) / "scripts"),
        capture_output=True, text=True, timeout=120,
    )
    if res.returncode != 0 or not res.stdout.strip():
        raise RuntimeError(f"prepare-digest.js 运行失败: {res.stderr[:300]}")
    return json.loads(res.stdout), "live:prepare-digest.js"


def split_frontmatter(text):
    """返回 (frontmatter_block_count, body)。body 是去掉首个 frontmatter 后的正文。"""
    lines = text.splitlines()
    # 统计"顶部连续的 frontmatter 块数":第一块从 line0 的 '---' 开始
    idx = 0
    blocks = 0
    n = len(lines)
    # 跳过开头空行
    while idx < n and lines[idx].strip() == "":
        idx += 1
    first_body_start = idx
    while idx < n and lines[idx].strip() == "---":
        # 找到一个块的开
        j = idx + 1
        while j < n and lines[j].strip() != "---":
            j += 1
        if j >= n:
            break  # 没有闭合,不算块
        blocks += 1
        idx = j + 1
        if blocks == 1:
            first_body_start = idx
        # 块之间允许空行
        while idx < n and lines[idx].strip() == "":
            idx += 1
    body = "\n".join(lines[first_body_start:]) if blocks >= 1 else text
    return blocks, body


def feed_item_count(feed):
    x = feed.get("x") or []
    builders_with_tweets = sum(1 for b in x if (b.get("tweets") or []))
    pods = len(feed.get("podcasts") or [])
    blogs = len(feed.get("blogs") or [])
    return builders_with_tweets + pods + blogs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--digest", required=True)
    ap.add_argument("--feed", default=None)
    ap.add_argument("--config", default=str(DEFAULT_CONFIG))
    ap.add_argument("--skill-dir", default=str(DEFAULT_SKILL_DIR))
    args = ap.parse_args()

    failures = []   # 硬伤
    warnings = []   # 提示(不致 FAIL)
    notes = []      # 通过性说明

    digest_path = Path(args.digest)
    if not digest_path.is_file():
        print(f"[verify] 致命:digest 文件不存在: {digest_path}")
        print("VERDICT: FAIL")
        return 2

    text = digest_path.read_text(encoding="utf-8", errors="replace")

    # ---- feed ----
    try:
        feed, feed_src = load_feed(args.feed, args.skill_dir)
    except Exception as e:
        print(f"[verify] 无法获得 feed 真相来源,跳过校验(按脚本错误处理): {e}")
        print("VERDICT: ERROR")
        return 3
    feed_urls = set()
    collect_feed_urls(feed, feed_urls)
    feed_total = feed_item_count(feed)
    notes.append(f"feed 来源={feed_src};feed 合法 URL {len(feed_urls)} 个;feed 条目上限={feed_total}")

    # ---- config ----
    language = "en"
    try:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8", errors="replace"))
        language = (cfg.get("language") or "en").lower()
    except Exception as e:
        warnings.append(f"读取 config 失败,language 默认 en: {e}")
    notes.append(f"config.language={language}")

    # ---- check 1: 单一 frontmatter ----
    fm_blocks, body = split_frontmatter(text)
    if fm_blocks > 1:
        failures.append(f"frontmatter 有 {fm_blocks} 段(应为 1)——正文里混进了多余的 YAML 头")
    else:
        notes.append("frontmatter 单段 ✓")

    # ---- check 2 + 3: URL 溯源 + 假指纹(在 body 上做) ----
    digest_urls_raw = URL_RE.findall(body)
    digest_urls = []
    for u in digest_urls_raw:
        nu = norm_url(u)
        if any(w in nu for w in URL_WHITELIST_SUBSTR):
            continue
        digest_urls.append((u, nu))

    # 假指纹
    fake_hits = []
    for raw, _ in digest_urls:
        for pat, desc in FAKE_PATTERNS:
            if pat.search(raw):
                fake_hits.append(f"{raw}  ←  {desc}")
                break
    if fake_hits:
        failures.append("命中已知虚构 URL 指纹:\n    - " + "\n    - ".join(fake_hits))

    # 溯源:每个 digest URL 必须能在 feed 里找到(等值或互为前缀,容忍 tracking 尾巴)
    orphan = []
    for raw, nu in digest_urls:
        ok = False
        for fu in feed_urls:
            if nu == fu or nu.startswith(fu) or fu.startswith(nu):
                ok = True
                break
        if not ok:
            orphan.append(raw)
    if orphan:
        uniq = []
        for u in orphan:
            if u not in uniq:
                uniq.append(u)
        failures.append(
            f"{len(uniq)} 个外链无法在 feed 中溯源(=虚构嫌疑):\n    - "
            + "\n    - ".join(uniq)
        )
    else:
        notes.append(f"URL 溯源 ✓(正文 {len(digest_urls)} 个外链全部命中 feed)")

    # ---- check 4: 语言合规 ----
    cjk = len(CJK_RE.findall(body))
    latin = len(LATIN_RE.findall(body))
    if language == "bilingual":
        if cjk < 50:
            failures.append(f"config 要求 bilingual,但中文字符仅 {cjk} 个(<50)——疑似只出了英文")
        elif latin < 50:
            failures.append(f"config 要求 bilingual,但英文字母仅 {latin} 个(<50)——疑似只出了中文")
        else:
            ratio = cjk / (cjk + latin) if (cjk + latin) else 0
            if not (0.10 <= ratio <= 0.90):
                failures.append(f"config 要求 bilingual,但中英比例失衡(中文占比 {ratio:.0%})")
            else:
                notes.append(f"双语 ✓(中文 {cjk} / 英文字母 {latin},中文占比 {ratio:.0%})")
    elif language in ("zh", "chinese", "中文"):
        if cjk < 50:
            failures.append(f"config 要求中文,但中文字符仅 {cjk} 个(<50)")
        else:
            notes.append(f"中文 ✓(中文字符 {cjk})")
    else:
        notes.append(f"语言=en,不强校验(中文 {cjk} / 英文字母 {latin})")

    # ---- check 5: 内容真实性边界 ----
    item_markers = len(re.findall(r"(?m)^\s*###\s+", body))
    bold_names = len(re.findall(r"(?m)^\s*\*\*[^*]+\*\*", body))
    listed = max(item_markers, bold_names)
    no_update_phrase = bool(re.search(r"no\s+new\s+update|没有.*更新|暂无.*更新", body, re.I))
    if feed_total == 0:
        if listed > 0 and not no_update_phrase:
            failures.append(f"feed 今日 0 条料,digest 却列了约 {listed} 个条目——无中生有")
        else:
            notes.append("feed 为空且 digest 未虚列条目 ✓")
    else:
        if len(digest_urls) == 0:
            failures.append(f"feed 有 {feed_total} 条料,digest 却一个真实外链都没有——可疑")
        if listed > feed_total + 1:  # +1 容忍分栏标题误算
            warnings.append(f"digest 条目数(~{listed})超过 feed 上限({feed_total}),请人工确认有没有灌水")

    # ---- 输出报告 ----
    print("=" * 60)
    print(f"[verify-digest] {digest_path.name}")
    print("=" * 60)
    print("· " + "\n· ".join(notes))
    if warnings:
        print("\n⚠️  提示:")
        print("  - " + "\n  - ".join(warnings))
    if failures:
        print("\n❌ 硬伤(导致 FAIL):")
        for i, f in enumerate(failures, 1):
            print(f"  {i}. {f}")
        print("\nVERDICT: FAIL")
        return 2
    print("\n✅ 全部检查通过。")
    print("VERDICT: PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"[verify] 脚本异常: {e}")
        print("VERDICT: ERROR")
        sys.exit(3)
