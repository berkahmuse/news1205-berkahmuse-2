#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news atlas (build-time only, Pillow).

Design: dark navy atlas. A dotted world map with numbered pins sits under a
big date masthead; ten region panels below carry the day's stories, and a
sport ticker closes the page. Every fact was reported overnight into
Saturday 5 December 2026 (sources in README.md).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (7, 18, 38)
PANEL = (13, 32, 60)
PANEL_EDGE = (38, 74, 120)
INK = (238, 244, 252)
MUTED = (168, 190, 216)
GOLD = (255, 196, 64)
TEAL = (64, 224, 208)
CORAL = (255, 122, 102)
LAND = (46, 96, 150)

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- rough continent outlines as (lon, lat) polygons, drawn as dot fields ---
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42),
     (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 15), (-83, 9),
     (-79, 9), (-83, 15), (-90, 14), (-95, 16), (-105, 20), (-110, 24),
     (-114, 30), (-120, 34), (-124, 42), (-124, 48), (-132, 56),
     (-150, 60), (-162, 61)],
    # South America
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8),
     (-39, -15), (-40, -22), (-48, -28), (-57, -35), (-62, -39),
     (-65, -45), (-67, -52), (-71, -54), (-74, -48), (-73, -40),
     (-71, -30), (-70, -20), (-75, -15), (-79, -8), (-80, -4), (-77, 3)],
    # Africa
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31),
     (34, 28), (38, 22), (43, 12), (51, 12), (48, 5), (42, -2),
     (40, -12), (36, -20), (33, -27), (28, -33), (20, -35), (17, -30),
     (14, -22), (12, -15), (13, -8), (9, -2), (9, 4), (-3, 5),
     (-12, 8), (-17, 12)],
    # Europe
    [(-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 49), (5, 53),
     (8, 55), (8, 57), (12, 56), (18, 56), (21, 60), (25, 60),
     (30, 62), (28, 66), (32, 70), (45, 68), (55, 68), (60, 69),
     (50, 60), (45, 52), (40, 47), (35, 45), (28, 41), (23, 40),
     (19, 42), (15, 44), (12, 44), (8, 44), (3, 43), (3, 42),
     (0, 39), (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    # Asia
    [(28, 41), (35, 45), (40, 47), (45, 52), (50, 60), (60, 69),
     (75, 72), (95, 76), (115, 73), (135, 72), (155, 70), (170, 67),
     (178, 65), (170, 60), (158, 52), (150, 45), (142, 42), (140, 36),
     (129, 33), (122, 31), (120, 25), (110, 20), (108, 12), (104, 8),
     (100, 6), (98, 10), (95, 16), (92, 16), (89, 22), (86, 20),
     (80, 15), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27),
     (52, 29), (48, 30), (44, 29), (42, 20), (43, 12), (39, 15),
     (35, 28), (34, 31), (30, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (130, -32), (136, -35), (140, -38), (145, -38), (150, -37),
     (153, -30), (153, -25), (150, -22), (146, -19), (143, -15),
     (142, -11), (141, -17), (136, -15), (135, -12), (132, -11),
     (126, -14), (122, -17), (118, -20)],
    # Indonesia / Papua hint
    [(95, 5), (105, -2), (115, -3), (125, -2), (135, -3), (146, -6),
     (150, -9), (142, -8), (132, -4), (120, -8), (108, -7), (98, 0)],
]

# panel number -> (lon, lat) pin
PINS = {
    1: (-98, 39), 2: (-79, 22), 3: (10, 49), 4: (43, 55), 5: (51, 27),
    6: (34, 31), 7: (42, 8), 8: (138, -4), 9: (78, 21), 10: (0, 0),
}

PANELS = [
    ("1 · USA", CORAL, "Bolton jailed 6 months",
     "Classified-info case. Court won't halt Hasan execution set today."),
    ("2 · CUBA", TEAL, "Leaflets over Havana",
     "Planes drop calls for free elections; president denounces it."),
    ("3 · EUROPE", GOLD, "Shadow-fleet clampdown",
     "~40 nations in Paris vow more boardings. Italy general strike halts transport, health."),
    ("4 · RUSSIA", CORAL, "Sarov blast kills 5",
     "Gunpowder charge at nuclear-research centre; officials say no radiation leak."),
    ("5 · MIDDLE EAST", CORAL, "Hormuz tanker claim",
     "Iran says 3 tankers hit mines (unverified). Grenade wounds 3 Lebanese soldiers."),
    ("6 · GAZA", TEAL, "Storm floods tent camps",
     "About 20,000 tents inundated; WHO warns winter misery is deepening."),
    ("7 · HORN OF AFRICA", GOLD, "$2.8bn famine gap",
     "UN: Sudan, South Sudan and Somalia aid plans are less than half funded."),
    ("8 · PAPUA", CORAL, "Death toll rises to 62",
     "Police: 69 injured, 11,111 displaced after independence-anniversary unrest."),
    ("9 · INDIA", TEAL, "RBI hikes rate to 6%",
     "Up 50bp as inflation tops 6%; borrowing costs are set to rise."),
    ("10 · GLOBAL MARKETS", GOLD, "Bitcoin below $50,000",
     "First since 2024 on AI-encryption fears. US sheds 6,000 jobs."),
]


def inside(pt, poly):
    x, y = pt
    hit = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 18, fill=(10, 26, 52), outline=PANEL_EDGE, width=2)

    def proj(lon, lat):
        return (x0 + (lon + 180) / 360 * (x1 - x0),
                y0 + (82 - lat) / 140 * (y1 - y0))

    for lon in range(-180, 181, 30):  # graticule
        gx, _ = proj(lon, 0)
        draw.line([(gx, y0 + 8), (gx, y1 - 8)], fill=(18, 42, 76), width=1)
    for lat in range(-60, 81, 30):
        _, gy = proj(0, lat)
        draw.line([(x0 + 8, gy), (x1 - 8, gy)], fill=(18, 42, 76), width=1)

    step = 7
    yy = y0 + 10
    while yy < y1 - 6:
        xx = x0 + 10
        while xx < x1 - 6:
            lon = (xx - x0) / (x1 - x0) * 360 - 180
            lat = 82 - (yy - y0) / (y1 - y0) * 140
            if any(inside((lon, lat), c) for c in CONTINENTS):
                draw.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=LAND)
            xx += step
        yy += step

    pin_font = font(BOLD, 17)
    for num, (lon, lat) in PINS.items():
        if num == 10:
            continue
        px, py = proj(lon, lat)
        r = 13
        draw.ellipse([px - r, py - r, px + r, py + r], fill=GOLD,
                     outline=NAVY, width=2)
        label = str(num)
        tw = draw.textlength(label, font=pin_font)
        draw.text((px - tw / 2, py - 11), label, font=pin_font, fill=NAVY)
    draw.text((x0 + 16, y1 - 30), "pins = panel numbers",
              font=font(REG, 17), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # masthead
    d.text((36, 22), "WORLD ATLAS · OVERNIGHT INTO SATURDAY",
           font=font(BOLD, 24), fill=TEAL)
    d.text((34, 52), "Saturday 5 December 2026",
           font=font(BOLD, 58), fill=INK)
    d.text((36, 122), "15 stories · 7 regions · reported as Saturday began, across time zones",
           font=font(REG, 24), fill=GOLD)

    draw_map(d, (36, 162, 988, 336))

    # panels: 2 cols x 5 rows
    top, ph, gap = 348, 114, 8
    pw = (988 - 36 - gap) // 2
    region_f, head_f, body_f = font(BOLD, 18), font(BOLD, 28), font(REG, 20)
    for i, (region, accent, head, body) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x = 36 + col * (pw + gap)
        y = top + row * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], 14, fill=PANEL,
                            outline=PANEL_EDGE, width=2)
        d.rectangle([x, y + 14, x + 7, y + ph - 14], fill=accent)
        d.text((x + 20, y + 7), region, font=region_f, fill=accent)
        d.text((x + 20, y + 29), head, font=head_f, fill=INK)
        lines = wrap(d, body, body_f, pw - 40)[:2]
        for k, line in enumerate(lines):
            d.text((x + 20, y + 63 + k * 22), line, font=body_f, fill=MUTED)

    # sport ticker
    ty = top + 5 * (ph + gap) + 2
    d.rounded_rectangle([36, ty, 988, ty + 44], 12, fill=(52, 38, 8),
                        outline=GOLD, width=2)
    d.text((56, ty + 8),
           "SPORT · Chess Game 9 drawn — Sindarov leads Gukesh 5.5–3.5, rest day today",
           font=font(BOLD, 23), fill=GOLD)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
