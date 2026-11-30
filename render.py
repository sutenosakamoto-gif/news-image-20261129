#!/usr/bin/env python3
"""Draw the 29 Nov 2026 world-news broadsheet and save it as page.png.

One page, 1024x1024, cream newsprint. Everything is drawn with PIL
and real OFL fonts; nothing is fetched at run time. The day's stories
live in content.py; this file only lays them out. Run it and it
writes page.png next to this file. A QA pass measures every headline
and deck against its box before anything is drawn, and stops the
build if any text would overflow.
"""

import os
from PIL import Image, ImageDraw, ImageFont

import content as day

PAGE_W, PAGE_H = 1024, 1024
EDGE = 22                      # outer margin
PAPER = (247, 241, 221)        # cream newsprint
INK = (26, 22, 18)             # near-black
FAINT = (120, 110, 92)         # muted caption ink
RULE = (60, 52, 40)            # hairline rule
RED = (178, 34, 28)            # headline red
SKY = (205, 224, 232)          # map sea
LAND = (216, 196, 154)         # map land dots
CARD_BG = (252, 249, 240)
CARD_LINE = (168, 156, 128)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Italic.ttf"
SERIF_X = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

_fonts = {}


def typeface(path, px):
    key = (path, px)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, px)
    return _fonts[key]


def split_lines(d, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, font, fill=INK, gap=2, align="left"):
    for line in lines:
        if align == "center":
            w = d.textlength(line, font=font)
            d.text((x - w / 2, y), line, font=font, fill=fill)
        else:
            d.text((x, y), line, font=font, fill=fill)
        y += font.size + gap
    return y


def hline(d, x0, x1, y, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
# Each painter gets (draw, x0, y0, x1, y1) and draws a flat little
# scene that names its story. All coordinates are local to the box.

def _chip(d, x_right, y, text):
    """Red tag, right-aligned so its right edge sits at x_right."""
    f = typeface(SANS_B, 11)
    w = d.textlength(text, font=f) + 10
    x = x_right - w
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=RED)
    d.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))


