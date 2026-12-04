#!/usr/bin/env python3
"""Draw the entry image for make.fun bounty news-image-20261203.

Renders a one-page newspaper front page -- "THE WORLD TODAY" -- summing up
the world news of Thursday 3 December 2026 as a single 1024x1024 PNG.
Pure Pillow, no network, no downloaded assets: every pixel is drawn here
(text, rules and flat pictograms), so the image is crisp and legible and
carries no garbled text.

Run:  python3 tools/draw.py   (writes entry.png next to the repo root)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (251, 247, 239)      # warm newsprint
INK = (20, 20, 20)
NAVY = (14, 42, 71)          # masthead band
NAVY_DARK = (9, 30, 52)
GOLD = (201, 162, 39)
RED = (179, 39, 30)          # kicker red
GREY = (90, 88, 82)
RULE = (216, 210, 196)       # light divider
CARD = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    """Draw lines top-left anchored; return y just below the block."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color=RED):
    f = font(SANS_B, 15)
    draw.text((x, y), label, font=f, fill=color)
    return y + 20

# ---------------------------------------------------------------- icons
# Small flat pictograms, drawn from primitives only. Each takes the draw
# context, the top-left corner of a square box and its size, plus a colour.

def icon_tanker(d, x, y, s, c):
    # sea + tanker hull + explosion burst + spiked mine
    d.rectangle([x, y + s * 0.62, x + s, y + s * 0.72], fill=(58, 110, 150))
    d.rectangle([x, y + s * 0.78, x + s, y + s * 0.86], fill=(38, 84, 120))
    d.polygon([(x + s * 0.10, y + s * 0.62), (x + s * 0.14, y + s * 0.44),
               (x + s * 0.86, y + s * 0.44), (x + s * 0.92, y + s * 0.62)],
              fill=(52, 52, 56))
    d.rectangle([x + s * 0.20, y + s * 0.32, x + s * 0.34, y + s * 0.44],
                fill=(52, 52, 56))
    d.rectangle([x + s * 0.58, y + s * 0.36, x + s * 0.66, y + s * 0.44],
                fill=(52, 52, 56))
    cx, cy, r = x + s * 0.78, y + s * 0.26, s * 0.16
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(232, 122, 26))
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45],
              fill=(255, 196, 66))
    mx, my, mr = x + s * 0.16, y + s * 0.86, s * 0.07
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(30, 30, 30))
    for ang in (45, 135, 225, 315):
        a = math.radians(ang)
        d.line([mx + mr * 0.7 * math.cos(a), my + mr * 0.7 * math.sin(a),
                mx + mr * 1.5 * math.cos(a), my + mr * 1.5 * math.sin(a)],
               fill=(30, 30, 30), width=2)


def icon_building(d, x, y, s, c):
    # shopping centre hit: tower with broken roof + blast lines
    d.rectangle([x + s * 0.18, y + s * 0.34, x + s * 0.82, y + s * 0.88],
                fill=(120, 128, 140))
    d.polygon([(x + s * 0.18, y + s * 0.34), (x + s * 0.38, y + s * 0.20),
               (x + s * 0.50, y + s * 0.34)], fill=(120, 128, 140))
    d.polygon([(x + s * 0.55, y + s * 0.34), (x + s * 0.68, y + s * 0.18),
               (x + s * 0.82, y + s * 0.34)], fill=(120, 128, 140))
    for row in range(3):
        for col in range(4):
            wx = x + s * (0.26 + col * 0.15)
            wy = y + s * (0.46 + row * 0.14)
            d.rectangle([wx, wy, wx + s * 0.08, wy + s * 0.07],
                        fill=(251, 247, 239))
    import math
    cx, cy = x + s * 0.50, y + s * 0.16
    for ang in (200, 250, 290, 340):
        a = math.radians(ang)
        d.line([cx + s * 0.10 * math.cos(a), cy + s * 0.10 * math.sin(a),
                cx + s * 0.22 * math.cos(a), cy + s * 0.22 * math.sin(a)],
               fill=(232, 122, 26), width=3)


