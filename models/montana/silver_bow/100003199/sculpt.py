#!/usr/bin/env python3
"""MANUAL bespoke: Shaffer's Chapel African Methodist Episcopal Church
(100003199), 1901/1907. Read S7 + nomination photos pp.30,32-34 (embedded in
Text PDF; separate Photos PDF absent - fetch returned PNG placeholder,
removed). Evidence: one-story rectangular front-gable (west) church, steep
gable roof red ribbed metal (orig wood shingle), stucco over brick, concrete
foundation/basement, "rectangular bell tower projects from northwest corner",
entrance on south elevation of tower (white wood door), cupola removed,
tower "capped by a low-pitched pyramidal roof", pent roof skirting tower,
horizontal metal siding in gables + above tower pent roof, west facade one
centred 3-light Gothic window S of tower, north 4 windows (tower window
rectangular, rest 2-light Gothic; easternmost boarded), south 3 Gothic
opposite north, white surrounds/stone sills, east rear door offset N +
projecting basement entry S end w/ shed roof to ground, granite cornerstone
NW tower base. Photos: pale grey-white stucco, white gable siding, red-brown
roof, tower upper stage siding-clad and much lower than ridge.
Footprint OSM rectangle 13.9x9.4m axis-aligned; tower+main merged in it,
main inset W so tower projects; east basement entry projects beyond it.
Eave 4.35m = Overture height; ridge 7.6m by photo proportion.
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
 {'gersId':'31ff7344-04e5-4a7f-9640-5076795b68cf','version':2,
  'outline':[[-112.540175,46.00675],[-112.540173,46.006665],[-112.539993,46.006667],[-112.539995,46.006752],[-112.540175,46.00675]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100003199", "31ff7344-04e5-4a7f-9640-5076795b68cf"
EAVE, RIDGE = 4.35, 7.6
# plan: x east, y north. Main x -5.6..6.9, y -4.7..4.7; tower NW corner.

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(x0, x1, y0, y1, h1, h0=0.0, mat="wall"):
        B.c = ((x0+x1)/2, (y0+y1)/2)
        for seg in [((x0, y1), (x1, y1)), ((x1, y1), (x1, y0)),
                    ((x1, y0), (x0, y0)), ((x0, y0), (x0, y1))]:
            B.wall(list(seg[0]), list(seg[1]), h1, mat, h0, 0)
    # main nave + foundation band
    block(-5.6, 6.9, -4.7, 4.7, EAVE)
    B.c = (0.65, 0)
    for seg in [([-5.6, 4.7], [6.9, 4.7]), ([6.9, -4.7], [-5.6, -4.7]),
                ([-5.6, -4.7], [-5.6, 4.7]), ([6.9, 4.7], [6.9, -4.7])]:
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.06)
        B.strip(seg[0], seg[1], EAVE-0.22, EAVE, "trim", 0.10)  # eave trim
    # steep front gable roof, ridge E-W; white siding gable triangles
    ov = 0.35
    B.roof_quad("roof", ([-5.6-ov, 4.7+ov], EAVE), ([6.9+ov, 4.7+ov], EAVE),
                ([6.9+ov, 0], RIDGE), ([-5.6-ov, 0], RIDGE))
    B.roof_quad("roof", ([6.9+ov, -4.7-ov], EAVE), ([-5.6-ov, -4.7-ov], EAVE),
                ([-5.6-ov, 0], RIDGE), ([6.9+ov, 0], RIDGE))
    for x in (-5.6, 6.9):
        g.triangle("trim", P([x, -4.7], EAVE), P([x, 4.7], EAVE), P([x, 0], RIDGE))
        # horizontal siding lines on gable
        B.c = (0.65, 0)
        for i in range(1, 6):
            h = EAVE + i*0.52; half = 4.7*(RIDGE-h)/(RIDGE-EAVE)
            seg = ([x, -half], [x, half]) if x < 0 else ([x, half], [x, -half])
            B.strip(seg[0], seg[1], h, h+0.05, "trim", 0.03)
    # pent roof return across west facade at eave line (photo p.32)
    B.roof_quad("roof", ([-6.05, -4.85], EAVE-0.28), ([-6.05, 2.45], EAVE-0.28),
                ([-5.55, 2.45], EAVE+0.12), ([-5.55, -4.85], EAVE+0.12))
    # bell tower NW corner: stucco shaft, pent skirt, siding upper, pyramid cap
    block(-7.0, -4.9, 2.5, 4.8, EAVE)
    B.roof_quad("roof", ([-7.3, 2.2], EAVE-0.25), ([-4.6, 2.2], EAVE-0.25),
                ([-5.0, 2.75], EAVE+0.35), ([-6.9, 2.75], EAVE+0.35))       # S pent
    B.roof_quad("roof", ([-7.3, 5.1], EAVE-0.25), ([-7.3, 2.2], EAVE-0.25),
                ([-6.9, 2.75], EAVE+0.35), ([-6.9, 4.65], EAVE+0.35))       # W pent
    B.roof_quad("roof", ([-4.6, 5.1], EAVE-0.25), ([-7.3, 5.1], EAVE-0.25),
                ([-6.9, 4.65], EAVE+0.35), ([-5.0, 4.65], EAVE+0.35))       # N pent
    block(-6.75, -5.15, 2.85, 4.55, 6.0, EAVE+0.3, mat="trim")   # siding upper stage
    B.c = (-5.95, 3.65)
    for seg in [([-6.85, 2.7], [-5.05, 2.7]), ([-6.85, 4.65], [-6.85, 2.7]),
                ([-5.05, 4.65], [-6.85, 4.65])]:
        for h in (5.0, 5.45, 5.9):
            B.strip(seg[0], seg[1], h, h+0.06, "wall", 0.04)
    # low pyramidal cap
    apex = [-5.95, 3.675]
    corners = [(-7.05, 2.5), (-4.85, 2.5), (-4.85, 4.85), (-7.05, 4.85)]
    for i in range(4):
        a, bb = corners[i], corners[(i+1) % 4]
        g.triangle("roof", P(list(bb), 6.0), P(list(a), 6.0), P(apex, 6.7))
    # tower entrance on its south face + cornerstone NW base
    B.c = (-5.95, 3.65)
    B.door([-7.0, 2.5], [-4.9, 2.5], 0.42, w=0.95, h0=0.12, h1=2.35, transom=False)
    g.box("trim", [-6.95, 0.35, -4.75], [0.55, 0.7, 0.18])      # granite cornerstone
    B.rect([-7.0, 4.8], [-4.9, 4.8], 0.5, 0.8, 1.9, 3.5, mullions=0)  # tower N rect window
    # west facade centred Gothic window S of tower
    B.c = (0.65, 0)
    B.gothic([-5.6, -4.7], [-5.6, 2.5], 0.52, 1.05, 1.55, 3.75)
    # north + south Gothic windows (3 each, opposite; E north boarded)
    north = ([-5.6, 4.7], [6.9, 4.7]); south = ([6.9, -4.7], [-5.6, -4.7])
    for x in (-2.6, 0.9, 4.4):
        B.gothic(north[0], north[1], (x+5.6)/12.5, 0.85, 1.55, 3.7)
        B.gothic(south[0], south[1], (6.9-x)/12.5, 0.85, 1.55, 3.7)
    B.rect(north[0], north[1], (4.4+5.6)/12.5, 0.8, 1.6, 3.55, mat="trim", mullions=0)
    # east rear: door offset N, basement shed entry S end
    east = ([6.9, 4.7], [6.9, -4.7])
    B.door(east[0], east[1], 0.32, w=0.95, h0=0.35, h1=2.55, transom=False)
    B.steps(east[0], east[1], 0.32, w=1.3, top=0.35, n=2)
    block(6.9, 7.85, -4.55, -3.15, 1.9, 0.0, mat="trim")        # basement entry (beyond footprint)
    B.roof_quad("roof", ([7.95, -3.05], 0.55), ([7.95, -4.65], 0.55),
                ([6.85, -4.65], 2.15), ([6.85, -3.05], 2.15))  # shed roof to near ground
    B.door([7.85, -3.15], [7.85, -4.55], 0.5, w=0.8, h0=0.05, h1=1.5, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Shaffer's Chapel African Methodist Episcopal Church", GERS, B,
        [0.85, 0.84, 0.80, 1], [0.48, 0.27, 0.20, 1], [0.20, 0.22, 0.25, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7 + nomination photos pp.30,32-34 viewed. Pale stucco-over-brick "
        "front-gable church, steep red ribbed-metal roof (ridge 7.6m, eave 4.35m Overture), "
        "white horizontal-siding gables, NW bell tower w/ pent skirt, siding upper stage and "
        "low pyramidal cap (cupola removed), entrance on tower south face, Gothic windows "
        "N/S/W, east door + basement shed entry. No generator, no photo textures.",
        texture="ashlar")