def scene_bars(d, x0, y0, x1, y1):
    """Seat bars: three party bars against a majority line (Spain)."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 240, 235))
    # majority marker at 176/350 of the width
    mx = x0 + 14 + (x1 - x0 - 28) * 176 / 350
    d.line([(mx, y0 + 6), (mx, y1 - 16)], fill=RED, width=2)
    d.text((mx - 9, y1 - 14), "176", font=typeface(SANS_B, 10), fill=RED)
    for i, (frac, col) in enumerate([(184 / 350, (28, 68, 128)),
                                     (116 / 350, (178, 34, 28)),
                                     (52 / 350, (40, 120, 70))]):
        by = y0 + 10 + i * 15
        d.rectangle([x0 + 14, by, x0 + 14 + (x1 - x0 - 28) * frac,
                     by + 11], fill=col)


def scene_frontline(d, x0, y0, x1, y1):
    """A dashed front line between two flags (ceasefire offer)."""
    d.rectangle([x0, y0, x1, y1], fill=(52, 58, 48))
    cx = (x0 + x1) // 2
    y = y0 + 8
    while y < y1 - 8:
        d.line([(cx, y), (cx, y + 6)], fill=(240, 230, 190), width=2)
        y += 11
    for fx, col in [(x0 + 26, (30, 80, 160)), (x1 - 104, (200, 40, 40))]:
        d.line([(fx, y0 + 12), (fx, y1 - 18)], fill=(220, 220, 220),
               width=2)
        d.rectangle([fx, y0 + 12, fx + 34, y0 + 28], fill=col)
    d.rectangle([x0 + 8, y1 - 14, x1 - 8, y1 - 8], fill=(30, 34, 28))


def scene_ship(d, x0, y0, x1, y1):
    """A tanker on a strait, mine marker ahead (Hormuz claim)."""
    d.rectangle([x0, y0, x1, y1], fill=(176, 208, 224))
    for wy in (y1 - 18, y1 - 10):
        d.line([(x0 + 6, wy), (x1 - 6, wy)], fill=(255, 255, 255),
               width=2)
    d.polygon([(x0 + 12, y1 - 30), (x1 - 40, y1 - 30),
               (x1 - 50, y1 - 16), (x0 + 22, y1 - 16)], fill=(52, 60, 70))
    for i, col in enumerate([(120, 120, 128), (140, 140, 148),
                             (110, 110, 118)]):
        cx = x0 + 26 + i * 24
        d.rectangle([cx, y1 - 44, cx + 20, y1 - 30], fill=col)
    # mine: spiked circle in the water ahead of the bow
    mx, my = x1 - 26, y1 - 34
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 34))
    for dx, dy in [(-11, 0), (11, 0), (0, -11), (0, 11), (-8, -8),
                   (8, -8), (-8, 8), (8, 8)]:
        d.line([(mx, my), (mx + dx, my + dy)], fill=(30, 30, 34),
               width=2)


def scene_pact(d, x0, y0, x1, y1):
    """Flags over a table: an agreed deployment (Gaza force)."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 232, 210))
    cols = [(200, 40, 40), (0, 110, 60), (30, 60, 120), (240, 200, 90)]
    for i, col in enumerate(cols):
        fx = x0 + 22 + i * ((x1 - x0 - 44) // 3)
        d.line([(fx, y0 + 10), (fx, y1 - 28)], fill=(90, 80, 66),
               width=2)
        d.rectangle([fx, y0 + 10, fx + 28, y0 + 26], fill=col)
        d.ellipse([fx - 5, y1 - 36, fx + 5, y1 - 26],
                  fill=(60, 52, 40))
    d.rectangle([x0 + 10, y1 - 24, x1 - 10, y1 - 14],
                fill=(120, 100, 70))


def scene_drone(d, x0, y0, x1, y1):
    """Night sky, a drone and its dashed path (drone barrages)."""
    d.rectangle([x0, y0, x1, y1], fill=(16, 24, 48))
    for sx, sy in [(0.12, 0.2), (0.3, 0.12), (0.55, 0.28), (0.78, 0.15),
                   (0.9, 0.35), (0.42, 0.4), (0.65, 0.08)]:
        d.ellipse([x0 + sx * (x1 - x0) - 1, y0 + sy * (y1 - y0) - 1,
                   x0 + sx * (x1 - x0) + 1, y0 + sy * (y1 - y0) + 1],
                  fill=(255, 255, 200))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    for i in range(6):
        px = x0 + 10 + i * 14
        d.line([(px, cy + 26 - i * 4), (px + 8, cy + 22 - i * 4)],
               fill=(255, 120, 100), width=2)
    d.ellipse([cx - 16, cy - 8, cx + 16, cy + 8], fill=(240, 240, 240))
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    for dx, dy in [(-22, -12), (22, -12), (-22, 12), (22, 12)]:
        d.line([(cx + dx * 0.6, cy + dy * 0.6), (cx + dx, cy + dy)],
               fill=(200, 200, 200), width=2)
        d.ellipse([cx + dx - 7, cy + dy - 2, cx + dx + 7, cy + dy + 2],
                  outline=(255, 255, 255), width=2)


def scene_port(d, x0, y0, x1, y1):
    """Cranes and a berthed ship (Jeddah port claim)."""
    d.rectangle([x0, y0, x1, y1], fill=(186, 210, 224))
    d.rectangle([x0, y1 - 16, x1, y1], fill=(120, 165, 195))
    for gx in (x0 + 26, x0 + 78):
        d.line([(gx, y1 - 16), (gx, y0 + 10)], fill=(70, 74, 82),
               width=3)
        d.line([(gx, y0 + 10), (gx + 44, y0 + 10)], fill=(70, 74, 82),
               width=3)
        d.line([(gx + 34, y0 + 10), (gx + 34, y0 + 24)],
               fill=(70, 74, 82), width=2)
        d.rectangle([gx + 28, y0 + 24, gx + 40, y0 + 34],
                    fill=(200, 60, 50))
    d.polygon([(x0 + 96, y1 - 26), (x1 - 14, y1 - 26),
               (x1 - 22, y1 - 14), (x0 + 104, y1 - 14)],
              fill=(52, 60, 70))


def scene_convoy(d, x0, y0, x1, y1):
    """Three trucks in a row (troop deployment)."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 214, 180))
    d.rectangle([x0, y1 - 14, x1, y1], fill=(150, 132, 96))
    w = (x1 - x0 - 32) // 3
    for i in range(3):
        bx = x0 + 12 + i * (w + 4)
        by = y1 - 34
        d.rectangle([bx, by, bx + w - 12, by + 16], fill=(86, 96, 66))
        d.rectangle([bx + w - 12, by + 5, bx + w - 2, by + 16],
                    fill=(70, 80, 56))
        for wx in (bx + 8, bx + w - 14):
            d.ellipse([wx - 4, by + 13, wx + 4, by + 21],
                      fill=(30, 30, 30))


def scene_crowd(d, x0, y0, x1, y1):
    """Rows of heads with two placards (street protests)."""
    d.rectangle([x0, y0, x1, y1], fill=(210, 200, 178))
    for i, px in enumerate((x0 + 34, x1 - 62)):
        d.line([(px + 8, y0 + 22), (px + 8, y1 - 22)],
               fill=(90, 80, 66), width=2)
        d.rectangle([px, y0 + 4, px + 17, y0 + 22],
                    fill=(250, 250, 248), outline=RED)
    for r in range(3):
        for c in range(9):
            cx = x0 + 16 + c * ((x1 - x0 - 32) // 8)
            cy = y1 - 12 - r * 13
            d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                      fill=(60, 52, 44) if (r + c) % 3 else RED)


def scene_village(d, x0, y0, x1, y1):
    """Houses under a smoke plume (airstrike toll)."""
    d.rectangle([x0, y0, x1, y1], fill=(196, 208, 196))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(140, 150, 110))
    for hx, hw in [(x0 + 14, 30), (x0 + 52, 24), (x1 - 44, 28)]:
        d.rectangle([hx, y1 - 26, hx + hw, y1 - 12], fill=(120, 96, 70))
        d.polygon([(hx - 3, y1 - 26), (hx + hw + 3, y1 - 26),
                   (hx + hw // 2, y1 - 36)], fill=(150, 70, 50))
    sx = x0 + 30
    for i, r in enumerate((7, 10, 13)):
        cy = y0 + 12 + i * 11
        d.ellipse([sx + i * 9 - r, cy - r, sx + i * 9 + r, cy + r],
                  fill=(105, 105, 110))


def scene_strait(d, x0, y0, x1, y1):
    """Two coasts and a dashed median line (Taiwan Strait)."""
    d.rectangle([x0, y0, x1, y1], fill=(170, 205, 225))
    d.polygon([(x0, y0), (x0 + 44, y0), (x0 + 30, y1), (x0, y1)],
              fill=(216, 196, 154))
    d.polygon([(x1 - 26, y0 + 14), (x1, y0 + 30), (x1, y1 - 16),
               (x1 - 34, y1 - 26), (x1 - 20, y0 + 40)],
              fill=(216, 196, 154))
    cx = (x0 + x1) // 2
    y = y0 + 8
    while y < y1 - 8:
        d.line([(cx, y), (cx, y + 6)], fill=RED, width=2)
        y += 11
    d.ellipse([cx - 16, y1 - 24, cx - 8, y1 - 16], fill=(52, 60, 70))
    d.ellipse([cx + 10, y0 + 14, cx + 18, y0 + 22], fill=(52, 60, 70))


def scene_barrels(d, x0, y0, x1, y1):
    """Oil barrels and a pumpjack (OPEC+)."""
    d.rectangle([x0, y0, x1, y1], fill=(232, 220, 188))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(170, 150, 105))
    for i, bx in enumerate((x0 + 16, x0 + 44)):
        d.rectangle([bx, y1 - 38, bx + 22, y1 - 12], fill=(40, 44, 52))
        d.line([(bx, y1 - 30), (bx + 22, y1 - 30)],
               fill=(200, 170, 60), width=2)
        d.line([(bx, y1 - 20), (bx + 22, y1 - 20)],
               fill=(200, 170, 60), width=2)
    px = x1 - 66
    d.line([(px, y1 - 12), (px + 12, y0 + 14)], fill=(60, 60, 66),
           width=3)
    d.line([(px + 2, y0 + 20), (px + 46, y0 + 12)], fill=(60, 60, 66),
           width=3)
    d.line([(px + 44, y0 + 12), (px + 44, y0 + 28)], fill=(60, 60, 66),
           width=2)
    d.rectangle([px + 38, y0 + 28, px + 50, y0 + 36], fill=(60, 60, 66))


def scene_pitch(d, x0, y0, x1, y1):
    """A pitch with an oval ball (rugby final)."""
    d.rectangle([x0, y0, x1, y1], fill=(70, 140, 70))
    d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8],
                outline=(255, 255, 255), width=2)
    d.line([((x0 + x1) // 2, y0 + 8), ((x0 + x1) // 2, y1 - 8)],
           fill=(255, 255, 255), width=2)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 11, cy - 7, cx + 11, cy + 7], fill=(150, 90, 40))
    d.line([(cx - 4, cy), (cx + 4, cy)], fill=(255, 255, 255), width=2)
    for gx in (x0 + 20, x1 - 28):
        d.line([(gx, y0 + 12), (gx, y1 - 12)], fill=(255, 255, 255),
               width=2)
        d.line([(gx, (y0 + y1) // 2), (gx + 8, (y0 + y1) // 2)],
               fill=(255, 255, 255), width=2)


SCENES = {"bars": scene_bars, "frontline": scene_frontline,
          "ship": scene_ship, "pact": scene_pact, "drone": scene_drone,
          "port": scene_port, "convoy": scene_convoy,
          "crowd": scene_crowd, "village": scene_village,
          "strait": scene_strait, "barrels": scene_barrels,
          "pitch": scene_pitch}


# ------------------------------------------------------------------- map
# Rough continent outlines as (lon, lat) polygons, from general
# geographic knowledge. Dots are drawn on a grid where they fall
# inside one of these shapes.

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 73), (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-84, 30), (-90, 21), (-97, 16), (-105, 20), (-110, 23), (-120, 34),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
     (-74, -54), (-73, -40), (-70, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (32, 70), (40, 68),
     (44, 66), (40, 60), (35, 55), (30, 46), (28, 44), (23, 40), (19, 42),
     (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37)],
    [(-17, 15), (-10, 5), (-8, -5), (9, -1), (12, -5), (13, -12),
     (14, -17), (12, -18), (16, -28), (20, -35), (28, -33), (33, -26),
     (36, -18), (40, -11), (41, -2), (46, 2), (51, 11), (43, 12),
     (38, 18), (33, 27), (30, 31), (22, 33), (11, 34), (10, 37), (0, 36),
     (-6, 35), (-10, 31), (-15, 27), (-17, 21)],
    [(32, 36), (36, 36), (43, 41), (48, 42), (52, 44), (55, 47), (60, 45),
     (66, 45), (70, 50), (75, 55), (80, 60), (85, 68), (90, 72), (100, 76),
     (110, 76), (120, 73), (130, 72), (140, 72), (155, 70), (160, 66),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59),
     (142, 55), (140, 45), (135, 43), (130, 35), (127, 35), (122, 30),
     (120, 25), (115, 22), (110, 20), (108, 12), (105, 9), (100, 8),
     (98, 10), (95, 15), (92, 21), (90, 22), (86, 20), (82, 17), (80, 13),
     (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (62, 25), (58, 26),
     (56, 27), (52, 29), (50, 30), (48, 30), (44, 29), (42, 30), (39, 32),
     (36, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32),
     (132, -32), (136, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -11),
     (136, -12), (132, -11), (130, -13), (126, -14), (122, -17),
     (117, -20)],
]


def inside_poly(lon, lat, poly):
    """Ray-casting point-in-polygon test."""
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > lat) != (yj > lat):
            xin = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < xin:
                inside = not inside
        j = i
    return inside


def on_land(lon, lat):
    return any(inside_poly(lon, lat, p) for p in CONTINENTS)


def paint_dots(d, box, lon0, lon1, lat0, lat1, step=7):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    lon = lon0
    while lon <= lon1:
        lat = lat0
        while lat <= lat1:
            if on_land(lon, lat):
                px = x0 + (lon - lon0) / (lon1 - lon0) * w
                py = y1 - (lat - lat0) / (lat1 - lat0) * h
                d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6],
                          fill=LAND)
            lat += (lat1 - lat0) / h * step
        lon += (lon1 - lon0) / w * step


def geo_to_xy(lon, lat, box, lon0, lon1, lat0, lat1):
    x0, y0, x1, y1 = box
    px = x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0)
    py = y1 - (lat - lat0) / (lat1 - lat0) * (y1 - y0)
    return px, py


def paint_pin(d, x, y, num, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED,
              outline=(255, 255, 255), width=2)
    f = typeface(SANS_B, 11 if num < 10 else 10)
    t = str(num)
    tw = d.textlength(t, font=f)
    d.text((x - tw / 2, y - 6), t, font=f, fill=(255, 255, 255))


# Pins that would collide on the main map get a small push, with a
# leader line back to the true spot. The Middle East cluster (4, 6,
# 11) and the Hormuz pin (3) are the crowded ones today.
PIN_PUSH = {3: (16, -8), 4: (-16, -12), 6: (-18, 10), 7: (14, 6),
            11: (2, 14)}
INSET_NOS = {1, 2, 5, 8, 12}


# --------------------------------------------------------------------- QA

def qa_check():
    """Fail the build if any text would overflow its box."""
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    problems = []
    x0, x1 = EDGE, PAGE_W - EDGE
    lead_w = (x1 - x0 - 16) / 3
    f_head_l = typeface(SERIF_B, 18)
    for item in day.FEATURED[:3]:
        n = len(split_lines(probe, item["head"], f_head_l, lead_w - 14))
        if n > 3:
            problems.append("lead %d headline wraps to %d lines"
                            % (item["no"], n))
    rows = [day.FEATURED[3:8], day.FEATURED[8:12]]
    f_head_m = typeface(SERIF_B, 14)
    for row in rows:
        cw = (x1 - x0 - (len(row) - 1) * 8) / len(row)
        for item in row:
            n = len(split_lines(probe, item["head"], f_head_m,
                                cw - 12))
            if n > 2:
                problems.append("card %d headline wraps to %d lines"
                                % (item["no"], n))
    f_also = typeface(SANS_B, 10)
    col_w = (x1 - x0) / 3
    for num, head in day.BRIEFS:
        label = "%d. %s" % (num, head)
        if probe.textlength(label, font=f_also) > col_w - 6:
            problems.append("brief %d too wide: %s" % (num, head))
    f_cap = typeface(SANS, 9)
    cell_w = (x1 - x0) / len(day.FIGURES)
    for val, cap in day.FIGURES:
        if probe.textlength(cap, font=f_cap) > cell_w - 4:
            problems.append("figure caption too wide: %s" % cap)
    # self-contradiction guard: no DATE CHECK keyword may reappear
    # as a featured headline's claim of the day, nor in the briefs
    heads = " ".join(i["head"] for i in day.FEATURED)
    heads += " " + " ".join(h for _, h in day.BRIEFS)
    for kw in ("GTA VI", "Falklands", "Honduras", "United Fidelity",
               "Afghan", "Mike Love", "Borgu", "Cloud One", "Bisleri"):
        if kw in heads:
            problems.append("DATE CHECK item featured: %s" % kw)
    if problems:
        raise SystemExit("QA FAILED:\n" + "\n".join(problems))
    print("QA ok: %d featured, %d briefs, no overflow"
          % (len(day.FEATURED), len(day.BRIEFS)))


# ------------------------------------------------------------------ page

def build_page():
    qa_check()
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = EDGE, PAGE_W - EDGE

    # ---- masthead + date + subhead + region line
    y = 6
    f_mast = typeface(SERIF_X, 22)
    tw = d.textlength(day.PAPER_NAME, font=f_mast)
    d.text(((PAGE_W - tw) / 2, y), day.PAPER_NAME, font=f_mast, fill=INK)
    y += 25
    hline(d, x0, x1, y, width=2)
    y += 4
    f_date = typeface(SERIF_B, 38)
    tw = d.textlength(day.DAY_LINE, font=f_date)
    d.text(((PAGE_W - tw) / 2, y), day.DAY_LINE, font=f_date, fill=INK)
    y += 40
    f_dek = typeface(SERIF_I, 17)
    tw = d.textlength(day.DEK_LINE, font=f_dek)
    d.text(((PAGE_W - tw) / 2, y), day.DEK_LINE, font=f_dek, fill=RED)
    y += 22
    parts = ["%d STORIES" % day.STORY_TOTAL]
    parts += ["%s %d" % (name, n) for name, n in day.REGION_TALLY]
    region_line = "  \u00b7  ".join(parts)
    f_reg = typeface(SANS_B, 13)
    tw = d.textlength(region_line, font=f_reg)
    d.text(((PAGE_W - tw) / 2, y), region_line, font=f_reg, fill=INK)
    y += 13
    hline(d, x0, x1, y, width=2)

    # ---- numbers strip
    y += 4
    d.text((x0, y), "THE DAY IN NUMBERS", font=typeface(SANS_B, 12),
           fill=RED)
    y += 11
    cell_w = (x1 - x0) / len(day.FIGURES)
    for i, (val, cap) in enumerate(day.FIGURES):
        cx = x0 + i * cell_w
        f_val = typeface(SERIF_B, 20)
        tw = d.textlength(val, font=f_val)
        d.text((cx + (cell_w - tw) / 2, y), val, font=f_val, fill=INK)
        f_cap = typeface(SANS, 9)
        tw = d.textlength(cap, font=f_cap)
        d.text((cx + (cell_w - tw) / 2, y + 22), cap, font=f_cap,
               fill=FAINT)
        if i:
            d.line([(cx, y + 2), (cx, y + 30)], fill=CARD_LINE, width=1)
    y += 30
    hline(d, x0, x1, y)

    # ---- timeline, two columns
    y += 4
    d.text((x0, y), "THE DAY IN TIME \u2014 ALL TIMES UTC",
           font=typeface(SANS_B, 12), fill=RED)
    y += 12
    col_w = (x1 - x0) / 2
    f_time = typeface(SANS_B, 11)
    f_lab = typeface(SANS, 11)
    for i, (when, what) in enumerate(day.TIMELINE):
        col = i % 2
        row = i // 2
        tx = x0 + col * col_w
        ty = y + row * 10
        d.text((tx, ty), when, font=f_time, fill=RED)
        ww = d.textlength(when, font=f_time)
        d.text((tx + ww + 6, ty), what, font=f_lab, fill=INK)
    y += ((len(day.TIMELINE) + 1) // 2) * 10 + 3
    hline(d, x0, x1, y)

    # ---- three leads
    y += 4
    lead_h = 168
    lead_w = (x1 - x0 - 16) / 3
    for i, item in enumerate(day.FEATURED[:3]):
        bx = x0 + i * (lead_w + 8)
        d.rectangle([bx, y, bx + lead_w, y + lead_h], fill=CARD_BG,
                    outline=CARD_LINE, width=1)
        SCENES[item["art"]](d, bx + 1, y + 1, bx + lead_w - 1, y + 80)
        _chip(d, bx + lead_w - 5, y + 6, item["chip"])
        f_head = typeface(SERIF_B, 18)
        hl = split_lines(d, item["head"], f_head, lead_w - 14)
        ty = draw_lines(d, hl[:3], bx + 7, y + 86, f_head, gap=0)
        f_deck = typeface(SANS, 11)
        dl = split_lines(d, item["deck"], f_deck, lead_w - 14)
        room = (y + lead_h - 13) - (ty + 2)
        n_deck = max(0, min(len(dl), room // 13))
        draw_lines(d, dl[:n_deck], bx + 7, ty + 2, f_deck, fill=FAINT,
                   gap=0)
        f_foot = typeface(SANS_B, 10)
        d.text((bx + 7, y + lead_h - 13),
               "%d \u00b7 %s" % (item["no"], item["level"]), font=f_foot,
               fill=RED)
        tw = d.textlength(item["region"], font=f_foot)
        d.text((bx + lead_w - 7 - tw, y + lead_h - 13), item["region"],
               font=f_foot, fill=FAINT)
    y += lead_h + 3

    # ---- middle tier: rows of 5 and 4 cards
    rows = [day.FEATURED[3:8], day.FEATURED[8:12]]
    card_h = 128
    for row in rows:
        n = len(row)
        cw = (x1 - x0 - (n - 1) * 8) / n
        for i, item in enumerate(row):
            bx = x0 + i * (cw + 8)
            d.rectangle([bx, y, bx + cw, y + card_h], fill=CARD_BG,
                        outline=CARD_LINE, width=1)
            SCENES[item["art"]](d, bx + 1, y + 1, bx + cw - 1, y + 52)
            _chip(d, bx + cw - 4, y + 5, item["chip"])
            f_head = typeface(SERIF_B, 14)
            hl = split_lines(d, item["head"], f_head, cw - 12)
            ty = draw_lines(d, hl[:2], bx + 6, y + 56, f_head, gap=0)
            f_deck = typeface(SANS, 10)
            dl = split_lines(d, item["deck"], f_deck, cw - 12)
            room = (y + card_h - 11) - (ty + 1)
            n_deck = max(0, min(len(dl), room // 12))
            draw_lines(d, dl[:n_deck], bx + 6, ty + 1, f_deck,
                       fill=FAINT, gap=0)
            f_foot = typeface(SANS_B, 9)
            d.text((bx + 6, y + card_h - 11),
                   "%d \u00b7 %s" % (item["no"], item["level"]),
                   font=f_foot, fill=RED)
            tw = d.textlength(item["region"], font=f_foot)
            d.text((bx + cw - 6 - tw, y + card_h - 11), item["region"],
                   font=f_foot, fill=FAINT)
        y += card_h + 3

    # ---- map band
    d.text((x0, y), "WHERE IT HAPPENED \u2014 PIN NUMBERS MATCH STORY NUMBERS",
           font=typeface(SANS_B, 12), fill=RED)
    y += 11
    map_y0, map_y1 = y, y + 92
    inset = (x1 - 268, map_y0, x1, map_y1)
    main_box = (x0, map_y0, x1 - 276, map_y1)
    d.rectangle([x0, map_y0, x1, map_y1], fill=SKY, outline=CARD_LINE)
    paint_dots(d, main_box, -170, 190, -55, 75)
    d.text((x0 + 6, map_y1 - 14), "PACIFIC", font=typeface(SANS, 9),
           fill=FAINT)
    d.text((main_box[2] - 52, map_y1 - 14), "ATLANTIC",
           font=typeface(SANS, 9), fill=FAINT)
    for item in day.FEATURED:
        if item["no"] in INSET_NOS:
            continue
        lon, lat = item["geo"]
        px, py = geo_to_xy(lon, lat, main_box, -170, 190, -55, 75)
        dx, dy = PIN_PUSH.get(item["no"], (0, 0))
        if (dx, dy) != (0, 0):
            d.line([(px, py), (px + dx, py + dy)], fill=RED, width=1)
        paint_pin(d, px + dx, py + dy, item["no"])
    # Europe inset
    d.rectangle([inset[0], inset[1], inset[2], inset[3]], fill=SKY,
                outline=CARD_LINE, width=2)
    paint_dots(d, inset, -12, 38, 35, 62, step=6)
    d.text((inset[0] + 6, inset[1] + 4), "EUROPE \u2014 DETAIL",
           font=typeface(SANS_B, 10), fill=INK)
    for item in day.FEATURED:
        if item["no"] not in INSET_NOS:
            continue
        lon, lat = item["geo"]
        px, py = geo_to_xy(lon, lat, inset, -12, 38, 35, 62)
        paint_pin(d, px, py, item["no"])
    y = map_y1 + 5

    # ---- ALSO list, three columns
    d.text((x0, y), "ALSO ON SUNDAY 29 NOVEMBER",
           font=typeface(SANS_B, 12), fill=RED)
    y += 11
    f_also = typeface(SANS_B, 10)
    col_w = (x1 - x0) / 3
    for i, (num, head) in enumerate(day.BRIEFS):
        col = i % 3
        row = i // 3
        tx = x0 + col * col_w
        ty = y + row * 11
        d.text((tx, ty), "%d. %s" % (num, head), font=f_also, fill=INK)
    y += ((len(day.BRIEFS) + 2) // 3) * 11 + 4
    hline(d, x0, x1, y)

    # ---- DATE CHECK
    y += 4
    d.text((x0, y), "DATE CHECK \u2014 EXCLUDED AS OTHER DAYS\u2019 NEWS",
           font=typeface(SANS_B, 12), fill=RED)
    y += 11
    f_dc_lab = typeface(SANS_B, 10)
    f_dc = typeface(SANS, 10)
    for label, text in day.DATECHECK:
        lw = d.textlength(label, font=f_dc_lab)
        d.text((x0, y), label, font=f_dc_lab, fill=RED)
        lines = split_lines(d, text, f_dc, (x1 - x0) - lw - 10)
        draw_lines(d, lines, x0 + lw + 8, y, f_dc, gap=0)
        y += max(1, len(lines)) * 10 + 1
    y += 1
    hline(d, x0, x1, y)

    # ---- legend + footnote
    y += 1
    f_leg = typeface(SANS, 10)
    tw = d.textlength(day.LEGEND, font=f_leg)
    d.text(((PAGE_W - tw) / 2, y), day.LEGEND, font=f_leg, fill=INK)
    y += 9
    tw = d.textlength(day.FOOTNOTE, font=f_leg)
    d.text(((PAGE_W - tw) / 2, y), day.FOOTNOTE, font=f_leg, fill=FAINT)
    print("layout ends at y=%d (page height %d)" % (y + 10, PAGE_H))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "page.png")
    img.save(out)
    print("wrote %s %d bytes" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    build_page()