def icon_chip(d, x, y, s, c):
    # AI chip + falling chart arrow
    d.rectangle([x + s * 0.16, y + s * 0.16, x + s * 0.68, y + s * 0.68],
                fill=(36, 68, 110))
    d.rectangle([x + s * 0.30, y + s * 0.30, x + s * 0.54, y + s * 0.54],
                fill=(251, 247, 239))
    for i in range(3):
        px = x + s * (0.24 + i * 0.14)
        d.line([px, y + s * 0.06, px, y + s * 0.16], fill=(36, 68, 110), width=3)
        d.line([px, y + s * 0.68, px, y + s * 0.78], fill=(36, 68, 110), width=3)
        py = y + s * (0.24 + i * 0.14)
        d.line([x + s * 0.06, py, x + s * 0.16, py], fill=(36, 68, 110), width=3)
        d.line([x + s * 0.68, py, x + s * 0.78, py], fill=(36, 68, 110), width=3)
    d.line([x + s * 0.74, y + s * 0.70, x + s * 0.86, y + s * 0.82,
            x + s * 0.94, y + s * 0.74], fill=(179, 39, 30), width=4)
    d.polygon([(x + s * 0.88, y + s * 0.88), (x + s * 0.97, y + s * 0.88),
               (x + s * 0.92, y + s * 0.97)], fill=(179, 39, 30))


def icon_mountains(d, x, y, s, c):
    # flood: mountains above rising water
    d.polygon([(x + s * 0.04, y + s * 0.72), (x + s * 0.30, y + s * 0.22),
               (x + s * 0.56, y + s * 0.72)], fill=(74, 96, 84))
    d.polygon([(x + s * 0.40, y + s * 0.72), (x + s * 0.68, y + s * 0.30),
               (x + s * 0.96, y + s * 0.72)], fill=(52, 74, 64))
    d.polygon([(x + s * 0.24, y + s * 0.32), (x + s * 0.30, y + s * 0.22),
               (x + s * 0.36, y + s * 0.32)], fill=(255, 255, 255))
    d.rectangle([x, y + s * 0.72, x + s, y + s * 0.80], fill=(58, 110, 150))
    d.rectangle([x, y + s * 0.84, x + s, y + s * 0.92], fill=(38, 84, 120))


def icon_missile(d, x, y, s, c):
    # missile arc over a city tower
    import math
    d.rectangle([x + s * 0.62, y + s * 0.42, x + s * 0.86, y + s * 0.92],
                fill=(120, 128, 140))
    d.rectangle([x + s * 0.68, y + s * 0.52, x + s * 0.80, y + s * 0.58],
                fill=(251, 247, 239))
    d.rectangle([x + s * 0.68, y + s * 0.66, x + s * 0.80, y + s * 0.72],
                fill=(251, 247, 239))
    d.arc([x + s * 0.02, y + s * 0.02, x + s * 0.78, y + s * 0.78],
          start=200, end=330, fill=(179, 39, 30), width=4)
    mx, my = x + s * 0.60, y + s * 0.14
    d.polygon([(mx, my - s * 0.10), (mx + s * 0.07, my + s * 0.06),
               (mx - s * 0.07, my + s * 0.06)], fill=(52, 52, 56))
    d.rectangle([mx - s * 0.05, my + s * 0.06, mx + s * 0.05, my + s * 0.14],
                fill=(52, 52, 56))
    d.polygon([(mx - s * 0.05, my + s * 0.14), (mx - s * 0.11, my + s * 0.20),
               (mx - s * 0.02, my + s * 0.16)], fill=(232, 122, 26))
    d.polygon([(mx + s * 0.05, my + s * 0.14), (mx + s * 0.11, my + s * 0.20),
               (mx + s * 0.02, my + s * 0.16)], fill=(232, 122, 26))


def icon_shield(d, x, y, s, c):
    # nuclear shield: shield outline + star
    import math
    d.polygon([(x + s * 0.50, y + s * 0.06), (x + s * 0.90, y + s * 0.18),
               (x + s * 0.90, y + s * 0.52), (x + s * 0.50, y + s * 0.94),
               (x + s * 0.10, y + s * 0.52), (x + s * 0.10, y + s * 0.18)],
              fill=(36, 68, 110))
    d.polygon([(x + s * 0.50, y + s * 0.14), (x + s * 0.82, y + s * 0.24),
               (x + s * 0.82, y + s * 0.50), (x + s * 0.50, y + s * 0.86),
               (x + s * 0.18, y + s * 0.50), (x + s * 0.18, y + s * 0.24)],
              fill=(251, 247, 239))
    cx, cy, r = x + s * 0.50, y + s * 0.48, s * 0.20
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(201, 162, 39))


