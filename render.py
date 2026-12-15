#!/usr/bin/env python3
"""Deny Everything: a golden retriever, an exploded cushion, zero remorse.

Deterministic editorial cartoon drawn with Pillow at 2x and downscaled.
No fonts, no external assets: the joke is carried by the picture alone.
"""
import math
import random
from PIL import Image, ImageDraw

S = 2                      # supersample factor
W = H = 1024
INK = (43, 33, 24)
CREAM = (250, 238, 214)
WALL = (246, 226, 188)
SPOT = (252, 214, 141)
FLOOR = (222, 178, 128)
RUG = (216, 96, 78)
RUG_D = (188, 72, 60)
TEAL = (31, 122, 120)
TEAL_L = (42, 157, 143)
TEAL_D = (22, 92, 94)
GOLD = (232, 163, 61)
GOLD_D = (201, 123, 45)
GOLD_L = (246, 196, 110)
MUZZLE = (253, 238, 205)
FLUFF = (255, 255, 252)
FLUFF_SH = (203, 216, 226)
BLUSH = (244, 150, 120)
PAD = (146, 84, 66)

img = Image.new("RGB", (W * S, H * S), WALL)
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(cx, cy, rx, ry, fill, outline=None, width=0):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill,
              outline=outline, width=int(sc(width)) if width else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=None, width=0):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=int(sc(width)) if width else 1)


def smooth(pts, closed=True, steps=14):
    """Catmull-Rom through pts -> dense polyline."""
    p = list(pts)
    if closed:
        ext = [p[-1]] + p + [p[0], p[1]]
    else:
        ext = [p[0]] + p + [p[-1]]
    out = []
    for i in range(len(ext) - 3):
        p0, p1, p2, p3 = ext[i:i + 4]
        for j in range(steps):
            t = j / steps
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t
                       + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                       + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)
                for k in (0, 1)))
    if closed:
        out.append(out[0])
    else:
        out.append(p[-1])
    return [(sc(x), sc(y)) for x, y in out]


def blob(pts, fill, outline=INK, width=6):
    poly = smooth(pts)
    d.polygon(poly, fill=fill)
    if outline:
        d.line(poly + [poly[0]], fill=outline, width=int(sc(width)),
               joint="curve")


