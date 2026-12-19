"""Render documentation figures from Parallax v23 evidence (Python + Pillow)."""

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).resolve().parent
source = here.parent / "evidence23"
if not source.exists():
    source = Path("finaloverlay/research-data/v23/evidence23")
evidence = json.loads(source.read_text())
BG, CARD, FG, SILVER, TEAL, GOLD, GRID = (
    "#0a1220", "#111e31", "#f2f7fb", "#a7bbc9", "#72ead6", "#ffbf88", "#30435b"
)
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(size, bold=False):
    return ImageFont.truetype(str(FONT_DIR / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)


def canvas(title, subtitle, height=405):
    im = Image.new("RGB", (1000, height), BG)
    draw = ImageDraw.Draw(im)
    draw.text((34, 24), title, font=font(30, True), fill=FG)
    draw.text((35, 67), subtitle, font=font(16), fill=SILVER)
    return im, draw


def save(im, name):
    im.save(here / name, optimize=True)


# Calibrated images binned to the exact display grids stored in evidence23.
im, draw = canvas("MZS-1  |  the same patch in three Webb bands",
                  "NGC 602 · North up, east left · Orange circle: 3″ measurement aperture", 445)
palette = [(6, 12, 26), (21, 48, 78), (39, 102, 130), (93, 182, 175), (246, 219, 158), (255, 248, 229)]


def pixel(h):
    if h == "x":
        return (70, 65, 94)
    v = int(h, 16) / 3
    k = min(4, int(v))
    return tuple(round(a + (v - k) * (b - a)) for a, b in zip(palette[k], palette[k + 1]))


for index, (band, wave) in enumerate((("F770W", "7.7 µm"), ("F1500W", "15.0 µm"), ("F2550W", "25.5 µm"))):
    item = evidence["images"]["n" + band]
    grid = item["map"]
    n = grid["n"]
    assert len(grid["levels"]) == n * n
    tile = Image.new("RGB", (n, n))
    tile.putdata([pixel(h) for h in grid["levels"]])
    x, y, size = 35 + index * 319, 131, 290
    im.paste(tile.resize((size, size), Image.Resampling.NEAREST), (x, y))
    r = 3 * size / (n * item["step"])
    cx, cy = x + size / 2, y + size / 2
    draw.ellipse((cx-r, cy-r, cx+r, cy+r), outline=GOLD, width=2)
    draw.line((cx-7, cy, cx+7, cy), fill=FG, width=2)
    draw.line((cx, cy-7, cx, cy+7), fill=FG, width=2)
    draw.text((x, 100), f"{band}   {wave}", font=font(19, True), fill=FG)
    bar = size / (n * item["step"])
    draw.line((x+13, y+size-15, x+13+bar, y+size-15), fill=FG, width=2)
    draw.text((x+13, y+size-36), "1″", font=font(13, True), fill=FG)
save(im, "ngc602-three-bands.png")

# S/N-standardized Roman repeatability comparison, exact archived rates.
im, draw = canvas("How often did a Roman source appear to fade?",
                  "Four F213 exposures · at least 5% fainter in the last frame · matched signal-to-noise", 422)
draw.rounded_rectangle((35, 107, 965, 400), radius=12, fill=CARD)
for tick in (0, 4, 8, 12, 16):
    x = 268 + 38 * tick
    draw.line((x, 134, x, 348), fill=GRID, width=1)
    draw.text((x, 356), f"{tick}%", anchor="ma", font=font(14), fill=SILVER)
for j, (key, label) in enumerate((("aper04_flux", "0.4″ aperture"), ("aper02_flux", "0.2″ aperture"), ("psf_flux", "PSF fit"))):
    y = 145 + j * 70
    draw.text((57, y+12), label, font=font(18, True), fill=FG)
    for b, (group, color) in enumerate((("near", GOLD), ("isolated", TEAL))):
        pct = 100 * evidence["roman"]["standardized"][key][group][0]
        h = y + b * 24
        x2 = 268 + 38 * pct
        draw.rounded_rectangle((268, h, x2, h+17), radius=4, fill=color)
        draw.text((x2+10, h-2), f"{pct:.2f}%", font=font(14, True), fill=FG)
draw.ellipse((58, 371, 70, 383), fill=GOLD)
draw.text((79, 367), "Crowded", font=font(15), fill=FG)
draw.ellipse((153, 371, 165, 383), fill=TEAL)
draw.text((174, 367), "Isolated", font=font(15), fill=FG)
save(im, "roman-crowding-control.png")

# Model curves from the sampled Gaia-based tracks, not photographs.
im, draw = canvas("Barnard’s star  |  where the observer is matters",
                  "Predicted angular separation · Gaia DR3 pair · days around the modeled Earth minimum", 437)
draw.rounded_rectangle((30, 103, 970, 414), radius=12, fill=CARD)
r = evidence["stellar"]["rows"][0]
t = [list(map(lambda p: math.hypot(*p), r[k])) for k in ("observed", "bary")]
assert all(len(s)==141 for s in t)
X = lambda i: 100 + 825*i/140
Y = lambda v: 346 - 190*v/2.5
for j in range(6):
    yy=Y(j*0.5)
    draw.line((100,yy,925,yy), fill=GRID, width=1)
    draw.text((90,yy), f"{j/2:.1f}″", anchor="rm", fill=SILVER, font=font(14))
for j in range(5):
    x=X(j*35)
    draw.line((x,156,x,346), fill=GRID, width=1)
    draw.text((x,358), f"{j*35-70:+d}" if j!=2 else "0", anchor="ma", fill=SILVER,font=font(14))
for s,c in zip(t,(TEAL,GOLD)):
    draw.line([(X(i),Y(v)) for i,v in enumerate(s)],fill=c,width=4,joint="curve")
    x,y=X(70),Y(s[70])
    draw.ellipse((x-5,y-5,x+5,y+5),fill=c)
draw.text((100, 119), "Earth observer (350 mas at fitted minimum)", fill=TEAL,font=font(15,True))
draw.text((518, 119), "Solar System barycenter (894 mas)", fill=GOLD,font=font(15,True))
draw.text((99, 390), "Projected on the sky; this is not a close physical encounter.", fill=SILVER,font=font(15))
save(im, "barnard-observer-track.png")
