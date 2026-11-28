#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128 — GLOBE ATLAS design.

Deterministic: no timestamps, no randomness, fixed fonts. Two runs must be
byte-identical. Renders 40 dated world-news stories of Saturday 28 November
2026 on one 1024x1024 page: header, top-5 banner, a pinned world map, and a
four-column story index.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_TITLE = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_BODY = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- palette
NAVY = (18, 38, 60)
NAVY2 = (24, 52, 82)
GOLD = (201, 162, 39)
PARCH = (244, 236, 214)
PARCH2 = (238, 228, 200)
INK = (28, 32, 38)
MUTED = (90, 96, 104)
OCEAN = (214, 228, 235)
LAND = (176, 190, 150)
LAND_EDGE = (120, 138, 100)
GRID = (255, 255, 255)
WHITE = (255, 255, 255)
CREAM = (248, 242, 226)

REGIONS = {
    "ASIA": (192, 57, 43),
    "M. EAST": (183, 121, 31),
    "EUROPE": (46, 111, 176),
    "AFRICA": (30, 132, 73),
    "N. AMER": (108, 52, 131),
    "S. AMER": (211, 84, 0),
    "OCEANIA": (0, 131, 143),
    "GLOBAL": (93, 109, 126),
}

# (number, region, headline, lon, lat, nudge_x, nudge_y)
STORIES = [
    (1, "ASIA", "Kunar school blast kills 7 students, ~100 hurt", 67, 34, 0, 0),
    (2, "EUROPE", "Russia claims record 1,246 drones downed; Kyiv offers truce", 35, 52, 0, 0),
    (3, "M. EAST", "Houthi cruise missile aimed at Riyadh intercepted", 47, 25, 0, 0),
    (4, "M. EAST", "Israeli strike kills 2 MSF staff outside Gaza clinic", 34, 31, 0, 0),
    (5, "OCEANIA", "Labor loses Victoria after 12 years - conservatives sweep", 145, -37, 0, 0),
    (6, "ASIA", "Taiwan votes in local polls; China sends 33 jets", 121, 24, 0, 0),
    (7, "EUROPE", "Spain votes Sunday in snap election; right ahead in polls", -4, 40, 0, 0),
    (8, "EUROPE", "Germany passes record 556bn budget for 2027", 10, 51, 9, -9),
    (9, "AFRICA", "Kenyan cult leader Mackenzie guilty over 123 deaths", 38, -1, 0, 0),
    (10, "S. AMER", "Peru Air Force helicopter crash kills 8 in VRAEM", -75, -10, 8, 8),
    (11, "ASIA", "Myanmar airstrike on school kills at least 30", 96, 21, 0, 0),
    (12, "M. EAST", "US disables tanker defying Iran blockade in Gulf of Oman", 58, 24, 0, 0),
    (13, "EUROPE", "EU budget talks collapse; 45bn Ukraine loan hangs", 4, 51, -10, -7),
    (14, "AFRICA", "Senegal reclaims AFCON title as CAS overturns CAF", -17, 15, -12, -8),
    (15, "AFRICA", "DR Congo Ebola outbreak passes 12,000 cases", 23, -2, 0, 0),
    (16, "S. AMER", "Argentina bans central bank from printing money", -64, -35, 0, 0),
    (17, "S. AMER", "Tribunal rejects Argentina bid to halt Falklands drilling", -59, -52, 0, 0),
    (18, "S. AMER", "Lula picks banker Trabuco as finance minister", -48, -16, 0, 0),
    (19, "S. AMER", "El Nino rains flood cities in Peru and Ecuador", -78, -3, -8, -6),
    (20, "N. AMER", "Canada court upholds Quebec religious-symbols ban", -79, 50, 0, 0),
    (21, "N. AMER", 'Trump calls GDP figures "fake", demands probe', -100, 40, -8, -8),
    (22, "N. AMER", "Black Friday online sales to top $13bn in US", -95, 37, 0, 10),
    (23, "N. AMER", "US trade deficit widens as AI buildout lifts imports", -87, 37, 8, -4),
    (24, "N. AMER", "Macy's 100th parade marches a day late after storm", -74, 41, 0, -12),
    (25, "GLOBAL", "Stocks post best week in a year as Nvidia CEO returns", -80, 42, -10, 0),
    (26, "GLOBAL", "BepiColombo reaches Mercury orbit despite glitch", 16, 60, 10, -6),
    (27, "GLOBAL", "WHO: measles deaths at historic low - but rising again", 6, 46, 7, 7),
    (28, "GLOBAL", "UN warns hunger will deepen in 16 countries", -70, 36, 10, 4),
    (29, "ASIA", "North Korean hackers launder $6.3bn crypto haul", 127, 39, 0, 0),
    (30, "N. AMER", "Hackers breach US Air Force Cloud One platform", -77, 39, 0, 12),
    (31, "M. EAST", "Iranian-made drone killed 2 Italians in Kuwait - Italy", 48, 29, 0, 0),
    (32, "M. EAST", "Saudi-led strikes hit Sanaa; 11 killed in Taiz", 44, 15, 0, 0),
    (33, "AFRICA", "South Sudan voter registration closes for first polls", 31, 5, 0, 0),
    (34, "AFRICA", "First generic HIV prevention shots reach Zambia", 28, -14, 0, 0),
    (35, "AFRICA", "Guinea-Bissau junta postpones elections to Nov 2028", -16, 12, 10, 10),
    (36, "AFRICA", "IS attack kills at least 13 guards in Niger", 6, 14, 0, 0),
    (37, "AFRICA", "Cairo ring-road tanker fire kills 31", 31, 30, 0, 0),
    (38, "OCEANIA", "NZ final count leaves coalition one seat short", 172, -41, 0, 0),
    (39, "OCEANIA", "Australia drops Nathan Lyon; NZ name pace-heavy squads", 133, -25, 0, 0),
    (40, "EUROPE", "Italy reach fourth straight Davis Cup final", 13, 42, 9, 9),
]

