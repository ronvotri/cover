#!/usr/bin/env python3
"""Render a 1280x720 Votri Valley Discord thumbnail from an existing game cover.

Only the decorative frame, badge and exact Unicode text are generated; the
supplied cover itself is kept intact. Requires Pillow.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H = 1280, 720
PALETTE = {
    "red": "#FF5858", "pink": "#F29ECF", "gold": "#E9C34D",
    "blue": "#62ACF2", "green": "#9CD06D", "orange": "#F5A44B",
}


def rgba(color: str) -> tuple[int, int, int, int]:
    s = color.lstrip("#")
    if len(s) != 6 or any(ch not in "0123456789abcdefABCDEF" for ch in s):
        raise ValueError("Accent must be a palette name or a 6-digit hex (#RRGGBB)")
    return tuple(int(s[i:i+2], 16) for i in (0, 2, 4)) + (255,)


def font_path() -> str:
    choices = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/segoeuib.ttf",
    ]
    for path in choices:
        if Path(path).exists():
            return path
    raise RuntimeError("No Unicode TrueType bold font found; supply system DejaVu Sans or Arial Bold")


def ft(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(font_path(), size)


def wrap_title(draw: ImageDraw.ImageDraw, title: str, max_w: int, max_h: int):
    title = title.strip()
    if not title:
        raise ValueError("Title cannot be empty")
    for px in range(76, 35, -1):
        f = ft(px)
        lines = []
        for raw in title.replace(" | ", "\n").split("\n"):
            words = raw.upper().split()
            if not words:
                continue
            line = ""
            for word in words:
                candidate = f"{line} {word}".strip()
                if draw.textbbox((0, 0), candidate, font=f, stroke_width=0)[2] <= max_w:
                    line = candidate
                else:
                    if line:
                        lines.append(line)
                        line = word
                    else:
                        line = word
            if line:
                lines.append(line)
        if len(lines) > 4:
            continue
        lead = int(px * 1.12)
        height = lead * len(lines)
        if height <= max_h and all(draw.textbbox((0, 0), l, font=f)[2] <= max_w for l in lines):
            return f, lines, lead
    raise ValueError("Game title is too long for layout: shorten or insert ' | ' to control wrapping")


def make_thumb(cover_path: Path, title: str, platform: str, accent: str, out: Path, subtitle: str) -> None:
    if not cover_path.is_file():
        raise FileNotFoundError(cover_path)
    accent = PALETTE.get(accent.lower(), accent)
    c = rgba(accent)
    # Dark, clean editorial base; avoid clutter or new objects.
    base = Image.new("RGBA", (W, H), (12, 17, 29, 255))
    draw = ImageDraw.Draw(base)
    draw.polygon([(0, 0), (528, 0), (384, 720), (0, 720)], fill=(29, 38, 46))
    draw.polygon([(0, 0), (422, 0), (80, 720), (0, 720)], fill=(c[0]//3+10, c[1]//3+10, c[2]//3+10))
    draw.polygon([(332, 0), (520, 0), (378, 720), (188, 720)], fill=(c[0], c[1], c[2], 255))
    draw.polygon([(435, 0), (565, 0), (423, 720), (302, 720)], fill=(24, 31, 43))
    # Small editorial accent rules.
    draw.line((31, 37, 170, 37), fill=c, width=5)
    draw.line((1090, 678, 1236, 678), fill=c, width=4)

    # Right information panel.
    x0, y0, x1, y1 = 579, 138, 1233, 619
    draw.rounded_rectangle((x0, y0, x1, y1), radius=29, fill=(9, 15, 25), outline=(c[0], c[1], c[2]), width=3)
    for yy in range(170, 592, 24):
        for xx in range(620, 1210, 26):
            draw.ellipse((xx, yy, xx+2, yy+2), fill=(56, 68, 83))

    # Cover image: contain, never crop; modest rotation for physical-box feeling.
    with Image.open(cover_path) as source:
        source = ImageOps.exif_transpose(source)
        source = source.convert("RGBA")
    source.thumbnail((477, 593), Image.Resampling.LANCZOS)
    plate = Image.new("RGBA", (source.width+18, source.height+18), (0, 0, 0, 0))
    plate_draw = ImageDraw.Draw(plate)
    plate_draw.rounded_rectangle((0, 0, plate.width-1, plate.height-1), radius=7, fill=(235, 233, 228), outline=(240, 240, 239), width=2)
    plate.alpha_composite(source, (9, 9))
    plate = plate.rotate(4.0, resample=Image.Resampling.BICUBIC, expand=True)
    # Keep cover inside canvas and mostly inside the left frame.
    px, py = 285-plate.width//2, H//2-plate.height//2+8
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.alpha_composite(plate.getchannel("A").convert("RGBA").point(lambda p: p//2), (px+19, py+18))
    shadow = shadow.filter(ImageFilter.GaussianBlur(19))
    shalpha = shadow.getchannel("A").point(lambda p: int(p*0.63))
    shadow.putalpha(shalpha)
    base = Image.alpha_composite(base, shadow)
    base.alpha_composite(plate, (px, py))
    draw = ImageDraw.Draw(base)

    # Platform pill on the upper right.
    platform = platform.strip().upper()
    pf = ft(19)
    pbox = draw.textbbox((0, 0), platform, font=pf)
    pill_width = min(400, pbox[2]+30)
    pill_x = W-42-pill_width
    draw.rounded_rectangle((pill_x, 58, W-42, 102), radius=14, fill=(18, 22, 33), outline=c, width=2)
    draw.text((pill_x + 15, 68), platform, font=pf, fill=(253, 250, 246))

    # Title, size-optimized and compact badge immediately below.
    title_font, lines, leading = wrap_title(draw, title, max_w=560, max_h=254)
    title_h = len(lines) * leading
    title_y = max(220, 398-title_h//2)
    for i, line in enumerate(lines):
        draw.text((621, title_y+i*leading), line, font=title_font, fill=(250, 248, 242), stroke_width=1, stroke_fill=(18, 19, 29))
    badge_y = title_y + title_h + 16
    badge_y = min(badge_y, 528)
    bf = ft(36)
    tbox = draw.textbbox((0, 0), subtitle, font=bf)
    badge_width = max(189, tbox[2]+38)
    draw.rounded_rectangle((621, badge_y, 621+badge_width, badge_y+63), radius=15, fill=(25, 38, 41), outline=c, width=3)
    draw.text((640, badge_y+9), subtitle, font=bf, fill=(250, 248, 242))
    draw.text((622, 643), "VOTRI VALLEY", font=ft(16), fill=(226, 225, 226))

    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, format="PNG", optimize=True)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cover", required=True, type=Path, help="User-provided original box art")
    p.add_argument("--title", required=True, help="Exact displayed title, e.g. Love Revo!! DS")
    p.add_argument("--platform", required=True, help="NINTENDO DS / PSP / PLAYSTATION 2 ...")
    p.add_argument("--accent", default="gold", help="red, pink, gold, blue, green, orange or #RRGGBB")
    p.add_argument("--subtitle", default="Việt hóa", help="Localization badge")
    p.add_argument("--output", required=True, type=Path, help="1280x720 PNG output")
    args = p.parse_args()
    make_thumb(args.cover, args.title, args.platform, args.accent, args.output, args.subtitle)
    print(f"Saved thumbnail: {args.output} (1280x720)")


if __name__ == "__main__":
    main()