def icon_fuel(d, x, y, s, c):
    # hospital cross + fuel drop
    d.rectangle([x + s * 0.06, y + s * 0.06, x + s * 0.52, y + s * 0.52],
                fill=(255, 255, 255), outline=(179, 39, 30), width=3)
    d.rectangle([x + s * 0.24, y + s * 0.14, x + s * 0.34, y + s * 0.44],
                fill=(179, 39, 30))
    d.rectangle([x + s * 0.14, y + s * 0.24, x + s * 0.44, y + s * 0.34],
                fill=(179, 39, 30))
    cx, cy = x + s * 0.74, y + s * 0.66
    d.polygon([(cx, cy - s * 0.24), (cx + s * 0.16, cy + s * 0.06),
               (cx - s * 0.16, cy + s * 0.06)], fill=(232, 122, 26))
    d.pieslice([cx - s * 0.16, cy - s * 0.10, cx + s * 0.16, cy + s * 0.22],
               start=0, end=180, fill=(232, 122, 26))

# ---------------------------------------------------------------- layout

def masthead(d):
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.rectangle([0, 132, W, 136], fill=GOLD)
    top = font(SANS_B, 15)
    label = "MAKE.FUN  ·  WORLD NEWS IN ONE IMAGE"
    d.text(((W - d.textlength(label, font=top)) / 2, 10), label,
           font=top, fill=(168, 190, 214))
    title = font(SERIF, 72)
    t = "THE WORLD TODAY"
    d.text(((W - d.textlength(t, font=title)) / 2, 28), t,
           font=title, fill=(255, 255, 255))
    date = font(SANS_B, 22)
    dt = "THURSDAY  ·  3 DECEMBER 2026"
    d.text(((W - d.textlength(dt, font=date)) / 2, 102), dt,
           font=date, fill=(232, 196, 90))


def lead_story(d):
    x0, y0, x1 = 28, 144, 996
    # illustration panel, left
    px, py, pw, ph = x0, y0, 520, 288
    sky = (250, 214, 158)
    d.rectangle([px, py, px + pw, py + ph], fill=sky)
    d.rectangle([px, py + ph - 96, px + pw, py + ph], fill=(38, 84, 120))
    d.rectangle([px, py + ph - 96, px + pw, py + ph - 88], fill=(58, 110, 150))
    # low sun, top-left, clear of the blast
    d.ellipse([px + 34, py + 22, px + 82, py + 70], fill=(255, 196, 66))
    d.ellipse([px + 44, py + 32, px + 72, py + 60], fill=(255, 226, 130))
    # tanker
    d.polygon([(px + 36, py + ph - 96), (px + 52, py + ph - 150),
               (px + 420, py + ph - 150), (px + 448, py + ph - 96)],
              fill=(52, 52, 56))
    d.rectangle([px + 78, py + ph - 182, px + 130, py + ph - 150],
                fill=(52, 52, 56))
    d.rectangle([px + 300, py + ph - 172, px + 330, py + ph - 150],
                fill=(52, 52, 56))
    for wx in range(150, 300, 26):
        d.rectangle([px + wx, py + ph - 140, px + wx + 12, py + ph - 128],
                    fill=(251, 247, 239))
    # explosion burst above the bow
    import math
    cx, cy, r = px + 428, py + 96, 52
    pts = []
    for i in range(24):
        ang = i * math.pi / 12
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(232, 122, 26))
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(255, 196, 66))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 236, 170))
    # smoke
    for sx, sy, sr in ((px + 380, py + 40, 16), (px + 348, py + 22, 12),
                       (px + 410, py + 26, 13)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
    # mine in the water, foreground right, clear of the caption
    mx, my, mr = px + 452, py + ph - 36, 16
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(30, 30, 30))
    for ang in (45, 135, 225, 315):
        a = math.radians(ang)
        d.line([mx + mr * 0.7 * math.cos(a), my + mr * 0.7 * math.sin(a),
                mx + mr * 1.6 * math.cos(a), my + mr * 1.6 * math.sin(a)],
               fill=(30, 30, 30), width=3)
    d.rectangle([px, py, px + pw, py + ph], outline=(20, 20, 20), width=2)
    cap = font(SANS, 14)
    d.text((px + 8, py + ph - 22),
           "The Strait of Hormuz — illustration", font=cap, fill=(255, 255, 255))

    # text column, right
    tx = px + pw + 24
    tw = x1 - tx
    y = py + 2
    y = kicker(d, tx, y, "LEAD  ·  STRAIT OF HORMUZ")
    y += 6
    y = text_block(d, tx, y,
                   wrap(d, "Tanker explodes on a mine leaving the Strait of Hormuz",
                        font(SERIF, 38), tw), font(SERIF, 38), leading=43)
    y += 8
    y = text_block(d, tx, y,
                   wrap(d, "Iran's Revolutionary Guard says the tanker hit a sea mine "
                           "on an unauthorised southern route out of the strait, "
                           "under US military escort. The blast set it ablaze.",
                        font(SANS, 20), tw), font(SANS, 20), leading=25)
    y += 10
    src = font(SANS_B, 14)
    d.text((tx, y), "REUTERS", font=src, fill=GREY)


