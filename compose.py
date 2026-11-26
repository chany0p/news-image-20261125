#!/usr/bin/env python3
"""Compose the news-image-20261125 entry: a 1024x1024 newspaper infographic.

Builds /output/entry.png from four text-free AI-generated panel illustrations
plus PIL-rendered captions. All text comes from PIL (DejaVu Sans Bold), so
there is no garbled AI text anywhere in the image.

Layout (1024x1024):
  header  y 0..150   navy band, title + big date
  grid    y 150..972 2x2 panels, each = illustration + caption bar
  footer  y 972..1024 small centred line
"""
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PANELS = HERE / "panels"
OUT = HERE / "entry.png"

W, H = 1024, 1024
NAVY = (13, 27, 62)
NAVY_DARK = (9, 19, 44)
GOLD = (212, 175, 105)
WHITE = (255, 255, 255)
INK = (18, 24, 38)
PAPER = (246, 244, 238)
RULE = (200, 196, 184)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (image file, caption) — captions are the verified facts of 25 Nov 2026 only.
STORIES = [
    ("media-generation-panel-hormuz-0-00a154ce-1590-4f56-9e66-3b2479e94ad3.webp",
     "HORMUZ \u2014 OIL TANKERS HIT MINES IN THE STRAIT OF HORMUZ"),
    ("media-generation-panel-shenzhou-0-85d14552-1260-4ed3-ac6a-4a188d55b9f1.webp",
     "SHENZHOU-24 \u2014 PAKISTAN\u2019S FIRST ASTRONAUT REACHES CHINA\u2019S SPACE STATION"),
    ("media-generation-panel-huawei-0-f9631b0b-5a43-4949-8792-74f12281e8e6.webp",
     "HUAWEI GUILTY \u2014 US JURY CONVICTS FIRM OF STEALING TRADE SECRETS"),
    ("media-generation-panel-tariffs-0-2ad34e16-fe76-4847-a760-4e671ffd1ee2.webp",
     "TARIFFS & MARKETS \u2014 US TO UNVEIL NEW TARIFFS; STOCKS SLIDE"),
]


def cover_crop(img: Image.Image, tw: int, th: int) -> Image.Image:
    """Centre-crop to the target aspect ratio, then resize (Lanczos)."""
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    nw, nh = round(sw * scale), round(sh * scale)
    img = img.resize((nw, nh), Image.LANCZOS)
    x, y = (nw - tw) // 2, (nh - th) // 2
    return img.crop((x, y, x + tw, y + th))


def wrap_caption(draw: ImageDraw.ImageDraw, text: str, font, max_w: int):
    """Greedy word wrap using real font metrics; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main() -> None:
    canvas = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(canvas)

    # ---- header ---------------------------------------------------------
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.rectangle([0, 146, W, 150], fill=GOLD)
    title_font = ImageFont.truetype(FONT_BOLD, 62)
    date_font = ImageFont.truetype(FONT_BOLD, 40)
    title = "THE WORLD IN ONE DAY"
    date = "WEDNESDAY, 25 NOVEMBER 2026"
    d.text(((W - d.textlength(title, font=title_font)) / 2, 14),
           title, font=title_font, fill=WHITE)
    d.text(((W - d.textlength(date, font=date_font)) / 2, 86),
           date, font=date_font, fill=GOLD)

    # ---- 2x2 grid --------------------------------------------------------
    margin, gap = 16, 16
    grid_top, grid_bottom = 150, 972
    pw = (W - 2 * margin - gap) // 2          # 488
    ph = (grid_bottom - grid_top - gap) // 2  # 403
    cap_h = 96                                 # caption bar height
    img_h = ph - cap_h                         # 307
    cap_font = ImageFont.truetype(FONT_BOLD, 25)

    for i, (fname, caption) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (pw + gap)
        y0 = grid_top + row * (ph + gap)

        img = Image.open(PANELS / fname).convert("RGB")
        canvas.paste(cover_crop(img, pw, img_h), (x0, y0))

        # caption bar
        d.rectangle([x0, y0 + img_h, x0 + pw, y0 + ph], fill=WHITE)
        d.rectangle([x0, y0 + img_h, x0 + pw, y0 + img_h + 3], fill=GOLD)
        lines = wrap_caption(d, caption, cap_font, pw - 24)
        lh = 30
        ty = y0 + img_h + (cap_h - 3 - lh * len(lines)) // 2 + 3
        for line in lines:
            d.text((x0 + 12, ty), line, font=cap_font, fill=INK)
            ty += lh

        # thin frame around the panel
        d.rectangle([x0, y0, x0 + pw - 1, y0 + ph - 1], outline=RULE, width=1)

    # ---- footer ----------------------------------------------------------
    foot_font = ImageFont.truetype(FONT_BOLD, 22)
    foot = "25 NOVEMBER 2026 \u2022 WORLD NEWS IN ONE IMAGE"
    d.text(((W - d.textlength(foot, font=foot_font)) / 2, 984),
           foot, font=foot_font, fill=(90, 90, 96))

    canvas.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