TOP5 = [1, 2, 3, 5, 6]
TOP5_TEXT = {
    1: "Kunar school blast kills 7 students, ~100 hurt",
    2: "Russia claims record 1,246 drones downed",
    3: "Houthi missile aimed at Riyadh intercepted",
    5: "Labor loses Victoria after 12 years",
    6: "Taiwan votes; China sends 33 jets",
}

# Rough continent outlines in (lon, lat); equirectangular, lon -180..180.
CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-130, 71), (-120, 72), (-105, 70), (-95, 80),
     (-85, 76), (-75, 73), (-65, 62), (-55, 52), (-60, 46), (-70, 42),
     (-75, 35), (-81, 26), (-84, 30), (-90, 21), (-97, 16), (-95, 19),
     (-105, 21), (-112, 29), (-120, 34), (-125, 42), (-125, 49),
     (-135, 58), (-150, 60), (-162, 58), (-168, 66)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 64), (-32, 68), (-22, 70), (-25, 74),
     (-40, 76), (-55, 76), (-60, 74), (-58, 64)],
    # South America
    [(-79, 9), (-77, 8), (-72, 12), (-62, 9), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-39, -15), (-40, -22), (-48, -28),
     (-57, -35), (-62, -41), (-66, -47), (-69, -52), (-73, -54),
     (-74, -45), (-73, -37), (-71, -30), (-70, -20), (-75, -15),
     (-79, -8), (-81, -4), (-80, 1), (-79, 9)],
    # Europe
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-2, 48), (-1, 50),
     (2, 51), (5, 53), (7, 55), (8, 57), (10, 59), (12, 56),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (30, 66),
     (28, 70), (24, 71), (18, 70), (14, 67), (12, 65), (10, 62),
     (5, 60), (5, 58), (0, 53), (-5, 50), (-6, 48), (-10, 44), (-10, 36)],
    # Africa
    [(-17, 15), (-16, 20), (-13, 28), (-6, 33), (0, 36), (10, 37),
     (11, 34), (19, 32), (25, 32), (32, 31), (34, 28), (37, 22),
     (39, 18), (43, 12), (48, 11), (51, 11), (48, 2), (41, -2),
     (40, -10), (36, -18), (33, -26), (28, -33), (20, -35),
     (17, -32), (14, -28), (12, -18), (12, -12), (9, -4), (9, 4),
     (4, 6), (-8, 5), (-13, 8), (-17, 12), (-17, 15)],
    # Asia
    [(28, 36), (30, 36), (36, 36), (36, 41), (41, 41), (44, 39),
     (48, 38), (50, 40), (50, 44), (52, 47), (55, 51), (58, 55),
     (62, 58), (66, 60), (68, 65), (70, 68), (72, 71), (75, 73),
     (80, 73), (90, 75), (100, 77), (110, 74), (115, 73),
     (125, 72), (135, 71), (145, 72), (155, 70), (162, 68),
     (170, 67), (178, 65), (178, 62), (170, 60), (162, 56),
     (158, 52), (150, 59), (142, 55), (141, 50), (140, 45),
     (139, 40), (135, 35), (130, 33), (127, 35), (122, 31),
     (120, 28), (115, 22), (110, 20), (108, 15), (105, 9),
     (103, 7), (100, 8), (98, 10), (95, 15), (92, 21),
     (89, 22), (86, 20), (82, 17), (80, 13), (80, 8),
     (77, 8), (74, 15), (72, 20), (69, 22), (66, 25),
     (62, 25), (58, 25), (55, 26), (52, 26), (50, 29),
     (48, 30), (46, 30), (44, 31), (42, 35), (40, 36),
     (36, 36), (30, 36), (28, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -32), (115, -35), (120, -34),
     (125, -32), (130, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
     (146, -19), (142, -11), (137, -12), (132, -12), (127, -14),
     (122, -17), (118, -20), (113, -22)],
    # SE Asia islands (Indonesia / New Guinea, simplified)
    [(95, 5), (98, 3), (100, 0), (103, -2), (106, -6), (110, -7),
     (114, -8), (118, -9), (120, -10), (124, -10), (128, -8),
     (131, -6), (135, -4), (138, -4), (141, -5), (141, -8),
     (136, -8), (132, -7), (128, -5), (124, -3), (120, -2),
     (116, 0), (112, 2), (108, 3), (104, 2), (100, 4), (95, 5)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37),
     (141, 39), (141, 41), (142, 44), (144, 44), (142, 42),
     (140, 39), (138, 36), (134, 34), (131, 33), (130, 31)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
     (1, 51), (-3, 50), (-5, 50)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24),
     (44, -25), (43, -20), (44, -16)],
    # New Zealand
    [(167, -45), (170, -43), (173, -41), (175, -38), (178, -38),
     (176, -40), (173, -42), (169, -46), (167, -45)],
]


