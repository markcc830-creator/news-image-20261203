#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Own code: every headline below was verified against real reporting on
3 December 2026 (Just Security Early Edition, Korea Herald/AP, AFP via
Copernicus, SCMP, Business Standard). Run: python3 draw_news_image.py
Writes entry.png next to this script. Deterministic: same bytes every run.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (22, 22, 22)
NAVY = (20, 48, 74)
NAVY2 = (31, 78, 121)
SEA = (23, 68, 104)
RED = (180, 35, 24)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 36)
F_KICK = font("DejaVuSans-Bold.ttf", 24)
F_HEAD = font("DejaVuSans-Bold.ttf", 40)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 33)
F_DECK = font("DejaVuSans.ttf", 26)
F_CAP = font("DejaVuSans-Bold.ttf", 22)
F_FOOT = font("DejaVuSans.ttf", 21)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

# ---------- masthead ----------
d.rectangle([0, 0, W, 140], fill=NAVY)
d.text((32, 18), "THE DAY IN ONE IMAGE", font=F_TITLE, fill=WHITE)
d.text((32, 84), "Thursday, 3 December 2026", font=F_DATE, fill=GOLD)
d.rectangle([0, 140, W, 146], fill=GOLD)

# ---------- lead visual: Strait of Hormuz ----------
VX, VY, VW, VH = 32, 160, 960, 240
d.rectangle([VX, VY, VX + VW, VY + VH], fill=NAVY2)
# sun
d.ellipse([VX + 700, VY + 28, VX + 780, VY + 108], fill=(240, 214, 130))
# sea
d.rectangle([VX, VY + 150, VX + VW, VY + VH], fill=SEA)
for i, yy in enumerate(range(VY + 162, VY + 232, 22)):
    d.arc([VX + 20 + (i % 2) * 40, yy, VX + 180 + (i % 2) * 40, yy + 26],
          start=180, end=360, fill=(150, 190, 220), width=3)
    d.arc([VX + 420 + (i % 2) * 30, yy, VX + 580 + (i % 2) * 30, yy + 26],
          start=180, end=360, fill=(150, 190, 220), width=3)
    d.arc([VX + 700 + (i % 2) * 50, yy, VX + 900 + (i % 2) * 50, yy + 26],
          start=180, end=360, fill=(150, 190, 220), width=3)
# tanker silhouette
d.rectangle([VX + 90, VY + 168, VX + 560, VY + 205], fill=(16, 16, 16))
d.rectangle([VX + 400, VY + 132, VX + 520, VY + 168], fill=(16, 16, 16))
d.rectangle([VX + 470, VY + 110, VX + 500, VY + 132], fill=(16, 16, 16))
d.rectangle([VX + 120, VY + 205, VX + 530, VY + 211], fill=RED)
# explosion burst at the bow
cx, cy = VX + 590, VY + 152
import math
pts = []
for k in range(16):
    ang = math.pi * 2 * k / 16
    r = 52 if k % 2 == 0 else 24
    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.85))
d.polygon(pts, fill=(232, 126, 32))
d.ellipse([cx - 20, cy - 18, cx + 20, cy + 18], fill=(245, 200, 60))
# caption bar
d.rectangle([VX, VY + VH - 34, VX + VW, VY + VH], fill=(0, 0, 0))
d.text((VX + 14, VY + VH - 29), "STRAIT OF HORMUZ  —  TANKER HIT BY A SEA MINE",
       font=F_CAP, fill=WHITE)

# ---------- lead headline ----------
y = 416
d.text((32, y), "IRAN WAR", font=F_KICK, fill=RED)
y = text_block(32, y + 32, 960,
               wrap("Tanker explodes after hitting a mine in the Strait of Hormuz",
                    F_HEAD, 960), F_HEAD)
y = text_block(32, y + 6, 960,
               wrap("The IRGC Navy says the tanker struck a mine leaving the strait "
                    "under US air cover — as the Iran war dominates the day.",
                    F_DECK, 960), F_DECK)
d.line([32, y + 12, W - 32, y + 12], fill=GREY, width=2)

# ---------- 2x2 story grid ----------
stories = [
    ("OBITUARY", "Buffett dies at 96",
     "Investing titan Warren Buffett dies aged 96."),
    ("CLIMATE", "World passes 2\u00b0C",
     "November 2026: the first month ever past 2\u00b0C above "
     "pre-industrial levels."),
    ("UKRAINE", "Kyiv hit again",
     "Russian strike on a shopping centre kills 4; 14 dead across "
     "Kyiv and Kharkiv in a day of attacks."),
    ("ISRAEL", "Eisenkot nears power",
     "Israel's PM-elect is on the cusp of ousting Netanyahu as "
     "allied lawmakers break ranks."),
]
F_DECK_SM = font("DejaVuSans.ttf", 24)
gx0, gy0 = 32, y + 30
col_w, row_h = 472, 148
for i, (kick, head, deck) in enumerate(stories):
    x = gx0 + (i % 2) * (col_w + 16)
    yy = gy0 + (i // 2) * row_h
    d.text((x, yy), kick, font=F_KICK, fill=RED)
    d.text((x, yy + 30), head, font=F_HEAD_SM, fill=INK)
    text_block(x, yy + 72, col_w, wrap(deck, F_DECK_SM, col_w), F_DECK_SM, leading=29)

# ---------- footer strip ----------
fy = 954
d.rectangle([0, fy, W, H], fill=NAVY)
foot = ("ALSO  •  Nobel chief ousted  •  Nepal: 4,000 flood missing declared dead  •  "
        "Houthi debris hits Riyadh tower  •  Huang grilled by Senate  •  "
        "El Niño into 2027")
text_block(32, fy + 9, 960, wrap(foot, F_FOOT, 960), F_FOOT, fill=WHITE, leading=26)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(f"wrote {out} ({os.path.getsize(out)} bytes, {img.size})")
