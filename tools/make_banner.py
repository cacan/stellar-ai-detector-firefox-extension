"""Generate assets/banner.png (1280x640, <1 MB PNG) matching the Stellar AI Detector Chrome banner."""

from __future__ import annotations

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "banner.png"
WIDTH, HEIGHT = 1280, 640
BG = (10, 14, 23)  # #0a0e17
GRID = (22, 30, 46)


def _lerp_color(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def _arc_color(t: float) -> tuple[int, int, int]:
    # Green -> Amber -> Red gradient matching Chrome banner
    green = (16, 185, 129)
    amber = (245, 158, 11)
    red = (239, 68, 68)
    if t < 0.5:
        return _lerp_color(green, amber, t * 2.0)
    return _lerp_color(amber, red, (t - 0.5) * 2.0)


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        ("C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"),
        ("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # Render at 2x for crisp anti-aliasing, then downsample with LANCZOS.
    scale = 2
    w, h = WIDTH * scale, HEIGHT * scale
    img = Image.new("RGB", (w, h), BG)
    draw = ImageDraw.Draw(img)

    # Subtle background grid
    step = 64 * scale
    for x in range(0, w, step):
        draw.line([(x, 0), (x, h)], fill=GRID, width=1 * scale)
    for y in range(0, h, step):
        draw.line([(0, y), (w, y)], fill=GRID, width=1 * scale)

    # Logo gauge arc (220 degrees) centered on left side with generous margin
    cx, cy = 310 * scale, 320 * scale
    radius = 128 * scale
    stroke = 18 * scale
    start_deg = 160.0
    sweep_deg = 220.0
    steps = 220

    for i in range(steps):
        t = i / (steps - 1)
        ang = math.radians(start_deg + sweep_deg * t)
        px = cx + math.cos(ang) * radius
        py = cy + math.sin(ang) * radius
        color = _arc_color(t)
        r = stroke / 2
        draw.ellipse((px - r, py - r, px + r, py + r), fill=color)

    # 4-point cyan star inside the arc
    outer_r = 72 * scale
    inner_r = 21 * scale
    star_pts = []
    for i in range(8):
        ang = math.radians(-90 + i * 45)
        r = outer_r if i % 2 == 0 else inner_r
        star_pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    draw.polygon(star_pts, fill=(56, 189, 248))

    # Crisp typography
    title_font = _load_font(68 * scale, bold=True)
    sub_font = _load_font(34 * scale, bold=False)
    tag_font = _load_font(22 * scale, bold=False)

    tx = 510 * scale
    draw.text((tx, 232 * scale), "Stellar AI Detector", font=title_font, fill=(248, 250, 252))
    draw.text((tx, 330 * scale), "Firefox Extension", font=sub_font, fill=(56, 189, 248))
    draw.text((tx, 392 * scale), "EN | HR  |  Manifest V3 Sidebar  |  Zero Raw-Text Storage", font=tag_font, fill=(148, 163, 184))

    final = img.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    final.save(OUT, format="PNG", optimize=True)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes, {WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