def wrap(text, fnt, max_w):
    """Greedy wrap to at most 2 lines; append ellipsis if it overflows."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines = lines[:2]
        while lines[1] and fnt.getlength(lines[1] + "...") > max_w:
            lines[1] = lines[1][:-1]
        lines[1] = lines[1].rstrip() + "..."
    return lines


def draw_map(d, x0, y0, x1, y1):
    """Equirectangular world map with numbered pins."""
    d.rectangle([x0, y0, x1, y1], fill=OCEAN, outline=NAVY, width=2)
    mw, mh = x1 - x0, y1 - y0

    def px(lon, lat):
        return (x0 + (lon + 180.0) / 360.0 * mw,
                y0 + (85.0 - lat) / 145.0 * mh)

    # graticule every 30 degrees
    for lon in range(-180, 181, 30):
        gx, _ = px(lon, 0)
        d.line([(gx, y0), (gx, y1)], fill=GRID, width=1)
    for lat in range(-60, 86, 30):
        _, gy = px(0, lat)
        d.line([(x0, gy), (x1, gy)], fill=GRID, width=1)
    # equator + tropics emphasis
    _, eq = px(0, 0)
    d.line([(x0, eq), (x1, eq)], fill=(170, 190, 200), width=1)

    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)

    # pins
    f_pin = font(F_BOLD, 11)
    for num, region, _head, lon, lat, nx, ny in STORIES:
        cx, cy = px(lon, lat)
        cx += nx
        cy += ny
        r = 9
        col = REGIONS[region]
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                  outline=NAVY, width=1)
        label = str(num)
        tw = f_pin.getlength(label)
        d.text((cx - tw / 2, cy - 7), label, font=f_pin, fill=WHITE)
    return px


def main():
    img = Image.new("RGB", (W, H), PARCH)
    d = ImageDraw.Draw(img)

    # ---- header band
    d.rectangle([0, 0, W, 78], fill=NAVY)
    d.rectangle([0, 78, W, 82], fill=GOLD)
    f_h1 = font(F_TITLE, 33)
    f_h2 = font(F_TITLE, 19)
    f_h3 = font(F_BODY, 13)
    d.text((24, 12), "THE WORLD ON ONE PAGE", font=f_h1, fill=CREAM)
    d.text((24, 50), "40 stories from every continent  -  one day, one image",
           font=f_h3, fill=(176, 196, 214))
    date_txt = "SATURDAY"
    d.text((W - 24 - f_h2.getlength(date_txt), 10), date_txt,
           font=f_h2, fill=GOLD)
    date2 = "28 NOVEMBER 2026"
    d.text((W - 24 - f_h2.getlength(date2), 36), date2,
           font=f_h2, fill=CREAM)
    d.text((W - 24 - f_h3.getlength("28 Nov 2026  -  all stories dated"),
            60), "28 Nov 2026  -  all stories dated", font=f_h3,
           fill=(176, 196, 214))

    # ---- top-5 banner
    f_sec = font(F_TITLE, 13)
    d.text((24, 92), "TOP 5 OF THE DAY", font=f_sec, fill=NAVY)
    d.line([(24, 110), (W - 24, 110)], fill=GOLD, width=2)
    f_t5n = font(F_TITLE, 15)
    f_t5 = font(F_BODY, 12)
    bx, bw, bh = 24, 186, 62
    gap = 8
    for i, num in enumerate(TOP5):
        x = bx + i * (bw + gap)
        _n, region, head, _lo, _la, _nx, _ny = STORIES[num - 1]
        head = TOP5_TEXT[num]
        col = REGIONS[region]
        d.rectangle([x, 116, x + bw, 116 + bh], fill=WHITE,
                    outline=col, width=2)
        d.rectangle([x, 116, x + bw, 122], fill=col)
        d.text((x + 6, 126), "%d." % num, font=f_t5n, fill=col)
        lines = wrap(head, f_t5, bw - 12)
        # write up to 2 lines under the number row
        yy = 147
        for ln in lines[:2]:
            d.text((x + 6, yy), ln, font=f_t5, fill=INK)
            yy += 14
        d.text((x + bw - 52, 126), region, font=font(F_TITLE, 9), fill=MUTED)

    # ---- map section
    d.text((24, 190), "WORLD MAP  -  40 STORIES PINNED", font=f_sec, fill=NAVY)
    # region legend, right side
    lx = 470
    f_leg = font(F_TITLE, 10)
    items = list(REGIONS.items())
    for i, (name, col) in enumerate(items):
        x = lx + i * 64
        d.rectangle([x, 192, x + 12, 204], fill=col, outline=NAVY, width=1)
        d.text((x + 15, 193), name, font=f_leg, fill=INK)
    d.line([(24, 208), (W - 24, 208)], fill=GOLD, width=2)
    draw_map(d, 24, 214, W - 24, 470)

    # ---- full index
    d.text((24, 482), "THE FULL DAY  -  40 STORIES, 8 REGIONS",
           font=f_sec, fill=NAVY)
    d.line([(24, 500), (W - 24, 500)], fill=GOLD, width=2)
    f_num = font(F_TITLE, 12)
    f_txt = font(F_BODY, 12)
    f_tag = font(F_TITLE, 8)
    col_w = 236
    col_gap = 12
    row_h = 50
    top = 508
    for idx, (num, region, head, _lo, _la, _nx, _ny) in enumerate(STORIES):
        col_i = idx // 10
        row_i = idx % 10
        x = 24 + col_i * (col_w + col_gap)
        y = top + row_i * row_h
        col = REGIONS[region]
        # number chip
        d.rounded_rectangle([x, y, x + 22, y + 22], radius=4, fill=col)
        label = str(num)
        tw = f_num.getlength(label)
        d.text((x + 11 - tw / 2, y + 4), label, font=f_num, fill=WHITE)
        lines = wrap(head, f_txt, col_w - 30)
        yy = y + 1
        for ln in lines[:2]:
            d.text((x + 28, yy), ln, font=f_txt, fill=INK)
            yy += 14
        d.text((x + 28, y + 30), region, font=f_tag, fill=col)
        if row_i < 9:
            d.line([(x, y + row_h - 6), (x + col_w, y + row_h - 6)],
                   fill=(214, 206, 184), width=1)

    # ---- footer
    d.rectangle([0, 1002, W, H], fill=NAVY)
    f_ft = font(F_BODY, 11)
    d.text((24, 1008),
           "40 stories  -  8 regions  -  every story dated Saturday 28 November 2026  -  sources: AP, Reuters, AFP, WHO, UN, ESA",
           font=f_ft, fill=CREAM)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
