#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""诗文图创作 · 文字合成器
把精确文字(竖排题画诗 / 横排字幕)合成到底图上。中文 100% 准、零乱码、零重画漂移。
跨平台:Python 3 + Pillow;字体在 mac/Windows/Linux 字体目录搜索 + 毛笔字按需下载(urllib)。

用法:
    python compose_text_image.py --config cfg.json
    python compose_text_image.py --config cfg.json --out out.png   # 覆盖输出路径

cfg.json 字段见 references/layout-conventions.md。
"""
import argparse
import json
import os
import platform
import sys
import urllib.request
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    sys.exit("需要 Pillow:  pip install Pillow")

CACHE = Path.home() / ".cache" / "shiwentu-fonts"

# 毛笔字体(Google Fonts, OFL 免费):关键词 -> (文件名, 下载 URL)
OFL = {
    "mashanzheng": ("MaShanZheng-Regular.ttf",
                    "https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf"),
    "zhimangxing": ("ZhiMangXing-Regular.ttf",
                    "https://raw.githubusercontent.com/google/fonts/main/ofl/zhimangxing/ZhiMangXing-Regular.ttf"),
}

# 关键词 -> 系统字体候选文件名(覆盖 mac/Windows/Linux 常见 CJK 字体)
SYS_HINTS = {
    "mashanzheng": ["MaShanZheng-Regular.ttf"],
    "zhimangxing": ["ZhiMangXing-Regular.ttf"],
    "songti": ["Songti.ttc", "STSong.ttf", "SimSun.ttf", "simsun.ttc",
               "NotoSerifCJKsc-Regular.otf", "NotoSerifCJK-Regular.ttc", "NotoSerifSC-Regular.otf"],
    "kaiti":  ["Kaiti.ttc", "STKaiti.ttf", "Kaiti.ttf", "simkai.ttf"],
    "heiti":  ["STHeiti Medium.ttc", "PingFang.ttc", "msyh.ttc", "msyh.ttf",
               "NotoSansCJKsc-Regular.otf", "NotoSansSC-Regular.otf", "Hiragino Sans GB.ttc"],
}


def font_dirs():
    s = platform.system()
    home = Path.home()
    if s == "Darwin":
        return [Path("/System/Library/Fonts"), Path("/System/Library/Fonts/Supplemental"),
                Path("/Library/Fonts"), home / "Library" / "Fonts"]
    if s == "Windows":
        win = Path(os.environ.get("WINDIR", "C:/Windows"))
        return [win / "Fonts", home / "AppData" / "Local" / "Microsoft" / "Windows" / "Fonts"]
    return [Path("/usr/share/fonts"), Path("/usr/local/share/fonts"),
            home / ".fonts", home / ".local" / "share" / "fonts"]


def find_in_dirs(filenames):
    for d in font_dirs():
        if not d.exists():
            continue
        for fn in filenames:
            p = d / fn
            if p.exists():
                return p
        for fn in filenames:           # 递归(Linux 字体常分子目录)
            hits = list(d.rglob(fn))
            if hits:
                return hits[0]
    return None


def download_ofl(key):
    fn, url = OFL[key]
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / fn
    if dest.exists() and dest.stat().st_size > 10000:
        return dest
    try:
        print(f"  下载毛笔字体 {fn} …", file=sys.stderr)
        urllib.request.urlretrieve(url, dest)
        return dest if dest.exists() and dest.stat().st_size > 10000 else None
    except Exception as e:
        print(f"  字体下载失败({key}): {e}", file=sys.stderr)
        return None


def resolve_font(spec):
    """spec = 绝对路径 或 family 关键词。返回字体文件 Path。"""
    p = Path(str(spec)).expanduser()
    if p.is_file():
        return p
    key = str(spec).lower().replace(" ", "").replace("-", "")
    if key in OFL:                                   # 缓存命中
        cached = CACHE / OFL[key][0]
        if cached.exists():
            return cached
    if key in SYS_HINTS:                             # 系统字体
        found = find_in_dirs(SYS_HINTS[key])
        if found:
            return found
    if key in OFL:                                   # 在线下载毛笔字
        d = download_ofl(key)
        if d:
            return d
    for k in ("songti", "kaiti", "heiti"):           # 兜底:任意 CJK
        found = find_in_dirs(SYS_HINTS[k])
        if found:
            print(f"  ⚠️ 未找到 '{spec}',兜底用 {found.name}", file=sys.stderr)
            return found
    sys.exit(f"找不到可用中文字体('{spec}'),请用 font 字段指定 .ttf/.ttc/.otf 绝对路径")


def font_at(path, size):
    try:
        return ImageFont.truetype(str(path), size)
    except Exception:                                # .ttc 多字面时退到 index 0
        return ImageFont.truetype(str(path), size, index=0)


def draw_col(d, text, x, y0, step, font, fill):
    """竖排:逐字往下画,每字以中心点定位。"""
    for i, ch in enumerate(text):
        d.text((x, y0 + i * step), ch, font=font, fill=fill, anchor="mm")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()

    cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))
    src = Path(cfg["src"]).expanduser()
    out = Path(a.out or cfg["out"]).expanduser()

    base = Image.open(src).convert("RGBA")
    W, H = base.size

    ink = tuple(cfg.get("ink", [38, 34, 30]) + [255])
    seal_color = tuple(cfg.get("seal_color", [170, 54, 44]) + [255])
    fpath = resolve_font(cfg.get("font", "mashanzheng"))

    b = cfg.get("block", {})
    title_size = b.get("title_size", 48)
    body_size = b.get("body_size", 42)
    sig_size = b.get("sig_size", 24)
    col_gap = b.get("col_gap", 58)
    char_step = b.get("char_step", 44)

    f_title = font_at(fpath, title_size)
    f_body = font_at(fpath, body_size)
    f_sig = font_at(fpath, sig_size)
    f_seal = font_at(fpath, int(title_size * 0.66))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    if cfg.get("orientation", "vertical") == "vertical":
        x = b.get("right_x", int(W * 0.85))
        y = b.get("top_y", int(H * 0.10))
        if cfg.get("title"):
            draw_col(d, cfg["title"], x, y, int(char_step * title_size / body_size), f_title, ink)
            x -= col_gap
        for line in cfg.get("lines", []):
            draw_col(d, line, x, y, char_step, f_body, ink)
            x -= col_gap
        if cfg.get("signature"):
            sy0 = y + int(char_step * 0.7)
            sig_step = int(sig_size * 1.15)
            draw_col(d, cfg["signature"], x, sy0, sig_step, f_sig, ink)
            if cfg.get("seal"):
                ss = int(title_size * 0.95)
                cy = sy0 + len(cfg["signature"]) * sig_step + ss
                d.rounded_rectangle([x - ss // 2, cy - ss // 2, x + ss // 2, cy + ss // 2],
                                    radius=max(4, ss // 8), outline=seal_color, width=3)
                d.text((x, cy), cfg["seal"][0], font=f_seal, fill=seal_color, anchor="mm")
    else:  # horizontal
        x = b.get("left_x", int(W * 0.08))
        y = b.get("top_y", int(H * 0.08))
        line_step = b.get("line_step", int(body_size * 1.5))
        if cfg.get("title"):
            d.text((x, y), cfg["title"], font=f_title, fill=ink)
            y += int(title_size * 1.4)
        for line in cfg.get("lines", []):
            d.text((x, y), line, font=f_body, fill=ink)
            y += line_step
        if cfg.get("signature"):
            d.text((x, y + 10), cfg["signature"], font=f_sig, fill=ink)

    if cfg.get("ink_bleed", True):
        bleed = layer.filter(ImageFilter.GaussianBlur(cfg.get("bleed_radius", 1.6)))
        al = bleed.split()[3].point(lambda v: int(v * cfg.get("bleed_alpha", 0.45)))
        bleed.putalpha(al)
        base = Image.alpha_composite(base, bleed)

    out_img = Image.alpha_composite(base, layer).convert("RGB")
    out.parent.mkdir(parents=True, exist_ok=True)
    out_img.save(out)
    print(f"OK saved: {out}  ({out_img.size[0]}x{out_img.size[1]})  font={fpath.name}")


if __name__ == "__main__":
    main()
