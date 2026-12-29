#!/usr/bin/env python3
"""Self-made GoBull quote-post image: black/gold minimalist, fees->stock theme.
Text is limited to what the draft verified: GoBull plans up to 2% StockBack,
waitlist at gobull.ai/waitlist. No return guarantee is stated or implied.
"""
from PIL import Image, ImageDraw, ImageFont
import math, pathlib

W, H = 1600, 900
BG = (0, 0, 0)
GOLD = (201, 168, 106)      # #C9A86A
GOLD_DIM = (122, 102, 64)
WHITE = (245, 242, 236)
GREY = (150, 146, 138)

out = pathlib.Path.home() / "workspace/makefun-batch-20261229/gobull-image.png"
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(path, size): return ImageFont.truetype(path, size)

# thin gold frame
d.rectangle([36, 36, W-37, H-37], outline=GOLD_DIM, width=2)

# --- right motif: open return-loop arc + ascending stock bars inside ---
cx, cy, r = 1175, 430, 265
# arc with a gap at lower-left, drawn as thick polyline segments
for i in range(0, 321):
    a1 = math.radians(140 + i)          # start lower-left, sweep clockwise
    a2 = math.radians(140 + i + 1.6)
    d.line([(cx + r*math.cos(a1), cy + r*math.sin(a1)),
            (cx + r*math.cos(a2), cy + r*math.sin(a2))], fill=GOLD, width=7)
# arrowhead at arc end (pointing back inward = "back")
end = math.radians(140 + 320)
ex, ey = cx + r*math.cos(end), cy + r*math.sin(end)
tang = end + math.pi/2
for s in (-1, 1):
    ang = tang + math.pi + s*0.45
    d.line([(ex, ey), (ex + 46*math.cos(ang), ey + 46*math.sin(ang))], fill=GOLD, width=7)
# fee dots travelling along the loop
for deg in (175, 215, 260, 310, 355, 400):
    a = math.radians(deg)
    x, y = cx + r*math.cos(a), cy + r*math.sin(a)
    d.ellipse([x-9, y-9, x+9, y+9], fill=BG, outline=GOLD, width=3)
# ascending bars (stock) inside the loop
base_y = cy + 150
for i, h in enumerate((70, 115, 165, 225)):
    x0 = cx - 150 + i*82
    d.rectangle([x0, base_y-h, x0+48, base_y], outline=GOLD, width=4)
d.line([(cx-175, base_y), (cx+185, base_y)], fill=GOLD_DIM, width=3)

# --- left text ---
x = 110
d.text((x, 150), "FEES OUT.", font=font(BOLD, 104), fill=WHITE)
d.text((x, 272), "STOCK BACK?", font=font(BOLD, 104), fill=GOLD)
d.line([(x+4, 432), (x+180, 432)], fill=GOLD, width=5)
d.text((x, 468), "Planned: up to 2% of every trade", font=font(REG, 40), fill=WHITE)
d.text((x, 524), "returned as stock.", font=font(REG, 40), fill=WHITE)
d.text((x, 616), "Waitlist:  gobull.ai/waitlist", font=font(BOLD, 38), fill=GOLD)
d.text((x, 786), "* As described by @GoBull_AI. Not a return guarantee.",
       font=font(REG, 26), fill=GREY)

img.save(out, "PNG")
print(out, img.size)