def thick_line(pts, fill, width, outline=INK, ow=6):
    """A limb: ink under-stroke, colour over it, round joints."""
    line = smooth(pts, closed=False)
    if outline:
        d.line(line, fill=outline, width=int(sc(width + ow * 2)), joint="curve")
        for x, y in (line[0], line[-1]):
            r = sc((width + ow * 2) / 2)
            d.ellipse([x - r, y - r, x + r, y + r], fill=outline)
    d.line(line, fill=fill, width=int(sc(width)), joint="curve")
    for x, y in (line[0], line[-1]):
        r = sc(width / 2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def arc(cx, cy, rx, ry, a0, a1, fill=INK, width=6):
    d.arc(box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill,
          width=int(sc(width)))


def puff(cx, cy, r, seed=0, shadow=True):
    """One wad of stuffing: a cluster of small cotton lobes."""
    rng = random.Random(seed)
    lobes = []
    for _ in range(16):
        a = rng.uniform(0, math.tau)
        dist = r * 0.62 * math.sqrt(rng.uniform(0, 1))
        lobes.append((cx + math.cos(a) * dist,
                      cy + math.sin(a) * dist * 0.72,
                      r * rng.uniform(0.3, 0.46)))
    if shadow:
        for x, y, rr in lobes:
            ell(x, y + r * 0.12, rr, rr * 0.85, FLUFF_SH)
    for x, y, rr in lobes:
        ell(x, y, rr, rr * 0.88, FLUFF)
    for _ in range(4):  # fibre ticks
        x0 = cx + rng.uniform(-0.55, 0.4) * r
        y0 = cy + rng.uniform(-0.35, 0.35) * r
        d.line([sc(x0), sc(y0), sc(x0 + r * rng.uniform(0.16, 0.3)),
                sc(y0 + rng.uniform(-0.06, 0.06) * r)],
               fill=FLUFF_SH, width=max(2, int(sc(r * 0.04))))


# ---------------------------------------------------------------- room
d.rectangle(box(0, 0, W, 800), fill=WALL)
ell(512, 440, 392, 392, SPOT)                       # spotlight disc
d.rectangle(box(0, 800, W, H), fill=FLOOR)
d.line([sc(0), sc(800), sc(W), sc(800)], fill=INK, width=int(sc(5)))
for x in range(70, W, 150):                          # floor boards
    d.line([sc(x), sc(806), sc(x - 46), sc(H)], fill=(203, 158, 108),
           width=int(sc(4)))
ell(512, 918, 452, 96, RUG, outline=INK, width=6)    # rug
ell(512, 918, 392, 74, None, outline=RUG_D, width=7)
ell(512, 918, 318, 54, None, outline=(232, 140, 112), width=6)

# tilted picture frame, top right: the blast reached it too
fx, fy, fw, fh, ang = 838, 128, 150, 118, math.radians(9)
corners = []
for dx, dy in ((-fw/2, -fh/2), (fw/2, -fh/2), (fw/2, fh/2), (-fw/2, fh/2)):
    corners.append((fx + dx * math.cos(ang) - dy * math.sin(ang),
                    fy + dx * math.sin(ang) + dy * math.cos(ang)))
d.polygon([(sc(x), sc(y)) for x, y in corners], fill=(150, 96, 58),
          outline=INK, width=int(sc(6)))
inner = []
for dx, dy in ((-fw/2+16, -fh/2+16), (fw/2-16, -fh/2+16),
               (fw/2-16, fh/2-16), (-fw/2+16, fh/2-16)):
    inner.append((fx + dx * math.cos(ang) - dy * math.sin(ang),
                  fy + dx * math.sin(ang) + dy * math.cos(ang)))
d.polygon([(sc(x), sc(y)) for x, y in inner], fill=(178, 216, 220))
# tiny landscape in the frame: hill + sun, one fluff splat on the glass
ell(fx - 34, fy - 22, 17, 17, (250, 196, 84))
blob([(fx - 58, fy + 42), (fx - 20, fy + 2), (fx + 18, fy + 30),
      (fx + 58, fy + 6), (fx + 58, fy + 42)], (110, 168, 120), outline=None)
puff(fx + 42, fy - 34, 30, seed=41)

# ---------------------------------------------------------------- sofa
rrect(118, 348, 906, 756, 64, TEAL, outline=INK, width=7)      # back
rrect(150, 380, 874, 560, 48, TEAL_L)                          # back light
for x in (372, 652):                                           # seams
    d.line([sc(x), sc(386), sc(x), sc(700)], fill=TEAL_D,
           width=int(sc(6)))
for bx in (258, 512, 766):                                     # buttons
    for by in (452, 548):
        ell(bx, by, 10, 10, TEAL_D)
rrect(172, 676, 852, 856, 34, TEAL_D, outline=INK, width=7)    # seat base
for sx in (86, 798):                                           # arms
    rrect(sx, 552, sx + 140, 842, 46, TEAL, outline=INK, width=7)
    rrect(sx + 8, 536, sx + 132, 606, 34, TEAL_L, outline=INK, width=6)
    d.line([sc(sx + 26), sc(640), sc(sx + 26), sc(800)], fill=TEAL_D,
           width=int(sc(6)))
for lx in (196, 800):                                          # feet
    rrect(lx, 848, lx + 34, 892, 8, (120, 76, 44), outline=INK, width=5)

# ------------------------------------------------- the exploded cushion
# two torn halves flanking the dog, jagged burst seams facing him
def cushion_half(side):
    """A slumped cushion half, torn open at the corner nearest the dog."""
    cx, cy = 512 + side * 228, 748
    ang = math.radians(side * 13)
    hw, hh, cr = 150, 104, 44

    def rot(x, y):
        return (cx + x * math.cos(ang) - y * math.sin(ang),
                cy + x * math.sin(ang) + y * math.cos(ang))

    # rounded-rectangle outline in cushion space
    pts = []
    for ccx, ccy, a0 in ((hw - cr, -hh + cr, -90), (hw - cr, hh - cr, 0),
                         (-hw + cr, hh - cr, 90), (-hw + cr, -hh + cr, 180)):
        for i in range(7):
            a = math.radians(a0 + i * 15)
            pts.append(rot(ccx + cr * math.cos(a), ccy + cr * math.sin(a)))
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=TEAL_L)
    d.line([(sc(x), sc(y)) for x, y in pts] + [(sc(pts[0][0]), sc(pts[0][1]))],
           fill=INK, width=int(sc(7)), joint="curve")
    # piping inset + fabric stripes, in cushion space
    inset = [rot(x * 0.88, y * 0.84) for x, y in
             [(hw, -hh + cr), (hw, hh - cr), (-hw, hh - cr), (-hw, -hh + cr)]]
    for yy in (-38, 6, 50):
        a, b = rot(-hw + 26, yy), rot(hw - 70, yy)
        d.line([sc(a[0]), sc(a[1]), sc(b[0]), sc(b[1])],
               fill=(64, 178, 164), width=int(sc(13)))
    inner = -side  # toward the dog in cushion space
    # the tear: jagged white mouth burst through the top edge
    tear = [(118, -hh + 14), (66, -hh + 44), (104, -hh + 78),
            (44, -hh + 100), (78, -hh + 140), (8, -hh + 112),
            (-30, -hh + 148), (-58, -hh + 96), (-112, -hh + 118),
            (-96, -hh + 58), (-128, -hh + 30), (-64, -hh + 26),
            (-30, -hh + 6), (30, -hh + 30), (64, -hh + 2)]
    tpts = [rot(x, y) for x, y in tear]
    d.polygon([(sc(x), sc(y)) for x, y in tpts], fill=(214, 236, 228),
              outline=INK, width=int(sc(5)))
    # fabric flap folded back off the tear, toward the armrest
    flap = [rot(-inner * 96, -hh + 58), rot(-inner * 64, -hh + 26),
            rot(-inner * 140, -hh - 2), rot(-inner * 148, -hh + 40)]
    d.polygon([(sc(x), sc(y)) for x, y in flap], fill=TEAL, outline=INK,
              width=int(sc(6)))
    # stuffing erupting out of the tear
    for i, (lx, ly, rr) in enumerate([(0, -hh - 8, 52),
                                      (inner * 72, -hh + 34, 42),
                                      (-inner * 76, -hh + 40, 40),
                                      (inner * 24, -hh + 84, 38)]):
        x, y = rot(lx, ly)
        puff(x, y, rr, seed=100 + side * 10 + i)
