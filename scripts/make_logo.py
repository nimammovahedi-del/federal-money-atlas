"""Draw the logo (a striped globe settling into green): logo.svg, favicon.svg, apple-touch-icon.png, and the mark in og.png.

Usage: python3 scripts/make_logo.py   (needs Pillow)
"""
from math import sqrt
from pathlib import Path
from PIL import Image, ImageDraw

PUB = Path(__file__).resolve().parent.parent / "site" / "public"
INK, GREEN, BG = "#0A0A0A", "#51DA4C", "#F6F6F6"
FULL = [(4, 7), (11, 16), (20, 27), (31, 40), (44, 60)]     # 64-unit grid; the last band is green
TAB = [(0, 2), (3, 6), (7, 10), (11, 16)]                   # 16-unit grid, whole pixels: stays crisp in a browser tab

def paths(bands, c, r):
    h = lambda y: sqrt(max(0, r * r - (y - c) ** 2))
    return [f"M{c-h(a):.2f} {a}H{c+h(a):.2f}A{r} {r} 0 0 1 {c+h(b):.2f} {b}H{c-h(b):.2f}A{r} {r} 0 0 1 {c-h(a):.2f} {a}Z" for a, b in bands]

def svg(bands, size, c, r, style=""):
    *dark, last = paths(bands, c, r)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">{style}<path class="i" fill="{INK}" d="{"".join(dark)}"/><path fill="{GREEN}" d="{last}"/></svg>\n'

def draw(px, ink, bg):
    n = px * 8; mask = Image.new("L", (n, n)); k = n / 56
    ImageDraw.Draw(mask).ellipse((0, 0, n - 1, n - 1), fill=255)
    im = Image.new("RGB", (n, n), bg); bars = Image.new("RGB", (n, n), bg); d = ImageDraw.Draw(bars)
    for i, (a, b) in enumerate(FULL):
        d.rectangle((0, (a - 4) * k, n, (b - 4) * k), fill=GREEN if i == 4 else ink)
    im.paste(bars, mask=mask)
    return im.resize((px, px), Image.LANCZOS)

(PUB / "logo.svg").write_text(svg(FULL, 64, 32, 28))
(PUB / "favicon.svg").write_text(svg(TAB, 16, 8, 8, "<style>@media(prefers-color-scheme:dark){.i{fill:#fff}}</style>"))
icon = Image.new("RGB", (180, 180), INK); icon.paste(draw(116, "#FFFFFF", INK), (32, 32)); icon.save(PUB / "apple-touch-icon.png")
og = Image.open(PUB / "og.png").convert("RGB")
ImageDraw.Draw(og).rectangle((60, 60, 119, 120), fill=BG); og.paste(draw(44, INK, BG), (69, 64)); og.save(PUB / "og.png")
