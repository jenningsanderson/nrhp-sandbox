#!/usr/bin/env python3
"""MANUAL bespoke: Virgelle Mercantile (97000315), 1912.
Read S7 + Photos pp.1,3,5,7,9,11,13,15,17,19,21,25,27,29 (captions even).
Matched Overture footprint is the Mercantile only (OSM name), so the State
Bank (south), icehouse and barn in the nomination are NOT modeled here.
Evidence: blocky 2-story store, pressed tin painted gray patterned as cut
stone, west primary facade, storefront w/ paired 3/4-glass doors between
engaged turned columns, large display glass w/ amber transoms, added 1-story
front porch (shed roof, turned columns, lattice), 3 upper windows w/ wooden
awnings, pressed-metal shell/dentil cornice, crowning sign panel
'GENERAL MERCHANDISE' (lettering omitted, blank panel), side 2/2 windows
singly/in pairs, octagonal porch one side rear, garage/storage + porch the
other side, east rear single windows + basement doors, exposed foundation.
FOOTPRINT FLAG (MAJOR): Overture rectangle 12.1m E-W x 19.9m N-S, but photo
p.3 west facade is the SHORT end (~12m, 3 windows) and pp.7/21 sides are the
long (~20m) elevations: footprint axes appear transposed. Model keeps the
12.1x19.9 dimensions and centroid but orients depth E-W, facade west.
Heights: cornice 8.3m, sign panel top 9.0m (manifest class-default 9.0 kept
as total; photo proportion vs 12.1m facade).
Plan: x east (facade x=-9.95), y north, facade width y -6.05..6.05.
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
 {'gersId':'f4ce56cd-7660-4a2a-aebf-f0d71ddfc257','version':1,
  'outline':[[-110.2492719,48.0148925],[-110.2494338,48.0148946],[-110.2494389,48.0147142],[-110.249277,48.0147122],[-110.2492719,48.0148925]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "97000315", "f4ce56cd-7660-4a2a-aebf-f0d71ddfc257"
X0, X1, Y0, Y1 = -9.95, 9.95, -6.05, 6.05
CORNICE, TOP = 8.3, 9.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = (0, 0); g = B.g
    front = ([X0, Y0], [X0, Y1]); rear = ([X1, Y1], [X1, Y0])
    north = ([X0, Y1], [X1, Y1]); south = ([X1, Y0], [X0, Y0])
    for seg in (front, rear, north, south):
        B.wall(seg[0], seg[1], CORNICE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)          # cement foundation
    # flat/low roof behind parapet + parapet cap strips
    g.quad("roof", P([X0, Y0], 8.05), P([X1, Y0], 8.05), P([X1, Y1], 8.05),
           P([X0, Y1], 8.05), u=6, v=4, normal=[0, 1, 0])
    for seg in (north, south, rear):
        B.strip(seg[0], seg[1], 8.05, CORNICE, "wall", 0.10)
    # front cornice: dentil row + crowning blank sign panel + end brackets
    B.strip(front[0], front[1], 7.85, 8.08, "trim", 0.16)
    for i in range(26):
        B.poly(front[0], front[1], (i + 0.5) / 26, 0.22,
               [(-.5, 7.88), (.5, 7.88), (.5, 8.08), (-.5, 8.08)], "wall", 0.20)
    B.poly(front[0], front[1], 0.5, 9.6,
           [(-.5, 8.08), (.5, 8.08), (.5, TOP), (-.5, TOP)], "wall", 0.14)
    B.poly(front[0], front[1], 0.5, 8.6,
           [(-.5, 8.28), (.5, 8.28), (.5, 8.82), (-.5, 8.82)], "trim", 0.18)
    for t in (0.04, 0.96):  # ornamental end brackets
        B.poly(front[0], front[1], t, 0.5,
               [(-.5, 7.45), (.5, 7.45), (.5, 8.1), (-.5, 8.1)], "trim", 0.18)
    # blank name band above porch (VIRGELLE MERCANTILE lettering omitted)
    B.poly(front[0], front[1], 0.5, 10.4,
           [(-.5, 4.55), (.5, 4.55), (.5, 5.15), (-.5, 5.15)], "trim", 0.10)
    # upper front: 3 windows with wooden shed awnings (photo p.3)
    for t in (0.22, 0.5, 0.78):
        B.rect(front[0], front[1], t, 1.05, 5.55, 7.35, mullions=0)
        y = Y0 + (Y1 - Y0) * t
        B.roof_quad("roof", ([X0 - 0.75, y - 0.75], 7.42), ([X0 - 0.75, y + 0.75], 7.42),
                    ([X0, y + 0.75], 7.78), ([X0, y - 0.75], 7.78))
    # storefront: paired doors centre, display glass + amber transom each side
    B.door(front[0], front[1], 0.5, w=1.7, h0=0.18, h1=2.75, double=True, transom=True)
    for t in (0.20, 0.80):
        B.rect(front[0], front[1], t, 3.6, 0.85, 2.75, mullions=2)
        B.poly(front[0], front[1], t, 3.6,
               [(-.5, 2.85), (.5, 2.85), (.5, 3.35), (-.5, 3.35)], "trim", 0.09)
        B.poly(front[0], front[1], t, 3.6,
               [(-.5, 0.18), (.5, 0.18), (.5, 0.80), (-.5, 0.80)], "wall", 0.08)
    for t in (0.365, 0.635):  # engaged turned columns flanking doors
        y = Y0 + (Y1 - Y0) * t
        B.column(X0 - 0.18, y, 0.15, 3.45, r=0.11)
    # added front porch: shed roof, 6 turned columns, lattice railing + frieze
    PX = X0 - 2.3
    B.roof_quad("roof", ([PX, Y0 - 0.25], 3.18), ([PX, Y1 + 0.25], 3.18),
                ([X0, Y1 + 0.25], 3.85), ([X0, Y0 - 0.25], 3.85))
    porch_front = ([PX, Y0], [PX, Y1])
    B.strip(porch_front[0], porch_front[1], 2.92, 3.18, "trim", 0.05)
    B.strip(porch_front[0], porch_front[1], 2.55, 2.92, "trim", 0.02)  # lattice frieze
    for i in range(7):
        y = Y0 + i * (Y1 - Y0) / 6
        B.column(PX, y, 0.12, 3.0, r=0.09)
    for i in range(6):  # lattice railing panels (centre bay open at doors)
        if i in (2, 3):
            continue
        t = (i + 0.5) / 6
        B.poly(porch_front[0], porch_front[1], t, 1.75,
               [(-.5, 0.15), (.5, 0.15), (.5, 1.18), (-.5, 1.18)], "trim", 0.03)
        for k in range(4):
            B.disc(porch_front[0], porch_front[1], t + (k - 1.5) * 0.028, 0.16, 0.6,
                   "accent", 0.06, seg=4)
    B.box("trim", PX - 0.3, X0, Y0 - 0.2, Y1 + 0.2, 0, 0.14)  # boardwalk/deck
    B.steps(porch_front[0], porch_front[1], 0.5, w=2.2, top=0.14, n=1)
    # sides: 2/2 windows singly and in pairs, both floors (pp.7,17,21)
    for seg, name in ((south, "south"), (north, "north")):
        for t in (0.16, 0.38, 0.62, 0.86):
            B.rect(seg[0], seg[1], t, 0.95, 5.5, 7.3, mullions=0)
        for t in (0.14, 0.34):
            B.rect(seg[0], seg[1], t, 0.95, 1.15, 3.0, mullions=0)
    # south rear: two doors onto octagonal porch (1981, elevated, lattice)
    for t in (0.60, 0.78):
        B.door(south[0], south[1], t, w=0.95, h0=1.05, h1=3.15, transom=False)
    cx, cy, R = 4.2, Y0 - 2.1, 2.35
    oct_pts = [[cx + R * math.cos(math.pi / 8 + i * math.pi / 4),
                cy + R * math.sin(math.pi / 8 + i * math.pi / 4)] for i in range(8)]
    B.c = (cx, cy)
    for i in range(8):
        a, bb = oct_pts[i], oct_pts[(i + 1) % 8]
        B.wall(a, bb, 2.0, "trim", 1.12, 0)        # lattice railing band
        B.wall(a, bb, 1.12, "wall", 0.55, 0)       # apron below deck
        B.column(a[0], a[1], 0.1, 3.55, r=0.08)
        g.triangle("roof", P(a, 3.62), P(bb, 3.62), P([cx, cy], 4.45))
    B.c = (0, 0)
    g.cylinder("trim", [cx, 1.02, -cy], R * 0.92, 0.10, segments=8)  # deck
    for dx in (-1.6, 1.6):  # stilts
        B.column(cx + dx, cy - 1.2, 0, 1.0, r=0.09, square=True)
    # north: 1-story shed-roof garage/storage near front + rear seating porch
    B.box("wall", -8.6, -1.5, Y1, Y1 + 3.1, 0, 2.75)
    B.roof_quad("roof", ([-8.85, Y1 + 3.35], 2.78), ([-1.25, Y1 + 3.35], 2.78),
                ([-1.25, Y1], 3.45), ([-8.85, Y1], 3.45))
    gar = ([-8.6, Y1 + 3.1], [-1.5, Y1 + 3.1])
    B.poly(gar[0], gar[1], 0.32, 2.6, [(-.5, 0.1), (.5, 0.1), (.5, 2.35), (-.5, 2.35)],
           "accent", 0.06)                                   # garage opening
    B.door(gar[0], gar[1], 0.78, w=0.95, h0=0.1, h1=2.2, transom=False)
    for x in (2.2, 4.6, 7.0, 9.2):  # rear porch columns + shed roof, north
        B.column(x, Y1 + 2.2, 0.1, 2.85, r=0.08)
    B.roof_quad("roof", ([0.8, Y1 + 2.45], 2.9), ([9.7, Y1 + 2.45], 2.9),
                ([9.7, Y1], 3.5), ([0.8, Y1], 3.5))
    porch_n = ([0.8, Y1 + 2.2], [9.7, Y1 + 2.2])
    B.strip(porch_n[0], porch_n[1], 0.15, 1.0, "trim", 0.03)
    # east rear: single windows each floor, basement pair doors, exposed base
    B.rect(rear[0], rear[1], 0.5, 0.95, 5.5, 7.3, mullions=0)
    B.rect(rear[0], rear[1], 0.5, 0.95, 1.6, 3.4, mullions=0)
    B.door(rear[0], rear[1], 0.5, w=1.5, h0=0.05, h1=1.35, double=True, transom=False)
    B.strip(rear[0], rear[1], 0, 1.45, "trim", 0.05)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Virgelle Mercantile and Virgelle State Bank", GERS, B,
                [0.52, 0.53, 0.52, 1], [0.38, 0.36, 0.34, 1], [0.16, 0.20, 0.24, 1],
                CORNICE, TOP,
                "Manual bespoke from S7+Photos pp.1-29 odd viewed. Mercantile only "
                "(matched footprint); bank/icehouse/barn not modeled. Gray pressed "
                "tin, west storefront+added lattice porch, 3 upper windows w/ "
                "awnings, dentil cornice, blank sign panels (lettering omitted), "
                "octagonal side porch, garage/porch other side. Footprint axes "
                "appear transposed vs photos - depth oriented E-W, flagged. "
                "No generator, no photo textures.", texture="ashlar")