cushion_half(-1)
cushion_half(1)
puff(300, 560, 52, seed=150)          # eruption behind his shoulders
puff(724, 560, 52, seed=151)

# stuffing mound the dog is enthroned on
for i, (x, y, r) in enumerate([(300, 842, 74), (412, 872, 88),
                               (512, 852, 96), (612, 872, 88),
                               (724, 842, 74)]):
    puff(x, y, r, seed=200 + i)

# ---------------------------------------------------------------- dog
# tail curling round his left, feathered tip, fluff caught in it
blob([(378, 748), (272, 792), (214, 856), (252, 880), (224, 908),
      (316, 922), (392, 876), (404, 800)], GOLD_D, width=6)
blob([(300, 826), (240, 872), (300, 900), (368, 862)], GOLD_L, outline=None)
puff(262, 852, 34, seed=301)

# body: proud pear, chest out
blob([(512, 452), (626, 486), (682, 610), (676, 760), (592, 838),
      (432, 838), (348, 760), (342, 610), (398, 486)], GOLD, width=7)
for side in (-1, 1):                                          # haunches
    ell(512 + side * 140, 748, 80, 104, GOLD, outline=INK, width=6)
blob([(512, 516), (578, 576), (586, 700), (544, 812), (480, 812),
      (438, 700), (446, 576)], MUZZLE, outline=None)          # chest
arc(512, 566, 58, 30, 25, 155, fill=(232, 208, 168), width=6)

# hind paws splayed either side, planted in the fluff
for side in (-1, 1):
    px = 512 + side * 196
    ell(px, 884, 76, 42, GOLD, outline=INK, width=6)
    ell(px + side * 8, 892, 52, 30, GOLD_L)
    for t in (-1, 0, 1):
        arc(px + t * 32, 884, 13, 20, 250, 110, width=5)

# front leg planted possessively on the left cushion half
thick_line([(434, 600), (398, 716), (400, 822)], GOLD, 62)
ell(398, 848, 56, 36, GOLD_L, outline=INK, width=6)
for t in (-1, 0, 1):
    arc(398 + t * 30, 850, 12, 18, 250, 110, width=5)

