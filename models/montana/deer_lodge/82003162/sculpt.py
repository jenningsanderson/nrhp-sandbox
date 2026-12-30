#!/usr/bin/env python3
"""MANUAL bespoke: Washoe Theater (82003162), 1931/36, B. Marcus Priteca.
Read S7 + Photos p.1 exterior (pp.3-17 interiors, viewed, not modeled).
Evidence: auditorium 2-story (tall) block, entry/office 1-story, striated
red brick, sawtooth parapet above office/entry courts, two-story section
divided by white panels in three sets (photo: 3 tall panels per set,
central set shorter w/ brick corbelling pendants below, three flattened
pointed arches framing fire-exit doors beneath it, niches/slits beneath
outer sets, diamond ornaments in frieze), marquee (present differs from
1936), glass doors enclosing former open roofed court, foyer N-S full
width, auditorium east of foyer. Photo p.1 looking east: entry/marquee/
stepped sign tower + vertical blade sign at west end of south (Main St)
facade, auditorium panels east along south wall, church spire at right is
NOT part of subject.
Footprint polygon 37.7m along south edge x ~38m deep w/ NW notch; walls
follow polygon. Local u east along south edge, v north inward, origin
footprint pt2. Split: low entry/office u<13.5, tall auditorium u>=13.5.
Heights by photo proportion: low parapet 6.1 (sawtooth to 6.55),
auditorium parapet 11.4, blade sign top 13.6. Overture ML 5.83m rejected
as main-block-underestimate (flagged). Lettering omitted (blank sign).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'1167efa6-6dda-4767-aba4-9734c4da48d3','version':2,
  'outline':[[-112.9530979,46.1280004],[-112.9532475,46.1280243],[-112.9533618,46.1276814],[-112.9530606,46.1276332],[-112.9530689,46.1276083],[-112.9528953,46.1275805],[-112.952784,46.1279143],[-112.9530555,46.1279578],[-112.9530888,46.1278578],[-112.9532116,46.1278774],[-112.9532022,46.1279056],[-112.9531332,46.1278946],[-112.9530979,46.1280004]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82003162", "1167efa6-6dda-4767-aba4-9734c4da48d3"
EU = (0.9551, -0.2962); EV = (0.2962, 0.9551); ORIGIN = (-22.4, -12.42)
LOW, TALL, SIGN = 6.1, 11.4, 13.6
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
# footprint polygon in local uv (from Overture ring, see header)
POLY = [(9.0, 39.7), (-2.8, 38.8), (0.0, 0.0), (23.8, 1.8), (24.0, -1.0),
        (37.7, 0.0), (35.0, 37.8), (13.5, 36.2), (14.3, 24.9), (4.7, 24.1),
        (4.4, 27.3), (9.9, 27.7)]

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(18, 18); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    # perimeter walls following footprint; height by segment position
    for i in range(len(POLY)):
        (u0, v0), (u1, v1) = POLY[i], POLY[(i + 1) % len(POLY)]
        seg = S(u0, v0, u1, v1)
        # south front split at u=13.5 handled separately below (i==2,3,4)
        if i in (2, 3, 4):
            continue
        h = TALL if (u0 + u1) / 2 > 12 else (TALL if v0 > 30 else LOW + 2.2)
        if i == 1:  # west wall: foyer/auditorium side, tall behind low front
            h = TALL
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)
        B.strip(seg[0], seg[1], h - 0.42, h - 0.08, "trim", 0.10)  # coping band
    # south facade: low entry/office west, tall auditorium east (slight jog
    # in polygon at u~24 ignored, straightened to v=0 line, flagged)
    low_front, tall_front = S(0, 0, 13.5, 0), S(13.5, 0, 37.7, 0)
    B.wall(low_front[0], low_front[1], LOW, "wall", 0, 0)
    B.wall(tall_front[0], tall_front[1], TALL, "wall", 0, 0)
    for seg, h in ((low_front, LOW), (tall_front, TALL)):
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)
        B.strip(seg[0], seg[1], h - 0.42, h - 0.08, "trim", 0.10)
    # step wall between low and tall at u=13.5, v 0..10 (visible in photo)
    step = S(13.5, 10, 13.5, 0)
    B.wall(step[0], step[1], TALL, "wall", LOW - 0.4, 0)
    # flat roofs: tall block + low block (rectangles in uv, inside polygon)
    def roof_rect(u0, u1, v0, v1, h):
        g.quad("roof", P(T(u0, v0), h), P(T(u1, v0), h), P(T(u1, v1), h),
               P(T(u0, v1), h), u=8, v=8, normal=[0, 1, 0])
    roof_rect(13.7, 36.2, 0.3, 36.8, TALL - 0.35)
    roof_rect(0.3, 13.3, 0.3, 23.5, LOW - 0.3)
    roof_rect(0.2, 8.6, 28.0, 38.0, TALL - 0.35)
    # sawtooth parapet along low front + west return
    for i in range(15):
        u = 0.45 + i * 0.88
        B.poly(low_front[0], low_front[1], u / 13.5, 0.62,
               [(-.5, LOW - 0.05), (.5, LOW - 0.05), (0, LOW + 0.68)], "wall", 0.12)
    west_low = S(0, 9, 0, 0)
    for i in range(9):
        B.poly(west_low[0], west_low[1], (i + 0.5) / 9, 0.62,
               [(-.5, LOW - 0.05), (.5, LOW - 0.05), (0, LOW + 0.45)], "wall", 0.10)
    # white panel sets on tall south wall: 3 sets x 3, central shorter
    def panel(u, h0, h1):
        B.poly(tall_front[0], tall_front[1], (u - 13.5) / 24.2, 1.18,
               [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.09)
        for du in (-0.72, 0.72):  # brick pilaster strips flanking
            B.poly(tall_front[0], tall_front[1], (u + du - 13.5) / 24.2, 0.30,
                   [(-.5, h0 - 0.15), (.5, h0 - 0.15), (.5, h1 + 0.25), (-.5, h1 + 0.25)],
                   "wall", 0.16)
        B.disc(tall_front[0], tall_front[1], (u - 13.5) / 24.2, 0.42, 10.85,
               "trim", 0.10, seg=4)  # frieze diamond
    for u in (17.2, 18.9, 20.6):
        panel(u, 3.9, 10.35)
    for u in (24.2, 25.9, 27.6):
        panel(u, 5.15, 10.35)
        # corbelling pendants below central set
        B.poly(tall_front[0], tall_front[1], (u - 13.5) / 24.2, 1.18,
               [(-.5, 5.1), (.5, 5.1), (0, 4.15)], "wall", 0.14)
    for u in (31.2, 32.9, 34.6):
        panel(u, 3.9, 10.35)
    # niches/slits beneath outer sets; three flattened pointed-arch exits centre
    for u in (16.2, 21.6, 30.2, 35.6):
        B.poly(tall_front[0], tall_front[1], (u - 13.5) / 24.2, 0.34,
               [(-.5, 0.8), (.5, 0.8), (.5, 3.1), (-.5, 3.1)], "accent", 0.08)
    for u in (24.2, 25.9, 27.6):
        B.gothic(tall_front[0], tall_front[1], (u - 13.5) / 24.2, 1.05, 0.12, 3.15)
    # entry: glass doors under marquee, poster cases, office windows west
    B.door(low_front[0], low_front[1], 8.6 / 13.5, w=2.6, h0=0.12, h1=2.85,
           double=True, transom=True)
    for u in (5.6, 11.4):
        B.rect(low_front[0], low_front[1], u / 13.5, 1.05, 0.85, 2.7, mullions=0)
        B.disc(low_front[0], low_front[1], u / 13.5, 0.5, 1.25, "trim", 0.11, seg=12)
    for u in (1.6, 3.4):
        B.rect(low_front[0], low_front[1], u / 13.5, 1.1, 1.1, 3.1, mullions=1)
    B.door(low_front[0], low_front[1], 0.35 / 13.5, w=0.95, h0=0.12, h1=2.6, transom=False)
    # marquee: projecting canopy w/ fascia bands, stepped sign tower behind
    mc = T(8.6, -1.55)
    g.box("trim", [mc[0], 3.85, -mc[1]], [7.6, 1.15, 3.1], yaw=yaw)
    g.box("accent", [mc[0], 3.22, -mc[1]], [7.9, 0.18, 3.35], yaw=yaw)
    mf = S(4.8, -3.12, 12.4, -3.12)
    for h0, h1 in ((3.55, 3.72), (3.95, 4.12)):
        B.strip(mf[0], mf[1], h0, h1, "accent", 0.04)
    for i, (w, h) in enumerate([(6.4, 5.7), (5.1, 7.1), (3.8, 8.5), (2.5, 9.8)]):
        c = T(8.6, -0.55 - i * 0.12)
        g.box("trim", [c[0], (4.4 + h) / 2, -c[1]], [w, h - 4.4, 1.15], yaw=yaw)
        g.box("accent", [c[0], h - 0.09, -c[1]], [w + 0.22, 0.18, 1.3], yaw=yaw)
    # vertical blade sign at marquee east end (blank, lettering omitted)
    bc = T(13.1, -2.55)
    g.box("accent", [bc[0], (4.6 + SIGN) / 2, -bc[1]], [0.46, SIGN - 4.6, 1.95], yaw=yaw)
    g.box("trim", [bc[0], SIGN - 0.28, -bc[1]], [0.62, 0.55, 2.12], yaw=yaw)
    for i in range(6):  # pale letter blocks on broad E/W faces, no text
        for du in (-0.28, 0.28):
            c = T(13.1 + du, -2.55)
            g.box("trim", [c[0], 12.35 - i * 1.28, -c[1]], [0.1, 0.78, 1.15], yaw=yaw)
    g.cylinder("trim", [bc[0], 4.05, -bc[1]], 0.42, 0.16, segments=16)  # clock disc hint
    # side/rear fenestration: sparse slits + stage door east, vents north
    east = S(37.7, 0, 35.0, 37.8)
    for t in (0.22, 0.5, 0.78):
        B.poly(east[0], east[1], t, 0.4, [(-.5, 4.2), (.5, 4.2), (.5, 8.6), (-.5, 8.6)],
               "accent", 0.08)
    B.door(east[0], east[1], 0.88, w=1.4, h0=0.12, h1=2.9, double=True, transom=False)
    north = S(35.0, 37.8, 13.5, 36.2)
    for t in (0.2, 0.45, 0.7, 0.9):
        B.rect(north[0], north[1], t, 1.0, 5.2, 8.2, mullions=1)
    west = S(-2.8, 38.8, 0, 0)
    for t in (0.18, 0.38, 0.58):
        B.rect(west[0], west[1], t, 1.0, 1.2, 3.2, mullions=1)
        B.rect(west[0], west[1], t, 0.9, 5.4, 8.0, mullions=0)
    # roof vents / stage-house bulkhead hints
    for (u, v) in [(20, 18), (28, 26), (33, 12)]:
        c = T(u, v); g.box("roof", [c[0], TALL - 0.05, -c[1]], [1.6, 0.75, 1.6], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Washoe Theater", GERS, B,
                [0.52, 0.30, 0.24, 1], [0.34, 0.32, 0.30, 1], [0.14, 0.17, 0.21, 1],
                TALL, SIGN,
                "Manual bespoke from S7+Photo p.1 exterior viewed (interiors "
                "pp.3-17 not modeled). Striated red brick, low entry/office w/ "
                "sawtooth parapet, marquee+stepped tower+blank blade sign, tall "
                "auditorium w/ 3x3 white panels (central shorter, corbel "
                "pendants, 3 pointed-arch exits), frieze diamonds. Heights by "
                "photo proportion; Overture ML 5.83m rejected, flagged. South "
                "jog straightened. No generator, no photo textures.",
                texture="brick")
