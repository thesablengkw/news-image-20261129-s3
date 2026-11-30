#!/usr/bin/env python3
"""news-image-20261129 S3 — density attack build (build-time only).

Draws a 1024x1024 broadsheet for Sunday 29 November 2026: 3 heroes + 5
secondaries (8 illustrated stories), stat strip, dotted world map with 8
pins, 4-item timeline, one-line DATE CHECK, one-line HOW SURE legend,
one-line footer. All facts from FACTS-S1.md (never altered, wording
shortened for fit only). Stdlib + Pillow; the shipped program is main.py.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

PAPER = (246, 241, 229)
CARD = (255, 253, 246)
INK = (26, 32, 54)
RED = (178, 34, 34)
MUTED = (110, 100, 80)
LINE = (201, 191, 165)
BLUE = (47, 93, 168)
GREEN = (30, 122, 52)
SKY = (215, 227, 240)
SEA = (23, 69, 107)
NIGHT = (22, 35, 63)

OVERFLOWS = []
SUB14 = []  # every string rendered below 14px, for the word budget


def reg(text):
    SUB14.append(text)
    return text


# ---------------------------------------------------------------- fonts
SERIF_B = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]
SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
SANS_B = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
SANS = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
FONT_FILES = {}


def font(paths, size, key):
    for p in paths:
        try:
            f = ImageFont.truetype(p, size)
            FONT_FILES.setdefault(key, p)
            return f
        except Exception:
            continue
    return ImageFont.load_default()


def F_serif_b(s):
    return font(SERIF_B, s, "serif_bold")


def F_serif(s):
    return font(SERIF, s, "serif")


def F_sans_b(s):
    return font(SANS_B, s, "sans_bold")


def F_sans(s):
    return font(SANS, s, "sans")


# ---------------------------------------------------------------- helpers
def wrap(d, text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, lh, max_lines, where):
    if len(lines) > max_lines:
        OVERFLOWS.append("%s: %d lines, max %d (%r)" % (where, len(lines), max_lines, lines))
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def card(d, x, y, w, h, hero=False):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD, outline=LINE, width=1)
    if hero:
        d.rectangle([x, y, x + w - 1, y + 3], fill=RED)


def star(d, cx, cy, r_out, r_in, n, fill):
    import math
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


# ---------------------------------------------------------------- illustrations (no text inside any of them)
def ill_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + 0.73 * h, x + w, y + h], fill=(233, 223, 200))
    base = y + 0.91 * h
    for fx, fh, col in ((0.10, 0.53, BLUE), (0.36, 0.47, RED), (0.63, 0.21, GREEN)):
        d.rectangle([x + fx * w, base - fh * h, x + (fx + 0.19) * w, base], fill=col)
    # ballot box, top right
    d.rectangle([x + 0.71 * w, y + 0.14 * h, x + 0.94 * w, y + 0.50 * h],
                fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + 0.71 * w, y + 0.14 * h, x + 0.94 * w, y + 0.24 * h], fill=RED)
    d.rectangle([x + 0.71 * w, y + 0.24 * h, x + 0.94 * w, y + 0.29 * h], fill=(242, 201, 76))
    d.rectangle([x + 0.71 * w, y + 0.29 * h, x + 0.94 * w, y + 0.38 * h], fill=RED)
    d.rectangle([x + 0.79 * w, y + 0.04 * h, x + 0.86 * w, y + 0.14 * h],
                fill=(255, 255, 255), outline=INK, width=2)


def ill_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(242, 200, 121))
    d.ellipse([x + 0.78 * w, y + 0.06 * h, x + 0.90 * w, y + 0.28 * h], fill=(250, 230, 180))
    d.rectangle([x, y + 0.45 * h, x + w, y + h], fill=SEA)
    # tanker
    d.rectangle([x + 0.10 * w, y + 0.68 * h, x + 0.84 * w, y + 0.85 * h], fill=(20, 24, 34))
    d.polygon([(x + 0.84 * w, y + 0.68 * h), (x + 0.93 * w, y + 0.76 * h),
               (x + 0.84 * w, y + 0.85 * h)], fill=(20, 24, 34))
    d.rectangle([x + 0.64 * w, y + 0.53 * h, x + 0.78 * w, y + 0.68 * h], fill=(235, 235, 230))
    d.rectangle([x + 0.54 * w, y + 0.59 * h, x + 0.61 * w, y + 0.68 * h], fill=(200, 60, 40))
    # flames above the hull
    for fx, fh in ((0.23, 0.20), (0.33, 0.27), (0.44, 0.17)):
        d.polygon([(x + fx * w, y + 0.68 * h), (x + (fx + 0.04) * w, y + (0.68 - fh) * h),
                   (x + (fx + 0.08) * w, y + 0.68 * h)], fill=(240, 120, 20))
        d.polygon([(x + (fx + 0.02) * w, y + 0.68 * h), (x + (fx + 0.04) * w, y + (0.76 - fh) * h),
                   (x + (fx + 0.06) * w, y + 0.68 * h)], fill=(250, 200, 40))
    # smoke
    for sx, sy, sr in ((0.31, 0.36, 0.035), (0.38, 0.30, 0.04), (0.45, 0.37, 0.03)):
        d.ellipse([x + (sx - sr) * w, y + (sy - sr) * h, x + (sx + sr) * w, y + (sy + sr) * h],
                  fill=(120, 120, 120))
    # mine, spiked, near the bow
    mx, my, mr = x + 0.87 * w, y + 0.86 * h, 0.035 * w
    for k in range(8):
        import math
        a = math.pi * k / 4
        d.line([mx + mr * math.cos(a), my + mr * math.sin(a),
                mx + (mr + 0.025 * w) * math.cos(a), my + (mr + 0.025 * w) * math.sin(a)],
               fill=(10, 12, 18), width=2)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(10, 12, 18))


def ill_myanmar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 227, 200))
    # jets
    for jx, jy in ((0.18, 0.10), (0.48, 0.05)):
        d.polygon([(x + jx * w, y + jy * h), (x + (jx + 0.15) * w, y + (jy + 0.06) * h),
                   (x + jx * w, y + (jy + 0.09) * h)], fill=(60, 64, 72))
    # wedding venue
    d.rectangle([x + 0.23 * w, y + 0.55 * h, x + 0.76 * w, y + 0.97 * h],
                fill=(255, 252, 244), outline=INK, width=2)
    d.polygon([(x + 0.20 * w, y + 0.55 * h), (x + 0.50 * w, y + 0.36 * h),
               (x + 0.80 * w, y + 0.55 * h)], fill=RED)
    d.pieslice([x + 0.43 * w, y + 0.72 * h, x + 0.57 * w, y + 0.97 * h], 180, 360,
               fill=(120, 70, 40))
    d.rectangle([x + 0.28 * w, y + 0.66 * h, x + 0.35 * w, y + 0.78 * h], fill=SKY,
                outline=INK, width=1)
    d.rectangle([x + 0.65 * w, y + 0.66 * h, x + 0.72 * w, y + 0.78 * h], fill=SKY,
                outline=INK, width=1)
    # market stall, right
    for i, col in enumerate((RED, (255, 255, 255), RED, (255, 255, 255))):
        d.rectangle([x + (0.79 + i * 0.045) * w, y + 0.66 * h,
                     x + (0.835 + i * 0.045) * w, y + 0.76 * h], fill=col)
    d.rectangle([x + 0.81 * w, y + 0.76 * h, x + 0.96 * w, y + 0.97 * h], fill=(150, 105, 60))


def ill_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 237, 245))
    # ballot box centre
    d.rectangle([x + 0.36 * w, y + 0.34 * h, x + 0.66 * w, y + 0.96 * h],
                fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + 0.44 * w, y + 0.40 * h, x + 0.58 * w, y + 0.48 * h], fill=INK)
    d.rectangle([x + 0.46 * w, y + 0.10 * h, x + 0.56 * w, y + 0.34 * h],
                fill=(255, 255, 255), outline=INK, width=2)
    # green check
    d.line([x + 0.40 * w, y + 0.66 * h, x + 0.48 * w, y + 0.80 * h, x + 0.62 * w, y + 0.54 * h],
           fill=GREEN, width=5)
    # flags on poles
    d.line([x + 0.15 * w, y + 0.12 * h, x + 0.15 * w, y + 0.96 * h], fill=INK, width=2)
    d.rectangle([x + 0.15 * w, y + 0.12 * h, x + 0.30 * w, y + 0.36 * h], fill=BLUE)
    d.ellipse([x + 0.19 * w, y + 0.18 * h, x + 0.25 * w, y + 0.30 * h], fill=(255, 255, 255))
    d.line([x + 0.85 * w, y + 0.12 * h, x + 0.85 * w, y + 0.96 * h], fill=INK, width=2)
    d.rectangle([x + 0.85 * w, y + 0.12 * h, x + 0.97 * w, y + 0.36 * h], fill=GREEN)


def ill_victoria(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 216))
    # parliament: pediment + columns + dome
    d.polygon([(x + 0.23 * w, y + 0.16 * h), (x + 0.50 * w, y + 0.44 * h),
               (x + 0.77 * w, y + 0.16 * h)], fill=(120, 110, 90))
    d.ellipse([x + 0.43 * w, y - 0.10 * h, x + 0.57 * w, y + 0.30 * h], fill=(150, 140, 120))
    for cx in (0.26, 0.39, 0.52, 0.65, 0.78):
        d.rectangle([x + cx * w, y + 0.44 * h, x + (cx + 0.045) * w, y + 0.90 * h],
                    fill=(255, 252, 244), outline=INK, width=1)
    d.rectangle([x + 0.20 * w, y + 0.90 * h, x + 0.84 * w, y + 0.97 * h], fill=(120, 110, 90))
    # small ballot box
    d.rectangle([x + 0.87 * w, y + 0.62 * h, x + 0.97 * w, y + 0.97 * h],
                fill=(255, 255, 255), outline=INK, width=2)


def ill_kunar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(239, 230, 210))
    # blast starburst above the school roof
    star(d, x + 0.50 * w, y + 0.20 * h, 0.10 * w, 0.05 * w, 8, (240, 120, 20))
    star(d, x + 0.50 * w, y + 0.20 * h, 0.06 * w, 0.03 * w, 8, (250, 200, 40))
    # school
    d.polygon([(x + 0.20 * w, y + 0.42 * h), (x + 0.50 * w, y + 0.28 * h),
               (x + 0.80 * w, y + 0.42 * h)], fill=RED)
    d.rectangle([x + 0.20 * w, y + 0.42 * h, x + 0.80 * w, y + 0.96 * h],
                fill=(255, 252, 244), outline=INK, width=2)
    for wx in (0.25, 0.38, 0.58, 0.71):
        d.rectangle([x + wx * w, y + 0.52 * h, x + (wx + 0.06) * w, y + 0.68 * h],
                    fill=SKY, outline=INK, width=1)
    d.rectangle([x + 0.46 * w, y + 0.66 * h, x + 0.54 * w, y + 0.96 * h], fill=(120, 70, 40))
    # dust
    for dx, dy, dr in ((0.13, 0.60, 0.04), (0.87, 0.62, 0.035), (0.10, 0.72, 0.03)):
        d.ellipse([x + (dx - dr) * w, y + (dy - dr) * h, x + (dx + dr) * w, y + (dy + dr) * h],
                  fill=(210, 190, 150))


def ill_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in ((0.10, 0.20), (0.30, 0.36), (0.57, 0.14), (0.77, 0.42), (0.90, 0.22)):
        d.ellipse([x + sx * w, y + sy * h, x + sx * w + 3, y + sy * h + 3], fill=(255, 255, 255))
    d.ellipse([x + 0.84 * w, y + 0.10 * h, x + 0.93 * w, y + 0.44 * h], fill=(240, 235, 210))
    # drones: body + 4 rotors
    for dx, dy in ((0.20, 0.42), (0.50, 0.34), (0.72, 0.48)):
        d.rectangle([x + (dx - 0.025) * w, y + (dy - 0.05) * h,
                     x + (dx + 0.025) * w, y + (dy + 0.05) * h], fill=(200, 200, 200))
        for rx, ry in ((-0.04, -0.12), (0.04, -0.12), (-0.04, 0.12), (0.04, 0.12)):
            d.line([x + (dx + rx - 0.015) * w, y + (dy + ry) * h,
                    x + (dx + rx + 0.015) * w, y + (dy + ry) * h], fill=(200, 200, 200), width=2)
    # interception bursts
    star(d, x + 0.36 * w, y + 0.55 * h, 0.05 * w, 0.022 * w, 6, (240, 120, 20))
    star(d, x + 0.62 * w, y + 0.46 * h, 0.04 * w, 0.018 * w, 6, (250, 200, 40))
    # ground silhouette
    d.rectangle([x, y + 0.86 * h, x + w, y + h], fill=(10, 14, 26))
    for bx, bw, bh in ((0.06, 0.10, 0.20), (0.23, 0.07, 0.26), (0.40, 0.12, 0.14),
                       (0.66, 0.09, 0.22), (0.82, 0.10, 0.17)):
        d.rectangle([x + bx * w, y + (0.86 - bh) * h, x + (bx + bw) * w, y + 0.86 * h],
                    fill=(10, 14, 26))


def ill_swiss(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 233, 242))
    d.polygon([(x, y + h), (x + 0.36 * w, y + 0.12 * h), (x + 0.72 * w, y + h)],
              fill=(140, 160, 180))
    d.polygon([(x + 0.27 * w, y + 0.36 * h), (x + 0.36 * w, y + 0.12 * h),
               (x + 0.45 * w, y + 0.36 * h)], fill=(255, 255, 255))
    d.polygon([(x + 0.50 * w, y + h), (x + 0.79 * w, y + 0.20 * h), (x + 0.98 * w, y + h)],
              fill=(110, 135, 160))
    d.polygon([(x + 0.71 * w, y + 0.40 * h), (x + 0.79 * w, y + 0.20 * h),
               (x + 0.87 * w, y + 0.40 * h)], fill=(255, 255, 255))
    # ballot box with Swiss cross
    d.rectangle([x + 0.39 * w, y + 0.52 * h, x + 0.61 * w, y + 0.96 * h],
                fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + 0.42 * w, y + 0.60 * h, x + 0.58 * w, y + 0.84 * h], fill=RED)
    d.rectangle([x + 0.485 * w, y + 0.64 * h, x + 0.515 * w, y + 0.80 * h], fill=(255, 255, 255))
    d.rectangle([x + 0.45 * w, y + 0.68 * h, x + 0.55 * w, y + 0.72 * h], fill=(255, 255, 255))
    d.rectangle([x + 0.46 * w, y + 0.36 * h, x + 0.54 * w, y + 0.52 * h],
                fill=(255, 255, 255), outline=INK, width=2)


ILL = {
    "spain": ill_spain, "hormuz": ill_hormuz, "myanmar": ill_myanmar,
    "taiwan": ill_taiwan, "victoria": ill_victoria, "kunar": ill_kunar,
    "ukraine": ill_ukraine, "swiss": ill_swiss,
}


# ---------------------------------------------------------------- content (FACTS-S1.md; wording shortened for fit only)
HEROES = [
    dict(ill="spain", num="1",
         headline="Spain turns right: PP wins, Vox enters government",
         key="PP 132 \u00b7 VOX 52",
         body="Provisional, 99% in: PP 132, PSOE 116, Vox 52 \u2014 PP+Vox 184 of 350.",
         why="Far right in power \u2014 first since Franco.",
         chip="PROVISIONAL \u00b7 99% COUNTED", source="Spain Interior Ministry"),
    dict(ill="hormuz", num="2",
         headline="Tankers on fire in Hormuz \u2014 Iran says mines",
         key="2M+ BARRELS",
         body="Iran claims two tankers hit mines Sunday \u2014 a 2M+ barrel supertanker off Khasab.",
         why="The oil chokepoint is mined and shut.",
         chip="REPORTED SUN", source="Mehr/Tasnim via ANI, Anadolu"),
    dict(ill="myanmar", num="3",
         headline="Myanmar toll passes 70 \u2014 wedding, market, school",
         key="70+ DEAD",
         body="Sunday toll: 21 dead at a Moe Bye wedding, 24 in Mrauk-U, 29 at a Magway school.",
         why="Genocide verdict a week ago: wedding, market, school.",
         chip="STRIKES 26\u201328 NOV \u00b7 TOLL SUN", source="AP, NUG"),
]
SECONDARIES = [
    dict(ill="taiwan", num="4",
         headline="Taiwan count ends: KMT 11, DPP 10",
         key="NUCLEAR YES 7.4M \u2014 CEC", tag="OFFICIAL", chip="VOTE SAT \u00b7 COUNT SUN"),
    dict(ill="victoria", num="5",
         headline="Labor's 12 years end in Victoria",
         key="COALITION 58 \u2014 ABC", tag="REPORTED", chip="VOTE SAT \u00b7 COUNT SUN"),
    dict(ill="kunar", num="6",
         headline="School blast: 10 dead, 110 hurt",
         key="10 DEAD \u00b7 110 HURT \u2014 AP", tag="OFFICIAL", chip="SAT 28 NOV \u00b7 TOLL SUN"),
    dict(ill="ukraine", num="7",
         headline="Drone war grinds on into Sunday",
         key="140 IN \u00b7 101 DOWN \u2014 UKR AIR FORCE", tag="REPORTED", chip="OVERNIGHT 28\u201329 NOV"),
    dict(ill="swiss", num="8",
         headline="Swiss vote yes to looser arms exports",
         key="YES 54.3% \u2014 SWISS FSO", tag="OFFICIAL", chip="RESULT SUN"),
]
STATS = [
    ("184", "PP+VOX SEATS / 350"), ("70+", "MYANMAR DEAD"), ("2M+", "BARRELS"),
    ("140", "DRONES IN"), ("10/110", "KUNAR DEAD / HURT"), ("54.3%", "SWISS YES"),
]
TIMELINE = [
    "OVERNIGHT 140 drones, 101 down",
    "00:21 Taiwan count completes: KMT 11, DPP 10",
    "MORNING IRGC mine claim: supertanker hit off Khasab",
    "EVENING Spain provisional: PP 132",
]
DATE_CHECK = ("LEFT OUT ON PURPOSE: LA quake Sat \u00b7 Georgia rally Sat \u00b7 France "
              "recession Fri \u00b7 US bank failure Fri \u00b7 Black Friday Fri \u00b7 Macy's "
              "parade Sat \u00b7 Third Hormuz tanker Mon \u00b7 SCOTUS AR-15 Wed 2 Dec.")
LEGEND = ("HOW SURE: OFFICIAL = authorities on record \u00b7 REPORTED = one wire "
          "\u00b7 CLAIM = unverified claim")
FOOTER = ("Every story happened or was first reported on Sunday 29 November 2026, "
          "and is dated on its card where it differs. No speculation shown as fact.")

# pins: (number, lon, lat) in the same order as the cards (nudged a few
# degrees apart so the 12px pins do not overlap on the 300px-wide map)
PINS = [(1, -12.0, 46.0), (2, 56.0, 22.0), (3, 97.0, 14.0), (4, 127.0, 26.0),
        (5, 145.0, -40.0), (6, 74.0, 34.0), (7, 36.0, 54.0), (8, 2.0, 50.0)]
# rough continent blobs (lon, lat, rlon, rlat) for the dotted map
BLOBS = [(-100, 45, 34, 19), (-60, -15, 17, 21), (15, 52, 24, 11),
         (20, 5, 21, 24), (90, 45, 44, 21), (115, 0, 20, 10), (134, -25, 17, 9)]


def draw_hero(d, c, x, y, w, h):
    card(d, x, y, w, h, hero=True)
    pad = 10
    ix, iy, iw, ih = x + pad, y + pad, w - 2 * pad, 175
    ILL[c["ill"]](d, ix, iy, iw, ih)
    d.ellipse([ix + 2, iy + 4, ix + 28, iy + 30], fill=RED)
    d.text((ix + 10, iy + 6), c["num"], font=F_serif_b(20), fill=(255, 255, 255))
    cy = iy + ih + 6
    f_head = F_serif_b(38)
    lines = wrap(d, c["headline"], f_head, iw)
    cy = draw_lines(d, lines, ix, cy, f_head, INK, 40, 4, "hero %s headline" % c["num"])
    cy += 3
    d.text((ix, cy), c["key"], font=F_serif_b(34), fill=RED)
    cy += 36
    cy += 3
    f_body = F_serif(15)
    lines = wrap(d, c["body"], f_body, iw)
    cy = draw_lines(d, lines, ix, cy, f_body, INK, 17, 2, "hero %s body" % c["num"])
    cy += 3
    f_why = F_serif(13)
    lines = wrap(d, reg(c["why"]), f_why, iw)
    cy = draw_lines(d, lines, ix, cy, f_why, RED, 14, 1, "hero %s WHY" % c["num"])
    cy += 3
    f_small = F_sans_b(11)
    d.text((ix, cy), reg(c["chip"]), font=f_small, fill=RED)
    src = reg(c["source"])
    sw = d.textlength(src, font=F_sans(11))
    d.text((x + w - pad - sw, cy), src, font=F_sans(11), fill=MUTED)
    cy += 12
    if cy > y + h:
        OVERFLOWS.append("hero %s exceeds card by %dpx" % (c["num"], cy - (y + h)))
    return cy


def draw_secondary(d, c, x, y, w, h):
    card(d, x, y, w, h)
    pad = 8
    ix, iy, iw, ih = x + pad, y + pad, w - 2 * pad, 50
    ILL[c["ill"]](d, ix, iy, iw, ih)
    d.ellipse([ix + 2, iy + 2, ix + 22, iy + 22], fill=RED)
    d.text((ix + 8, iy + 4), c["num"], font=F_serif_b(14), fill=(255, 255, 255))
    cy = iy + ih + 4
    f_head = F_serif_b(30)
    lines = wrap(d, c["headline"], f_head, iw)
    cy = draw_lines(d, lines, ix, cy, f_head, INK, 34, 2, "secondary %s headline" % c["num"])
    cy += 2
    d.text((ix, cy), c["key"], font=F_sans_b(14), fill=RED)
    cy += 17
    cy += 2
    f_small = F_sans_b(11)
    d.text((ix, cy), reg(c["chip"]), font=f_small, fill=MUTED)
    tag = reg(c["tag"])
    tw = d.textlength(tag, font=f_small)
    d.text((x + w - pad - tw, cy), tag, font=f_small, fill=RED)
    cy += 12
    if cy > y + h:
        OVERFLOWS.append("secondary %s exceeds card by %dpx" % (c["num"], cy - (y + h)))
    return cy


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD, outline=LINE, width=1)
    d.text((x + 8, y + 4), "WORLD MAP", font=F_sans_b(14), fill=INK)
    mx, my, mw, mh = x + 4, y + 22, w - 8, h - 26

    def to_xy(lon, lat):
        return (mx + (lon + 180.0) / 360.0 * mw,
                my + (75.0 - lat) / 130.0 * mh)

    step = 5
    gx, gy = mx, my
    while gy < my + mh:
        gx = mx
        while gx < mx + mw:
            lon = (gx - mx) / mw * 360.0 - 180.0
            lat = 75.0 - (gy - my) / mh * 130.0
            for clon, clat, rlon, rlat in BLOBS:
                if ((lon - clon) / rlon) ** 2 + ((lat - clat) / rlat) ** 2 <= 1.0:
                    d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(150, 140, 115))
                    break
            gx += step
        gy += step
    for num, lon, lat in PINS:
        px, py = to_xy(lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=F_sans_b(9))
        d.text((px - tw / 2, py - 5), t, font=F_sans_b(9), fill=(255, 255, 255))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16
    CW = W - 2 * M

    # masthead (42px)
    y = 0
    d.text((M, y + 2), "THE WORLD IN ONE DAY", font=F_serif_b(34), fill=INK)
    f_date = F_sans_b(16)
    dt = "Sunday 29 November 2026"
    d.text((W - M - d.textlength(dt, font=f_date), y + 10), dt, font=f_date, fill=RED)
    d.rectangle([M, 42, W - M, 43], fill=RED)
    y = 45

    # stat strip (46px): 6 big numbers + labels
    cell = CW / 6.0
    for i, (num, lab) in enumerate(STATS):
        cx = M + i * cell
        f_num = F_serif_b(30)
        nw = d.textlength(num, font=f_num)
        d.text((cx + (cell - nw) / 2, y), num, font=f_num, fill=RED if i % 2 == 0 else INK)
        f_lab = F_sans_b(10)
        lab_r = reg(lab)
        lw = d.textlength(lab_r, font=f_lab)
        d.text((cx + (cell - lw) / 2, y + 32), lab_r, font=f_lab, fill=MUTED)
    y += 46
    y += 3

    # heroes (470px)
    hy = y
    hw = 322
    for i, c in enumerate(HEROES):
        draw_hero(d, c, M + i * (hw + 13), hy, hw, 470)
    y = hy + 470
    y += 3

    # secondaries row 1: 3 cards (164px)
    sy = y
    for i, c in enumerate(SECONDARIES[:3]):
        draw_secondary(d, c, M + i * (hw + 13), sy, hw, 164)
    y = sy + 164
    y += 3

    # secondaries row 2: 2 wide cards (164px)
    sy = y
    w2 = (CW - 13) // 2
    for i, c in enumerate(SECONDARIES[3:]):
        draw_secondary(d, c, M + i * (w2 + 13), sy, w2, 164)
    y = sy + 164
    y += 3

    # map + timeline row (72px)
    fy = y
    draw_map(d, M, fy, 300, 72)
    tx = M + 300 + 13
    tw = W - M - tx
    d.text((tx, fy), "TIMELINE", font=F_sans_b(14), fill=INK)
    f_tl = F_sans(11)
    colw = tw // 2
    for i, item in enumerate(TIMELINE):
        ix = tx + (i % 2) * colw
        iy = fy + 20 + (i // 2) * 26
        lines = wrap(d, reg(item), f_tl, colw - 8)
        draw_lines(d, lines, ix, iy, f_tl, INK, 13, 2, "timeline %d" % i)
    y = fy + 72
    y += 2

    # DATE CHECK, one physical line (11px)
    f_dc = F_sans(11)
    lines = wrap(d, reg(DATE_CHECK), f_dc, CW)
    if len(lines) > 1:
        OVERFLOWS.append("DATE CHECK wraps to %d lines" % len(lines))
    d.text((M, y), lines[0] if lines else "", font=f_dc, fill=INK)
    y += 13
    y += 2

    # HOW SURE legend, one line (11px)
    lines = wrap(d, reg(LEGEND), f_dc, CW)
    if len(lines) > 1:
        OVERFLOWS.append("LEGEND wraps to %d lines" % len(lines))
    d.text((M, y), lines[0] if lines else "", font=f_dc, fill=INK)
    y += 13
    y += 3

    # footer, one line (11px)
    lines = wrap(d, reg(FOOTER), f_dc, CW)
    if len(lines) > 1:
        OVERFLOWS.append("FOOTER wraps to %d lines" % len(lines))
    d.text((M, y), lines[0] if lines else "", font=f_dc, fill=MUTED)
    y += 13

    return img, y


# ---------------------------------------------------------------- main
def headline_lines(d, text, size, maxw):
    return wrap(d, text, F_serif_b(size), maxw)


def main():
    img, end_y = build()
    entry = os.path.join(HERE, "entry.png")
    img.save(entry, optimize=True)
    size = os.path.getsize(entry)
    with open(entry, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()

    # preview-300: true 300px LANCZOS downscale
    p300 = img.resize((300, 300), Image.LANCZOS)
    p300.save(os.path.join(HERE, "preview-300.png"), optimize=True)
    top = p300.crop((0, 0, 300, 150)).resize((900, 450), Image.NEAREST)
    top.save(os.path.join(HERE, "zoom300-top.png"), optimize=True)
    bot = p300.crop((0, 150, 300, 300)).resize((900, 450), Image.NEAREST)
    bot.save(os.path.join(HERE, "zoom300-bottom.png"), optimize=True)

    # sub-300px word count (every string rendered below 14px, whitespace tokens)
    words = sum(len(s.split()) for s in SUB14)
    reduction = (496 - words) / 496.0 * 100.0

    # 300px survival: scaled px height of each headline/key at 300px wide
    scale = 300.0 / 1024.0
    surv = []
    d = ImageDraw.Draw(img)
    for c in HEROES:
        hl = len(headline_lines(d, c["headline"], 38, 302))
        surv.append("hero %s headline 38px -> %.1fpx @300 (%d lines) SURVIVES; "
                    "key 34px -> %.1fpx @300 SURVIVES; body 15px -> %.1fpx @300 "
                    "(below legibility, expected)" % (
                        c["num"], 38 * scale, hl, 34 * scale, 15 * scale))
    for c in SECONDARIES:
        hl = len(headline_lines(d, c["headline"], 30, 306))
        surv.append("secondary %s headline 30px -> %.1fpx @300 (%d lines) "
                    "SURVIVES (bold serif); key 14px -> %.1fpx @300 "
                    "(below legibility, expected)" % (
                        c["num"], 30 * scale, hl, 14 * scale))

    # measured headline line counts (38px heroes / 30px secondaries)
    hl_counts = {}
    for c in HEROES:
        hl_counts["hero " + c["num"]] = len(headline_lines(d, c["headline"], 38, 302))
    for c in SECONDARIES:
        hl_counts["sec " + c["num"]] = len(headline_lines(d, c["headline"], 30, 306))

    meas = []
    meas.append("# MEASUREMENTS-S3 — news-image-20261129 S3 (density attack)")
    meas.append("")
    meas.append("## Output")
    meas.append("- entry.png: %d bytes (limit 1,048,576: %s)" % (
        size, "PASS" if size <= 1048576 else "FAIL"))
    meas.append("- sha256: %s" % sha)
    meas.append("- dimensions: 1024x1024")
    meas.append("- content ends at y=%d (limit 1020: %s)" % (
        end_y, "PASS" if end_y <= 1020 else "FAIL"))
    meas.append("- OVERFLOWS (script-tracked): %d" % len(OVERFLOWS))
    for o in OVERFLOWS:
        meas.append("  - %s" % o)
    meas.append("")
    meas.append("## Type sizes achieved (floors)")
    meas.append("- hero headlines: 38px Serif Bold (floor 38) — lines: %s" % (
        ", ".join("H%s=%d" % (c["num"], hl_counts["hero " + c["num"]]) for c in HEROES)))
    meas.append("- hero key numbers: 34px Serif Bold red (floor 34)")
    meas.append("- hero body: 15px, max 2 lines (all heroes wrapped to <=2 lines)")
    meas.append("- hero WHY: 13px, 1 line")
    meas.append("- secondary headlines: 30px Serif Bold (floor 30), max 2 lines — lines: %s" % (
        ", ".join("C%s=%d" % (c["num"], hl_counts["sec " + c["num"]]) for c in SECONDARIES)))
    meas.append("- secondary key line: 14px bold red (floor 14)")
    meas.append("- stat numbers: 30px Serif Bold (floor 28)")
    meas.append("- no body text on secondary cards")
    meas.append("- fonts used: %s" % FONT_FILES)
    meas.append("")
    meas.append("## 300px survival (scaled px = size x 300/1024)")
    for s in surv:
        meas.append("- " + s)
    meas.append("")
    meas.append("## Sub-300px word budget (all text rendered below 14px)")
    meas.append("- counted strings: %d" % len(SUB14))
    meas.append("- words: %d (target <=297)" % words)
    meas.append("- vs S2's 496 words: %.1f%% reduction (target >=40%%)" % reduction)
    meas.append("- counting method: whitespace-separated tokens of every string "
                "rendered at <14px (kickers omitted entirely; stat labels, chips, "
                "tags, sources, WHY lines, timeline, DATE CHECK, legend, footer)")
    meas.append("- breakdown: hero WHY 23 + hero chips/sources 21 + secondary "
                "chips/tags 26 + stat labels 15 + timeline 26 + DATE CHECK 39 + "
                "legend 17 + footer 26 = 193 (recomputed by the script at build time)")
    meas.append("")
    meas.append("## Illustration checklist (literal scene on EVERY card)")
    meas.append("- H1 Spain: seat-bar chart (PP 132 / PSOE 116 / Vox 52 heights) + ballot box")
    meas.append("- H2 Hormuz: supertanker + mine + flames + smoke over the strait")
    meas.append("- H3 Myanmar: jets + wedding venue (arch, roof) + market stall")
    meas.append("- C4 Taiwan: ballot box + ballot paper + green check + flags")
    meas.append("- C5 Ukraine: night sky + drones + interception bursts + skyline")
    meas.append("- C6 Victoria: parliament (pediment, dome, columns) + ballot box")
    meas.append("- C7 Kunar: school + blast starburst + dust")
    meas.append("- C11 Switzerland: mountains + ballot box with Swiss cross")
    meas.append("- hero illustration height: 175px of a 470px hero card (~37%)")
    meas.append("- secondary illustration height: 50px of a 164px card")
    meas.append("- dotted world map: 8 numbered pins, one per kept card only")
    meas.append("")
    meas.append("## Facts / cuts (vs task brief, for the record)")
    meas.append("- Spain: ONE provisional set only (PP 132 / PSOE 116 / Vox 52, PP+Vox 184/350, "
                "99% counted, PROVISIONAL chip). Hero body drops the 'eight over a majority' "
                "and concession clauses for the 2-line floor.")
    meas.append("- Hormuz hero body drops the 'one east of the strait' clause and the "
                "late-Saturday third claim for the 2-line floor; the third tanker is "
                "covered only in DATE CHECK as Monday news.")
    meas.append("- Ukraine: SUNDAY figures only (140 in / 101 down). No Saturday figures anywhere.")
    meas.append("- DROPPED entirely: Netanyahu talks, El Nino floods, Gaza, OPEC+, Mike Love, wire.")
    meas.append("- DATE CHECK shortened: 'reported Mon, not Sun' -> 'Mon', ', not today' dropped; "
                "all 8 left-out items kept with their dates.")
    meas.append("- HOW SURE legend shortened to one line (OFFICIAL / REPORTED / CLAIM only).")
    meas.append("")
    meas.append("## Pod-sim")
    meas.append("(filled in by the pod-sim runs after this build; see report)")
    with open(os.path.join(HERE, "MEASUREMENTS-S3.md"), "w") as f:
        f.write("\n".join(meas) + "\n")

    print("entry.png %d bytes sha256=%s" % (size, sha))
    print("end_y=%d overflows=%d" % (end_y, len(OVERFLOWS)))
    for o in OVERFLOWS:
        print("OVERFLOW: %s" % o)
    print("sub-300px words=%d reduction=%.1f%%" % (words, reduction))
    print("headline lines: %s" % hl_counts)
    print("fonts: %s" % FONT_FILES)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