STORIES = [
    ("KYIV", "Missile hits Kyiv shopping centre",
     "A Russian missile struck a mall in Obolon; at least 4 killed, "
     "26 wounded. — AP", icon_building),
    ("WASHINGTON", "Nvidia chief: our chips are being smuggled",
     "Huang tells the Senate Nvidia AI chips reach China; Bitcoin hits "
     "a two-year low. — CNBC", icon_chip),
    ("NEPAL", "3,915 flood missing declared dead",
     "Nepal declares dead the 3,915 missing since August's floods: "
     "3,292 Nepalis, 623 foreigners. — ITV", icon_mountains),
    ("RIYADH", "Houthi missile debris hits Riyadh tower",
     "Houthi missile downed over Riyadh; debris wounds 4. Four Syrian "
     "officers die at a naval base. — AFP", icon_missile),
    ("EUROPE", "Denmark joins France's nuclear shield",
     "Copenhagen joins France's nuclear deterrence; Berlin summons "
     "Russia's envoy over Kyiv. — Reuters", icon_shield),
    ("GAZA", "Gaza hospitals 'days from running dry'",
     "Gaza hospitals have days of fuel left; a US-led force may deploy "
     "500 troops within 60 days. — Reuters", icon_fuel),
]


def story_card(d, x, y, w, h, kicker_text, headline, body, icon_fn):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=1)
    d.rectangle([x, y, x + w, y + 4], fill=NAVY)
    pad = 14
    icon_fn(d, x + pad, y + 14, 44, NAVY)
    kx = x + pad + 44 + 10
    kicker(d, kx, y + 16, kicker_text)
    d.line([x + pad, y + 66, x + w - pad, y + 66], fill=RULE, width=1)
    yy = y + 74
    yy = text_block(d, x + pad, yy,
                    wrap(d, headline, font(SERIF, 24), w - 2 * pad),
                    font(SERIF, 24), leading=28)
    yy += 6
    text_block(d, x + pad, yy,
               wrap(d, body, font(SANS, 16), w - 2 * pad),
               font(SANS, 16), leading=20)


def also_strip(d, y):
    d.rectangle([28, y, 996, y + 74], fill=(238, 232, 218))
    d.rectangle([28, y, 996, y + 74], outline=RULE, width=1)
    head = font(SANS_B, 15)
    d.text((44, y + 10), "ALSO ON 3 DECEMBER", font=head, fill=RED)
    body = font(SANS, 17)
    items = ("Israel: Eisenkot nears an anti-Netanyahu coalition  ·  "
             "South Korea: ex-first lady's 5-year jail term upheld  ·  "
             "Ethiopia: Abiy set to become president  ·  "
             "November hottest on record, +2.05 °C  ·  "
             "Haiti: troops retake Carrefour from gangs  ·  "
             "France to review the 1825 Haiti debt")
    lines = []
    for size in (17, 16, 15, 14):  # shrink until every item fits two lines
        body = font(SANS, size)
        lines = wrap(d, items, body, 996 - 28 - 44)
        if len(lines) <= 2:
            break
    yy = y + 32
    for line in lines[:2]:
        d.text((44, yy), line, font=body, fill=INK)
        yy += 21


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead_story(d)
    d.line([28, 444, 996, 444], fill=INK, width=2)
    gx, gy, gw, gh, gap = 28, 456, 312, 216, 16
    for i, (k, hl, body, icon_fn) in enumerate(STORIES):
        cx = gx + (i % 3) * (gw + gap)
        cy = gy + (i // 3) * (gh + gap)
        story_card(d, cx, cy, gw, gh, k, hl, body, icon_fn)
    also_strip(d, 912)
    foot = font(SANS, 14)
    f = ("Events of Thursday 3 December 2026, as reported that day  ·  "
         "Sources: Reuters, AP, AFP, CNBC, ITV")
    d.text(((W - d.textlength(f, font=foot)) / 2, 992), f,
           font=foot, fill=GREY)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
