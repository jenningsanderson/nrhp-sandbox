#!/usr/bin/env python3
"""MANUAL bespoke: Methodist Episcopal Church (87001839), Bozeman.
Read physical description + Photo p.1 (caption p.2: 121 South Willson,
looking NW, April 1987).
Evidence: three major parts - 1873 large one-story gable-roof brick portion
at corner W. Olive/S. Willson (original, Gothic Revival, pilasters marking
each bay terminated by Gothic finials), 1905 three-story square bell tower
(Lombard-inspired) with pyramidal roof + decorative finial, 1905-06 two-story
flat-roofed (north) addition. Two 10-panel double-door entrances on east
facade, tower entrance in brick architrave with tripartite tracery window
above, original entrance in small gable-roofed brick entryway protruding
from facade (1930s/stucco era), stained glass in large Gothic-arched openings
with pilasters between, round stained-glass rose window above entrance in
gable end (1906), tower windows narrow 1-over-1 in tall vertical openings,
north addition stained glass with Gothic-arched upper windows, stone/concrete
foundation, cedar-shingle main roof, built-up flat roofs, stucco sheathing
over entire exterior (1950s, with brick entrance/trim), one-story flat-roofed
brick office addition at rear (west).
Photo p.1 camera SE looking NW: south nave wall with 4 Gothic windows,
steep roof, entry porch, tower right with paired narrow windows, belfry
openings, steep pyramidal spire+finial, north addition arched row at right.
Footprint 39.1 x 28.2 m axis-aligned rectangle = whole complex; partition
into nave/tower/additions is interpretation (flagged). Plan coords x east,
y north. Nave south strip, tower east north of nave, north addition north
strip, NW flat block, west office strip. Heights: nave eave 6.8 ridge 11.2,
addition 8.6, tower belfry 13.6 spire finial 20.5 by photo proportion
(manifest area-default total 12.62 rejected, flagged).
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
 {'gersId':'42417ea9-0372-4b79-a4f7-eabc07287beb','version':1,
  'outline':[[-111.038903,45.677612],[-111.0394057,45.6776123],[-111.039406,45.6773573],[-111.0389033,45.677357],[-111.038903,45.677612]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001839", "42417ea9-0372-4b79-a4f7-eabc07287beb"
EAVE, RIDGE, TOTAL = 6.8, 12.0, 20.5
# nave x[-10,16.5] y[-14.11,-0.5]; tower x[14.5,19.56] y[-0.5,4.6]
# north addition x[-2,19.56] y[4.6,14.11]; NW block x[-19.56,-2] y[-0.5,14.11]
# west office x[-19.56,-10] y[-14.11,-0.5]

def S(x0, y0, x1, y1): return [x0, y0], [x1, y1]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(x0, x1, y0, y1, h, mat="wall"):
        for seg in [S(x0, y0, x1, y0), S(x1, y0, x1, y1), S(x1, y1, x0, y1), S(x0, y1, x0, y0)]:
            B.wall(seg[0], seg[1], h, mat, 0, 0)
            B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.06)    # stone/concrete foundation
    def flat_roof(x0, x1, y0, y1, h):
        g.quad("roof", P([x0, y0], h), P([x1, y0], h), P([x1, y1], h), P([x0, y1], h),
               u=6, v=4, normal=[0, 1, 0])
        for seg in [S(x0, y0, x1, y0), S(x1, y0, x1, y1), S(x1, y1, x0, y1), S(x0, y1, x0, y0)]:
            B.strip(seg[0], seg[1], h - 0.45, h + 0.18, "wall", 0.12)  # parapet
    # --- original nave (south)
    block(-10, 16.5, -14.11, -0.5, EAVE)
    ry = -7.3
    B.roof_quad("roof", ([-10.6, -14.7], EAVE - 0.1), ([17.1, -14.7], EAVE - 0.1),
                ([17.1, ry], RIDGE), ([-10.6, ry], RIDGE))
    B.roof_quad("roof", ([17.1, 0.1], EAVE - 0.1), ([-10.6, 0.1], EAVE - 0.1),
                ([-10.6, ry], RIDGE), ([17.1, ry], RIDGE))
    for x in (-10, 16.5):
        g.triangle("wall", P([x, -14.11], EAVE), P([x, -0.5], EAVE), P([x, ry], RIDGE))
    # south nave wall: 4 Gothic stained-glass windows, pilasters + finials between
    seg = S(-10, -14.11, 16.5, -14.11)
    for i, x in enumerate((-5.5, 0.5, 6.5, 12.5)):
        B.gothic(seg[0], seg[1], (x + 10) / 26.5, 1.55, 1.7, 5.9)
    for x in (-8.6, -2.5, 3.5, 9.5, 15.4):
        B.rect(seg[0], seg[1], (x + 10) / 26.5, 0.75, 0.7, EAVE, mat="wall", trim=False, mullions=0)
        p = [x, -14.35]; g.box("trim", [p[0], EAVE + 0.45, -p[1]], [0.34, 0.95, 0.34])  # finial
        g.box("trim", [p[0], EAVE + 1.05, -p[1]], [0.16, 0.35, 0.16])
    # east gable facade: rose window, Gothic window, gabled brick entry porch
    seg = S(16.5, -14.11, 16.5, -0.5)                         # y -14.11..-0.5
    def ate(y): return (y + 14.11) / 13.61
    B.disc(seg[0], seg[1], ate(ry), 2.3, 8.55, mat="accent", ring=True, seg=18)
    for k in range(4):                                        # rose tracery spokes
        B.rect(seg[0], seg[1], ate(ry) + (k - 1.5) * 0.045, 0.09, 7.6, 9.5,
               mat="trim", trim=False, mullions=0)
    B.gothic(seg[0], seg[1], ate(-3.2), 1.4, 1.7, 5.7)
    B.gothic(seg[0], seg[1], ate(-11.4), 1.4, 1.7, 5.7)
    # protruding gabled entryway centred ry
    block(16.5, 18.3, ry - 1.7, ry + 1.7, 3.6)
    B.roof_quad("roof", ([18.55, ry - 1.95], 3.6), ([18.55, ry], 4.85),
                ([16.3, ry], 4.85), ([16.3, ry - 1.95], 3.6))
    B.roof_quad("roof", ([18.55, ry], 4.85), ([18.55, ry + 1.95], 3.6),
                ([16.3, ry + 1.95], 3.6), ([16.3, ry], 4.85))
    g.triangle("wall", P([18.3, ry - 1.7], 3.6), P([18.3, ry + 1.7], 3.6), P([18.3, ry], 4.85))
    seg = S(18.3, ry - 1.7, 18.3, ry + 1.7)
    B.door(seg[0], seg[1], 0.5, w=1.7, h0=0.35, h1=2.85, double=True, transom=False)
    B.steps(seg[0], seg[1], 0.5, w=2.3, top=0.35, n=3)
    # --- bell tower (east, north of nave)
    block(14.5, 19.56, -0.5, 4.6, 13.6)
    for seg in [S(14.5, -0.5, 19.56, -0.5), S(19.56, -0.5, 19.56, 4.6),
                S(19.56, 4.6, 14.5, 4.6), S(14.5, 4.6, 14.5, -0.5)]:
        B.strip(seg[0], seg[1], 4.35, 4.6, "trim", 0.1)       # string courses
        B.strip(seg[0], seg[1], 8.7, 8.95, "trim", 0.1)
        B.strip(seg[0], seg[1], 13.32, 13.6, "wall", 0.14)    # Lombard corbel band
    # corner buttress/pilaster strips
    for x, y in [(14.5, -0.5), (19.56, -0.5), (19.56, 4.6), (14.5, 4.6)]:
        g.box("wall", [x, 6.8, -y], [0.65, 13.6, 0.65])
    # tower east face: arched entrance, tripartite window, paired narrow windows, belfry
    seg = S(19.56, -0.5, 19.56, 4.6)
    def att(y): return (y + 0.5) / 5.1
    B.arch(seg[0], seg[1], att(2.05), 1.75, 0.3, 3.35)
    B.rect(seg[0], seg[1], att(2.05), 1.7, 3.65, 4.25, mullions=2)   # tripartite tracery
    for y in (1.35, 2.75):
        B.rect(seg[0], seg[1], att(y), 0.55, 5.6, 8.3, mullions=0)
        B.rect(seg[0], seg[1], att(y), 0.55, 9.5, 11.55, mullions=0)
    for y in (0.75, 2.05, 3.35):                                      # belfry openings
        B.arch(seg[0], seg[1], att(y), 0.62, 12.05, 13.25)
    # tower south face paired windows + belfry
    seg = S(14.5, -0.5, 19.56, -0.5)
    for x in (16.3, 17.8):
        B.rect(seg[0], seg[1], (x - 14.5) / 5.06, 0.55, 5.6, 8.3, mullions=0)
        B.rect(seg[0], seg[1], (x - 14.5) / 5.06, 0.55, 9.5, 11.55, mullions=0)
    for x in (15.7, 17.05, 18.4):
        B.arch(seg[0], seg[1], (x - 14.5) / 5.06, 0.62, 12.05, 13.25)
    # pyramidal spire + finial
    corners = [[14.15, -0.85], [19.91, -0.85], [19.91, 4.95], [14.15, 4.95]]
    for i in range(4):
        g.triangle("roof", P(corners[i], 13.6), P(corners[(i + 1) % 4], 13.6),
                   P([17.03, 2.05], 19.7))
    g.box("accent", [17.03, 20.05, -2.05], [0.14, 0.95, 0.14])
    g.box("accent", [17.03, 20.25, -2.05], [0.62, 0.13, 0.13])
    # --- north addition (2-story flat roof, east arched row)
    block(-2, 19.56, 4.6, 14.11, 8.6); flat_roof(-2, 19.56, 4.6, 14.11, 8.6)
    seg = S(19.56, 4.6, 19.56, 14.11)
    for y in (6.3, 8.6, 10.9, 13.0):
        B.gothic(seg[0], seg[1], (y - 4.6) / 9.51, 1.25, 4.9, 7.9)
        B.rect(seg[0], seg[1], (y - 4.6) / 9.51, 1.1, 1.4, 3.4, mullions=1)
    seg = S(-2, 14.11, 19.56, 14.11)                          # north wall
    for x in (1.5, 6.0, 10.5, 15.0):
        B.gothic(seg[0], seg[1], (x + 2) / 21.56, 1.25, 4.9, 7.9)
        B.rect(seg[0], seg[1], (x + 2) / 21.56, 1.1, 1.4, 3.4, mullions=1)
    # --- NW flat block (chapel/parlors massing within footprint)
    block(-19.56, -2, -0.5, 14.11, 7.6); flat_roof(-19.56, -2, -0.5, 14.11, 7.6)
    seg = S(-19.56, 14.11, -2, 14.11)
    for x in (-16, -11, -6):
        B.rect(seg[0], seg[1], (x + 19.56) / 17.56, 1.2, 3.6, 6.4, mullions=1)
        B.rect(seg[0], seg[1], (x + 19.56) / 17.56, 1.2, 1.2, 2.9, mullions=1)
    seg = S(-19.56, -0.5, -19.56, 14.11)
    for y in (3.5, 8.5):
        B.rect(seg[0], seg[1], (y + 0.5) / 14.61, 1.2, 3.6, 6.4, mullions=1)
    # --- west office addition (1-story flat, rear of nave)
    block(-19.56, -10, -14.11, -0.5, 4.2); flat_roof(-19.56, -10, -14.11, -0.5, 4.2)
    seg = S(-19.56, -14.11, -10, -14.11)
    for x in (-17.5, -14.5, -11.8):
        B.rect(seg[0], seg[1], (x + 19.56) / 9.56, 1.15, 1.35, 3.15, mullions=1)
    seg = S(-19.56, -14.11, -19.56, -0.5)
    B.door(seg[0], seg[1], 0.5, w=1.0, h0=0.25, h1=2.45, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Methodist Episcopal Church", GERS, B,
                [0.89, 0.85, 0.77, 1], [0.36, 0.33, 0.30, 1], [0.24, 0.30, 0.46, 1],
                EAVE, TOTAL,
                "Manual bespoke from description+Photo p.1 viewed (looking NW). Stucco "
                "Gothic Revival nave, pilasters/finials, Gothic stained glass, rose window, "
                "gabled entry porch, 3-story square Lombard tower pyramidal spire+finial, "
                "2-story flat north addition arched row, west office addition. Footprint "
                "39.1x28.2m whole complex, partition interpreted/flagged. Nave eave 6.8 "
                "ridge 12.0 spire finial 20.5 by photo (manifest 12.62 rejected). "
                "No generator, no photo textures.",
                texture="stucco")
