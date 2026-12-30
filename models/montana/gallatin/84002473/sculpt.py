#!/usr/bin/env python3
"""MANUAL bespoke: Spieth and Krug Brewery / Union Hall (84002473), Bozeman.
Read S7 + Photos pp.1,3,5 (captions 2,4,6; front looking south, rear looking
north, cornice detail). Evidence: lofty 2-story brick, red brick 1st floor /
yellow brick 2nd (added during construction), stone foundation, decorative
metal cornice full length (1883, Nevitt Bros), balcony cast-iron railing
between two 2nd-floor doorways, arched 2nd-floor 1/1 windows soldier-brick
arches stone keystones/springing stones/sills, doors semicircular arches
fan transoms; 1st floor 3 doors (2 large arched under upper doors, square
east door), double windows transom lights cast-iron 'Bozeman Foundry' column
dividers; west brick-and-glass stairwell annex (photo p.1 right, sloped
roof); east alley facade 2 upper arched windows, one to fire escape; front
section 2 stories, tall 1-story rear addition full width much greater depth.
Photo p.1: 8 upper openings (6 windows + 2 doors), facade ~1.7x its height.
FOOTPRINT FLAG (MAJOR): Overture polygon is 7.5m wide x 22.2m deep - about
half the evidence facade width; 8 arched openings cannot fit 7.5m. Model is
evidence form 15.6m wide x 22m deep centred on footprint centroid, front at
footprint north edge; it overhangs the GERS polygon E/W. Depth retained.
Heights: eave/parapet 8.6, cornice top 9.4 by photo proportion (lofty
stories); manifest area-default 5.0/5.0 rejected, flagged."""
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
 {'gersId':'f20e4adb-f1cf-4ec8-b7cc-0bbdcd29248a','version':1,
  'outline':[[-111.0331026,45.679193],[-111.0330964,45.6789945],[-111.0329994,45.6789952],[-111.0330052,45.6791951],[-111.0331026,45.679193]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "84002473", "f20e4adb-f1cf-4ec8-b7cc-0bbdcd29248a"
EAVE, TOTAL = 8.6, 9.4
HW = 7.8  # half width, evidence form

def block(B, x0, x1, y0, y1, h, mat="wall", h0=0.0, off=0.0):
    for a, b in [([x0,y0],[x0,y1]),([x0,y1],[x1,y1]),([x1,y1],[x1,y0]),([x1,y0],[x0,y0])]:
        B.wall(a, b, h, mat, h0, off)

def build():
    pts, b = footprint(GERS); B = Builder(pts)
    # front 2-story section y 2..11, yellow brick; red-brick ground overlay front
    block(B, -HW, HW, 2.0, 11.0, EAVE)
    north = ([-HW, 11.0], [HW, 11.0])
    B.strip(north[0], north[1], 0, 4.35, "accent", 0.05)   # red 1st floor
    B.strip(north[0], north[1], 4.35, 4.55, "trim", 0.09)  # stone band
    B.strip(north[0], north[1], 0, 0.5, "trim", 0.08)      # stone foundation
    # flat roof behind parapet
    B.g.quad("roof", P([-HW, 2], 8.45), P([HW, 2], 8.45), P([HW, 11], 8.45),
             P([-HW, 11], 8.45), u=6, v=4, normal=[0, 1, 0])
    # decorative metal cornice: stepped dark bands + dentils + brackets (front)
    for h0, h1, off in [(8.55, 8.8, 0.22), (8.8, 9.1, 0.38), (9.1, TOTAL, 0.28)]:
        B.strip(north[0], north[1], h0, h1, "accent", off)
    for i in range(36):
        B.rect(north[0], north[1], (i+0.5)/36, 0.2, 8.82, 9.08,
               mat="trim", trim=False, mullions=0)
    for x in (-7.4, -3.7, 0, 3.7, 7.4):  # cornice brackets
        B.rect(north[0], north[1], (x+HW)/(2*HW), 0.42, 8.15, 8.85,
               mat="accent", trim=False, mullions=0)
    for a, bb in [([HW, 11], [HW, 2]), ([-HW, 2], [-HW, 11])]:  # side parapets
        B.strip(a, bb, 8.55, 9.15, "accent", 0.18)
    # upper floor: 8 openings, doors at positions 2 and 5 (0-based from west)
    xs = [-6.55 + i*1.87 for i in range(8)]
    for i, x in enumerate(xs):
        t = (x+HW)/(2*HW)
        if i in (2, 5):
            B.arch(north[0], north[1], t, 1.15, 4.55, 7.75, keystone=True)
            B.rect(north[0], north[1], t, 0.08, 4.55, 7.3, mat="trim", trim=False, mullions=0)
        else:
            B.arch(north[0], north[1], t, 0.95, 5.15, 7.6, keystone=True)
    # balcony between the two doors: platform + cast-iron railing
    B.box("accent", xs[2]-0.8, xs[5]+0.8, 11.0, 11.75, 4.42, 4.56)
    B.box("accent", xs[2]-0.8, xs[5]+0.8, 11.68, 11.76, 5.42, 5.5)
    for i in range(28):
        x = xs[2]-0.75 + i*0.24
        B.box("accent", x, x+0.045, 11.69, 11.75, 4.56, 5.45)
    # ground floor: square W door, double window, arched door, centre double
    # window, arched door, double window E (photo p.1 / S7)
    def gt(x): return (x+HW)/(2*HW)
    B.rect(north[0], north[1], gt(-7.05), 0.9, 0.05, 3.3, mat="accent", mullions=0)
    for x, w in ((-5.3, 1.7), (-0.05, 2.9), (5.6, 2.9)):
        B.rect(north[0], north[1], gt(x), w, 0.65, 3.55, mat="accent", mullions=1)
        B.rect(north[0], north[1], gt(x), w, 3.0, 3.55, mat="trim", trim=False, mullions=1)
        B.column(x, 11.18, 0.65, 3.55, r=0.09, mat="accent")  # Bozeman Foundry
    for i in (2, 5):
        B.arch(north[0], north[1], gt(xs[i]), 1.25, 0.05, 3.95, mat="accent", keystone=True)
    # tall 1-story rear addition, full width, greater depth
    block(B, -HW, HW, -11.0, 2.0, 6.1)
    B.g.quad("roof", P([-HW, -11], 6.1), P([HW, -11], 6.1), P([HW, 2], 6.1),
             P([-HW, 2], 6.1), u=6, v=5, normal=[0, 1, 0])
    block(B, -HW, HW, -11.0, 2.0, 6.35, "wall", 6.1, 0.1)  # rear parapet band
    south = ([HW, -11.0], [-HW, -11.0])
    for x in (-5.5, -2.0, 2.5, 5.8):
        B.rect(south[0], south[1], (HW-x)/(2*HW), 1.0, 1.6, 3.6, mullions=1)
    B.door(south[0], south[1], 0.5, w=1.1, h0=0.05, h1=2.6, transom=False)
    # east alley facade: 2 upper arched windows + fire-escape door, rear windows
    east = ([HW, 11.0], [HW, -11.0])
    B.arch(east[0], east[1], 0.14, 0.95, 5.15, 7.6, keystone=True)
    B.arch(east[0], east[1], 0.3, 1.05, 4.55, 7.5, keystone=True)
    for t in (0.55, 0.75, 0.92):
        B.rect(east[0], east[1], t, 1.0, 1.8, 3.8, mullions=1)
    # west side windows + brick-and-glass stairwell annex (photo p.1)
    west = ([-HW, -11.0], [-HW, 11.0])
    for t in (0.25, 0.5):
        B.rect(west[0], west[1], t, 1.0, 1.8, 3.8, mullions=1)
    block(B, -10.1, -HW, 6.8, 11.0, 5.6, "accent")
    B.roof_quad("roof", ([-10.3, 11.1], 5.6), ([-7.7, 11.1], 5.6),
                ([-7.7, 6.7], 7.6), ([-10.3, 6.7], 7.6))
    B.rect([-10.1, 11.0], [-HW, 11.0], 0.5, 1.7, 0.1, 4.6, mat="accent", mullions=1)
    B.chimney(5.5, 4.0, 8.4, 10.0, w=0.6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Spieth and Krug Brewery", GERS, B,
        [0.74, 0.60, 0.40, 1], [0.36, 0.34, 0.32, 1], [0.42, 0.20, 0.15, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7 + Photos pp.1,3,5 viewed. Yellow-brick upper / red-brick ground 2-story front, 8 arched upper openings with keystones, balcony between two arched doors, decorative metal cornice with dentils/brackets, storefront double windows with cast-iron columns, tall 1-story rear addition, west glass stairwell annex. Evidence width 15.6m (GERS footprint 7.5m wide is half-width, major mismatch flagged); eave 8.6/cornice 9.4 by photo proportion. No generator, no photo textures.",
        texture="brick")