# raised paw, palm out: "no further questions"
thick_line([(606, 588), (700, 566), (742, 478)], GOLD, 64)
ell(756, 424, 56, 68, GOLD_L, outline=INK, width=7)           # paw
ell(756, 442, 30, 34, PAD)                                    # main pad
for dx, dy in ((-36, -34), (-12, -48), (14, -48), (38, -32)):
    ell(756 + dx, 424 + dy, 13, 17, PAD)                      # toe beans
puff(716, 486, 30, seed=302)                                  # fluff on wrist

# ears first (behind the head): broad, silky, feathered
for side in (-1, 1):
    def EX(x, side=side):
        return 512 + side * (512 - x) if side > 0 else x
    pts = [(400, 214), (322, 272), (302, 404), (332, 478), (364, 442),
           (390, 490), (420, 434), (428, 320)]
    blob([(EX(x), y) for x, y in (pts if side < 0 else pts[::-1])],
         GOLD_D, width=7)
    for i in range(3):
        arc(512 + side * 150, 330 + i * 54, 36, 46,
            250 if side < 0 else 200, 60 if side < 0 else 20,
            fill=(172, 100, 36), width=6)

# head, chin high
blob([(512, 182), (644, 214), (692, 330), (642, 452), (548, 504),
      (476, 504), (382, 452), (332, 330), (380, 214)], GOLD, width=7)
ell(512, 268, 126, 82, GOLD_L)                                # forehead light

# muzzle
blob([(512, 340), (608, 366), (620, 438), (556, 492), (468, 492),
      (404, 438), (416, 366)], MUZZLE, width=6)
ell(512, 382, 46, 32, INK)                                    # nose
ell(496, 370, 15, 9, (255, 255, 255))                         # nose shine
d.line([sc(512), sc(412), sc(512), sc(436)], fill=INK, width=int(sc(6)))
# smug, lopsided smile: calm, certain, faintly pleased with himself
arc(478, 424, 38, 30, 10, 120, width=7)
arc(554, 414, 44, 36, 30, 168, width=7)
# eyes: big, round, glancing up and away -- who, me?
for side in (-1, 1):
    ex = 512 + side * 86
    ell(ex, 324, 29, 35, (255, 255, 255), outline=INK, width=5)
    ell(ex - 9, 316, 15, 19, INK)                             # pupil averted
    ell(ex - 14, 308, 5, 6, (255, 255, 255))
    arc(ex, 318, 33, 38, 195, 345, width=8)                   # upper lash
    arc(ex, 258 if side > 0 else 248, 42, 28, 200, 340, width=8)  # brows
ell(394, 428, 30, 17, BLUSH)                                  # blush
ell(630, 428, 30, 17, BLUSH)

# the toupee: a drift of stuffing settled squarely on his head
puff(452, 200, 54, seed=401)
puff(536, 176, 66, seed=402)
puff(612, 206, 46, seed=403)
puff(656, 300, 34, seed=405)
puff(512, 486, 30, seed=404)                                  # chin fluff

# ------------------------------------------------------- fluff everywhere
airborne = [(150, 210, 40), (238, 128, 30), (330, 84, 24), (700, 92, 26),
            (792, 262, 34), (884, 420, 42), (132, 430, 38), (96, 640, 34),
            (928, 636, 36), (660, 150, 22), (386, 140, 20)]
for i, (x, y, r) in enumerate(airborne):
    puff(x, y, r, seed=500 + i)
for i, (x, y, r) in enumerate([(138, 932, 62), (282, 966, 54),
                               (742, 966, 54), (886, 932, 62),
                               (512, 976, 50)]):
    puff(x, y, r, seed=600 + i)                               # floor drifts
puff(156, 540, 40, seed=700)                                  # on the arms
puff(868, 540, 40, seed=701)
# a few lone feathers of stuffing still falling
rng = random.Random(7)
for _ in range(26):
    x, y = rng.uniform(70, 954), rng.uniform(60, 330)
    if 330 < x < 694 and 150 < y < 560:
        continue
    ell(x, y, rng.uniform(7, 13), rng.uniform(4, 7), FLUFF,
        outline=FLUFF_SH, width=2)

out = img.resize((W, H), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png", out.size)
