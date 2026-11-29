#!/usr/bin/env python3
"""Render THE SATURDAY GLOBE (news-image-20261128) -> entry.png.

Local render script only. main.py NEVER imports this file and the grader
never runs it; it only copies the pre-rendered entry.png.
Data comes from stories.py (research file only).
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont

import stories

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---------------------------------------------------------------
PAPER = (246, 241, 231)
NAVY = (14, 30, 51)
NAVY2 = (19, 42, 71)
GOLD = (201, 162, 39)
GOLD_D = (164, 128, 20)
INK = (26, 26, 26)
GREY = (96, 96, 96)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
RED = (163, 22, 33)
TEAL = (31, 111, 111)
OCEAN = (207, 224, 232)
LAND = (127, 168, 138)

# --- fonts: repo fonts first, then system, then PIL default ----------------
_FONT_CACHE = {}


def _font_file(name):
    here = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.join(here, "fonts", name)
    if os.path.exists(repo):
        return repo
    for base in ("/usr/share/fonts/truetype/dejavu/",
                 "/usr/share/fonts/truetype/liberation/"):
        cand = os.path.join(base, name)
        if os.path.exists(cand):
            return cand
    return None


def F(name, size):
    key = (name, size)
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]
    path = _font_file(name)
    try:
        font = ImageFont.truetype(path, size) if path else ImageFont.load_default()
    except Exception:
        font = ImageFont.load_default()
    _FONT_CACHE[key] = font
    return font


SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF_I = "LiberationSerif-Italic.ttf"

# --- text helpers ----------------------------------------------------------


def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, font, fill, max_w, lh, max_lines=None):
    lines = wrap(text, font, max_w)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        while font.getlength(lines[-1] + "…") > max_w and len(lines[-1]) > 1:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "…"
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return len(lines)


def text_w(d, text, font):
    return font.getlength(text)


def chip(d, x, y, label, bg, fg, font):
    w = int(font.getlength(label)) + 12
    h = 15
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    d.text((x + 6, y + 2), label, font=font, fill=fg)
    return w


# --- flat illustrated scenes ----------------------------------------------
# Every scene draws only simple shapes inside (x, y, w, h).


def _sky_bands(d, x, y, w, h, colors):
    n = len(colors)
    for i, c in enumerate(colors):
        d.rectangle([x, y + i * h // n, x + w, y + (i + 1) * h // n], fill=c)


def scene_gulf(d, x, y, w, h):
    _sky_bands(d, x, y, w, h, [(232, 134, 46), (170, 90, 70), (59, 43, 79)])
    d.ellipse([x + int(w * 0.68), y + int(h * 0.10), x + int(w * 0.82), y + int(h * 0.10) + int(w * 0.14)], fill=(255, 196, 90))
    sea_y = y + int(h * 0.62)
    d.rectangle([x, sea_y, x + w, y + h], fill=(18, 50, 74))
    d.rectangle([x, sea_y, x + w, sea_y + 2], fill=(120, 170, 200))
    # tanker silhouette
    hx, hy, hw, hh = x + int(w * 0.10), sea_y - int(h * 0.16), int(w * 0.52), int(h * 0.16)
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=(12, 12, 14))
    d.rectangle([hx + 6, hy - int(h * 0.10), hx + int(hw * 0.35), hy], fill=(200, 60, 50))
    d.rectangle([hx + int(hw * 0.42), hy - int(h * 0.07), hx + int(hw * 0.62), hy], fill=(230, 230, 230))
    d.rectangle([hx + int(hw * 0.68), hy - int(h * 0.12), hx + int(hw * 0.95), hy], fill=(201, 162, 39))
    # missile streak
    mx, my = x + int(w * 0.72), y + int(h * 0.28)
    d.line([(mx, my), (mx + int(w * 0.16), my - int(h * 0.18))], fill=(255, 255, 255), width=3)
    d.ellipse([mx + int(w * 0.16) - 4, my - int(h * 0.18) - 4, mx + int(w * 0.16) + 4, my - int(h * 0.18) + 4], fill=(255, 140, 40))


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 27, 46))
    rnd = random.Random(7)
    for _ in range(26):
        sx = x + rnd.randint(4, w - 4)
        sy = y + rnd.randint(4, int(h * 0.55))
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # drones: small crosses with red lights
    for dx, dy, s in ((0.18, 0.22, 7), (0.42, 0.14, 6), (0.66, 0.26, 8), (0.85, 0.16, 5)):
        cx, cy = x + int(w * dx), y + int(h * dy)
        d.line([(cx - s, cy), (cx + s, cy)], fill=(180, 180, 180), width=2)
        d.line([(cx, cy - s), (cx, cy + s)], fill=(180, 180, 180), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 60, 60))
    # bridge with broken deck + explosion
    by = y + int(h * 0.72)
    d.line([(x + 4, by), (x + int(w * 0.42), by)], fill=(150, 150, 150), width=5)
    d.line([(x + int(w * 0.58), by), (x + w - 4, by)], fill=(150, 150, 150), width=5)
    d.arc([x + int(w * 0.28), by - int(h * 0.30), x + int(w * 0.72), by + int(h * 0.10)], 180, 360, fill=(150, 150, 150), width=4)
    ex, ey = x + w // 2, by - int(h * 0.10)
    d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=(255, 140, 40))
    d.ellipse([ex - 6, ey - 6, ex + 6, ey + 6], fill=(255, 220, 90))


def scene_taiwan(d, x, y, w, h):
    _sky_bands(d, x, y, w, h, [(188, 216, 232), (220, 232, 238)])
    d.ellipse([x + int(w * 0.80), y + int(h * 0.08), x + int(w * 0.80) + int(w * 0.12), y + int(h * 0.08) + int(w * 0.12)], fill=(255, 205, 80))
    # ballot box
    bx, by, bw, bh = x + int(w * 0.34), y + int(h * 0.42), int(w * 0.32), int(h * 0.42)
    d.rectangle([bx, by, bx + bw, by + bh], fill=NAVY)
    d.rectangle([bx, by, bx + bw, by + int(h * 0.07)], fill=GOLD)
    d.rectangle([bx + int(bw * 0.30), by - int(h * 0.10), bx + int(bw * 0.70), by + int(h * 0.02)], fill=(255, 255, 255))
    # ballot slip going in
    d.polygon([(bx + int(bw * 0.34), by - int(h * 0.26)), (bx + int(bw * 0.66), by - int(h * 0.26)),
               (bx + int(bw * 0.62), by - int(h * 0.10)), (bx + int(bw * 0.38), by - int(h * 0.10))], fill=(255, 255, 255))
    # confetti
    rnd = random.Random(11)
    for _ in range(14):
        cx = x + rnd.randint(4, w - 4)
        cy = y + rnd.randint(4, int(h * 0.5))
        d.rectangle([cx, cy, cx + 4, cy + 3], fill=rnd.choice([(201, 162, 39), (31, 111, 111), (163, 22, 33)]))


def _bars(d, x, y, w, h, heights, colors):
    n = len(heights)
    bw = w // (n * 2)
    for i, ht in enumerate(heights):
        bx = x + i * 2 * bw + bw // 2
        bh = int(h * ht)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=colors[i % len(colors)])


def scene_budget(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    _bars(d, x + 8, y + 8, w - 16, h - 20, (0.35, 0.5, 0.45, 0.7, 0.95), [NAVY, GOLD, TEAL, NAVY, GOLD])
    d.line([(x + 4, y + h - 8), (x + w - 4, y + h - 8)], fill=INK, width=2)


def scene_migration(d, x, y, w, h):
    _sky_bands(d, x, y, w, h, [(188, 216, 232), (220, 232, 238)])
    # big down arrow
    ax = x + w // 2
    d.polygon([(ax - 8, y + 6), (ax + 8, y + 6), (ax + 8, y + int(h * 0.55)), (ax + 18, y + int(h * 0.55)),
               (ax, y + h - 6), (ax - 18, y + int(h * 0.55)), (ax - 8, y + int(h * 0.55))], fill=GOLD)
    # plane silhouette
    px, py = x + int(w * 0.68), y + int(h * 0.18)
    d.polygon([(px, py), (px + 22, py + 6), (px, py + 12)], fill=NAVY)
    d.polygon([(px + 6, py + 2), (px + 14, py - 6), (px + 18, py + 4)], fill=NAVY)


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    # pediment + columns
    d.polygon([(x + int(w * 0.12), y + int(h * 0.28)), (x + w // 2, y + int(h * 0.08)), (x + int(w * 0.88), y + int(h * 0.28))], fill=NAVY)
    for cx in (0.20, 0.50, 0.80):
        cxx = x + int(w * cx)
        d.rectangle([cxx - 6, y + int(h * 0.30), cxx + 6, y + int(h * 0.82)], fill=(255, 255, 255), outline=NAVY)
    d.rectangle([x + int(w * 0.10), y + int(h * 0.82), x + int(w * 0.90), y + int(h * 0.88)], fill=NAVY)
    # gavel
    gx, gy = x + int(w * 0.62), y + int(h * 0.55)
    d.rectangle([gx, gy, gx + 26, gy + 9], fill=(120, 72, 30))
    d.line([(gx + 13, gy + 9), (gx + 24, gy + 26)], fill=(120, 72, 30), width=4)


def scene_voter(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    bx, by, bw, bh = x + int(w * 0.30), y + int(h * 0.30), int(w * 0.40), int(h * 0.50)
    d.rectangle([bx, by, bx + bw, by + bh], fill=TEAL)
    d.rectangle([bx, by, bx + bw, by + int(h * 0.08)], fill=GOLD)
    # big check
    d.line([(bx + 6, by + int(bh * 0.55)), (bx + int(bw * 0.42), by + bh - 6)], fill=(255, 255, 255), width=4)
    d.line([(bx + int(bw * 0.42), by + bh - 6), (bx + bw - 6, by + 8)], fill=(255, 255, 255), width=4)


def scene_school(d, x, y, w, h):
    _sky_bands(d, x, y, w, h, [(188, 216, 232), (220, 232, 238)])
    d.ellipse([x + int(w * 0.78), y + 4, x + int(w * 0.78) + 18, y + 22], fill=(255, 205, 80))
    bx, by, bw, bh = x + int(w * 0.22), y + int(h * 0.34), int(w * 0.56), int(h * 0.58)
    d.polygon([(bx - 6, by), (bx + bw // 2, by - int(h * 0.20)), (bx + bw + 6, by)], fill=RED)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255), outline=NAVY)
    for wx in (0.18, 0.55):
        d.rectangle([bx + int(bw * wx), by + int(bh * 0.18), bx + int(bw * wx) + 12, by + int(bh * 0.18) + 12], fill=(120, 180, 210))
    d.rectangle([bx + int(bw * 0.42), by + int(bh * 0.55), bx + int(bw * 0.58), by + bh], fill=NAVY)


def scene_wedding(d, x, y, w, h):
    _sky_bands(d, x, y, w, h, [(240, 225, 235), (250, 240, 240)])
    # two gold rings
    cx, cy, r = x + w // 2, y + int(h * 0.42), int(h * 0.26)
    d.ellipse([cx - r - 10, cy - r, cx - r + 2 * r - 10, cy + r], outline=GOLD_D, width=4)
    d.ellipse([cx - r + 12, cy - r, cx - r + 2 * r + 12, cy + r], outline=GOLD_D, width=4)
    # flowers
    rnd = random.Random(5)
    for _ in range(12):
        fx = x + rnd.randint(6, w - 6)
        fy = y + int(h * 0.72) + rnd.randint(0, int(h * 0.2))
        d.ellipse([fx, fy, fx + 5, fy + 5], fill=rnd.choice([(220, 120, 150), (255, 255, 255), (201, 162, 39)]))


def scene_election(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    _bars(d, x + 8, y + 6, w - 16, h - 18, (0.4, 0.55, 0.95), [TEAL, NAVY, GOLD])
    rnd = random.Random(3)
    for _ in range(10):
        cx = x + rnd.randint(4, w - 4)
        cy = y + rnd.randint(2, int(h * 0.4))
        d.rectangle([cx, cy, cx + 4, cy + 3], fill=rnd.choice([(201, 162, 39), (31, 111, 111), (163, 22, 33)]))


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 40))
    pts = []
    n = 9
    for i in range(n + 1):
        px = x + i * w // n
        py = y + h // 2 + (0 if i in (0, n) else (-1 if i % 2 else 1) * (h // 5 if i % 3 else h // 3))
        pts.append((px, py))
    d.line(pts, fill=(255, 80, 60), width=3, joint="curve")
    # cracked ground
    gy = y + int(h * 0.78)
    d.line([(x + 4, gy), (x + int(w * 0.3), gy - 6), (x + int(w * 0.55), gy + 4), (x + w - 4, gy - 4)], fill=(200, 200, 200), width=2)


def scene_hostage(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    # storefront + striped awning
    sx, sy, sw, sh = x + int(w * 0.12), y + int(h * 0.18), int(w * 0.76), int(h * 0.55)
    for i in range(6):
        d.rectangle([sx + i * sw // 6, sy, sx + (i + 1) * sw // 6, sy + int(h * 0.14)],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([sx, sy + int(h * 0.14), sx + sw, sy + sh], fill=(180, 200, 215), outline=NAVY)
    d.line([(sx + sw // 2, sy + int(h * 0.14)), (sx + sw // 2, sy + sh)], fill=NAVY, width=2)
    # police tape
    ty = y + int(h * 0.80)
    d.rectangle([x, ty, x + w, ty + 10], fill=(255, 205, 0))
    for i in range(0, w, 16):
        d.polygon([(x + i, ty + 10), (x + i + 8, ty), (x + i + 16, ty), (x + i + 8, ty + 10)], fill=INK)


def scene_markets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    # candlesticks
    data = [(0.30, 0.55, 1), (0.45, 0.70, 1), (0.60, 0.50, 0), (0.72, 0.85, 1), (0.85, 0.95, 1)]
    for fx, fy, up in data:
        cx = x + int(w * fx)
        top = y + int(h * (1 - fy))
        d.line([(cx, y + int(h * 0.15)), (cx, y + int(h * 0.90))], fill=GREY, width=1)
        col = (40, 140, 70) if up else (180, 40, 40)
        d.rectangle([cx - 5, top, cx + 5, top + int(h * 0.28)], fill=col)
    # up arrow
    d.line([(x + 8, y + h - 12), (x + w - 8, y + 8)], fill=(40, 140, 70), width=3)
    d.polygon([(x + w - 8, y + 8), (x + w - 22, y + 8), (x + w - 8, y + 22)], fill=(40, 140, 70))


SCENES = {
    "gulf": scene_gulf, "drones": scene_drones, "taiwan": scene_taiwan,
    "budget": scene_budget, "migration": scene_migration, "court": scene_court,
    "voter": scene_voter, "school": scene_school, "wedding": scene_wedding,
    "election": scene_election, "quake": scene_quake, "hostage": scene_hostage,
    "markets": scene_markets,
}

BADGE_BG = {"CLAIM": RED, "REPORTED": TEAL, "OFFICIAL": NAVY}

# --- world map (schematic, pixel polygons inside the map box) --------------
MAP_BOX = (8, 726, 380, 898)  # x0, y0, x1, y1


def _map_xy(lon, lat):
    x0, y0, x1, y1 = MAP_BOX
    return (x0 + (lon + 180.0) / 360.0 * (x1 - x0),
            y0 + (78.0 - lat) / 136.0 * (y1 - y0))


LAND_POLYS = [
    # North America
    [(30, 736), (70, 732), (105, 738), (110, 752), (100, 762), (88, 770), (78, 778),
     (66, 786), (58, 792), (50, 788), (44, 776), (36, 764), (28, 752), (24, 742)],
    # Greenland
    [(108, 732), (122, 730), (126, 738), (114, 742)],
    # South America
    [(86, 800), (104, 798), (118, 806), (124, 820), (120, 838), (110, 858),
     (100, 874), (90, 862), (84, 842), (80, 822), (82, 808)],
    # Africa
    [(180, 772), (205, 766), (228, 772), (236, 786), (232, 806), (224, 826),
     (214, 846), (202, 858), (190, 848), (182, 828), (176, 806), (174, 786)],
    # Europe
    [(182, 742), (200, 734), (222, 736), (230, 744), (224, 754), (210, 760), (196, 758), (184, 752)],
    # Asia
    [(228, 738), (260, 732), (300, 734), (340, 738), (362, 748), (358, 762),
     (340, 772), (320, 778), (300, 786), (280, 790), (262, 786), (246, 776), (234, 762), (228, 750)],
    # Australia
    [(300, 830), (322, 826), (344, 830), (348, 842), (336, 852), (314, 852), (300, 842)],
    # SE Asia islands
    [(288, 800), (296, 796), (302, 802), (294, 806)],
    [(308, 806), (316, 802), (320, 808), (312, 812)],
]

# small nudges (dx, dy) for clustered pins so numbers stay readable
PIN_NUDGE = {20: (-4, -6), 1: (6, 2)}


def draw_map(d):
    x0, y0, x1, y1 = MAP_BOX
    d.rectangle([x0, y0, x1, y1], fill=OCEAN)
    for poly in LAND_POLYS:
        d.polygon(poly, fill=LAND)
    f_num = F(SANS_B, 9)
    for num, lon, lat in stories.PINS:
        px, py = _map_xy(lon, lat)
        dx, dy = PIN_NUDGE.get(num, (0, 0))
        px, py = px + dx, py + dy
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        label = str(num)
        tw = f_num.getlength(label)
        d.text((px - tw / 2, py - 6), label, font=f_num, fill=(255, 255, 255))


# --- page ------------------------------------------------------------------


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead 0..56 ----
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.rectangle([0, 56, W, 58], fill=GOLD)
    d.text((12, 9), stories.TITLE, font=F(SERIF_B, 32), fill=(255, 255, 255))
    d.text((W - 12 - text_w(d, stories.DATE_LINE, F(SANS_B, 13)), 10),
           stories.DATE_LINE, font=F(SANS_B, 13), fill=GOLD)
    sub = "50 STORIES \u2022 6 REGIONS \u2022 ONE DAY"
    d.text((W - 12 - text_w(d, sub, F(SANS, 10)), 32), sub, font=F(SANS, 10), fill=(220, 220, 220))

    # ---- region strip 58..80 ----
    parts = "  \u2022  ".join("%s %d" % (name, n) for name, n in stories.REGION_COUNTS)
    region_line = parts + "  =  50 STORIES"
    f_reg = F(SANS_B, 12)
    d.text(((W - text_w(d, region_line, f_reg)) / 2, 62), region_line, font=f_reg, fill=NAVY)

    # ---- stat strip 80..116 ----
    d.rectangle([0, 80, W, 116], fill=CARD)
    d.line([(0, 80), (W, 80)], fill=BORDER, width=1)
    d.line([(0, 116), (W, 116)], fill=BORDER, width=1)
    cell_w = W / len(stories.STATS)
    for i, (big, label) in enumerate(stories.STATS):
        cx = i * cell_w + cell_w / 2
        f_big = F(SERIF_B, 19)
        d.text((cx - text_w(d, big, f_big) / 2, 83), big, font=f_big, fill=NAVY)
        f_lab = F(SANS_B, 7)
        d.text((cx - text_w(d, label, f_lab) / 2, 104), label, font=f_lab, fill=GREY)
        if i:
            d.line([(i * cell_w, 86), (i * cell_w, 110)], fill=BORDER, width=1)

    # ---- 3 lead cards 116..380 ----
    lead_y, lead_h, lead_w = 116, 264, 328
    for i, lead in enumerate(stories.LEADS):
        x = 8 + i * (lead_w + 12)
        d.rectangle([x, lead_y, x + lead_w, lead_y + lead_h], fill=CARD, outline=BORDER, width=1)
        SCENES[lead["scene"]](d, x + 1, lead_y + 1, lead_w - 2, 84)
        # number tag on the scene
        f_num = F(SANS_B, 13)
        d.ellipse([x + 8, lead_y + 8, x + 30, lead_y + 30], fill=RED)
        lab = str(lead["num"])
        d.text((x + 19 - text_w(d, lab, f_num) / 2, lead_y + 11), lab, font=f_num, fill=(255, 255, 255))
        # badge + kicker
        by = lead_y + 92
        bw = chip(d, x + 8, by, lead["badge"], BADGE_BG[lead["badge"]], (255, 255, 255), F(SANS_B, 9))
        d.text((x + 8 + bw + 6, by + 2), lead["kicker"], font=F(SANS_B, 9), fill=GOLD_D)
        # title
        ty = by + 20
        draw_wrapped(d, x + 8, ty, lead["title"], F(SANS_B, 13), INK, lead_w - 16, 16, max_lines=2)
        # body bullets (guarded: never draw past the source line)
        yy = ty + 36
        body_bottom = lead_y + lead_h - 16
        for para in lead["body"]:
            lines = wrap(para, F(SANS, 9), lead_w - 28)
            room = int((body_bottom - yy) / 11.5)
            if room <= 0:
                break
            if len(lines) > room:
                lines = lines[:room]
                while F(SANS, 9).getlength(lines[-1] + "…") > lead_w - 28 and len(lines[-1]) > 1:
                    lines[-1] = lines[-1][:-1]
                lines[-1] = lines[-1].rstrip() + "…"
            for i, ln in enumerate(lines):
                d.text((x + 20, yy + i * 11.5), ln, font=F(SANS, 9), fill=INK)
            d.text((x + 8, yy), "\u2022", font=F(SANS_B, 9), fill=GOLD_D)
            yy += len(lines) * 11.5 + 3
        # source
        d.text((x + 8, lead_y + lead_h - 13), "Source: " + lead["source"],
               font=F(SERIF_I, 8), fill=GREY)

    # ---- 10 small cards, 2 rows x 5 ----
    card_w, card_h = 195, 128
    for idx, (num, region, title, body, scene_key) in enumerate(stories.CARDS):
        row, col = divmod(idx, 5)
        x = 8 + col * (card_w + 8)
        y = 384 + row * (card_h + 4)
        d.rectangle([x, y, x + card_w, y + card_h], fill=CARD, outline=BORDER, width=1)
        SCENES[scene_key](d, x + 1, y + 1, card_w - 2, 50)
        d.text((x + 8, y + 54), "%d \u2022 %s" % (num, region), font=F(SANS_B, 8), fill=GOLD_D)
        draw_wrapped(d, x + 8, y + 66, title, F(SANS_B, 10), INK, card_w - 16, 12, max_lines=2)
        draw_wrapped(d, x + 8, y + 92, body, F(SANS, 8.5), INK, card_w - 16, 10.5, max_lines=3)

    # ---- UTC timeline 648..700 ----
    d.text((8, 652), "THE DAY IN UTC", font=F(SANS_B, 11), fill=NAVY)
    d.line([(8, 704), (W - 8, 704)], fill=BORDER, width=1)
    tl_y = 676
    d.line([(140, tl_y), (W - 24, tl_y)], fill=NAVY, width=2)
    n_tl = len(stories.TIMELINE)
    for i, (t, label) in enumerate(stories.TIMELINE):
        cx = 140 + (i + 0.5) * (W - 24 - 140) / n_tl
        d.ellipse([cx - 5, tl_y - 5, cx + 5, tl_y + 5], fill=RED, outline=(255, 255, 255), width=1)
        f_t = F(SANS_B, 10)
        d.text((cx - text_w(d, t, f_t) / 2, tl_y - 20), t, font=f_t, fill=NAVY)
        draw_wrapped(d, cx - 82, tl_y + 9, label, F(SANS, 8.5), INK, 164, 10.5, max_lines=2)

    # ---- map + IN BRIEF 704..904 ----
    d.text((8, 706), "WORLD MAP \u2014 13 NUMBERED PINS", font=F(SANS_B, 11), fill=NAVY)
    d.text((388, 706), "IN BRIEF \u2014 37 MORE STORIES", font=F(SANS_B, 11), fill=NAVY)
    draw_map(d)
    brief_x, brief_y = 388, 726
    col_w = 204
    f_b = F(SANS, 8)
    f_bn = F(SANS_B, 8)
    for ci in range(3):
        col_items = stories.BRIEF[ci * 13:(ci + 1) * 13] if ci < 2 else stories.BRIEF[26:]
        cx = brief_x + ci * (col_w + 8)
        yy = brief_y
        for num, region, text in col_items:
            num_s = "%d." % num
            nw = f_bn.getlength(num_s) + 4
            d.text((cx, yy), num_s, font=f_bn, fill=GOLD_D)
            n = draw_wrapped(d, cx + nw, yy, text, f_b, INK, col_w - nw, 11, max_lines=2)
            yy += n * 11
            if yy > brief_y + 13 * 11:
                break

    # ---- footer 908..1024 ----
    d.line([(8, 908), (W - 8, 908)], fill=GOLD, width=2)
    fy = 914
    d.text((8, fy), "DATE CHECK", font=F(SANS_B, 10), fill=RED)
    n = draw_wrapped(d, 8, fy + 14, stories.DATE_CHECK, F(SANS, 9), INK, W - 16, 11.5)
    fy = fy + 14 + n * 11.5 + 4
    d.text((8, fy), "HOW SURE", font=F(SANS_B, 10), fill=RED)
    n = draw_wrapped(d, 8, fy + 14, stories.HOW_SURE, F(SANS, 9), INK, W - 16, 11.5)
    fy = fy + 14 + n * 11.5 + 4
    draw_wrapped(d, 8, fy, stories.SOURCES, F(SERIF_I, 8.5), GREY, W - 16, 11)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
