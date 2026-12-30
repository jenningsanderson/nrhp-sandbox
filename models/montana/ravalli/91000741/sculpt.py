#!/usr/bin/env python3
"""MANUAL bespoke: Benjamin Young House (91000741), 523 Main St,
Stevensville, Carpenter Gothic cottage ca.1900/1909. Read S7 + continuation
pp.1-2; viewed Photos pp.1,3,5 (captions 2,4,6: east+south elevations;
outbuildings; east front distant). Evidence: 1.5-story wood-framed
cross-gabled cottage, clapboard + corner pilasters, pedimented gables
above plain cornice belt, cut-out vergeboard in gable peaks, decorative
(imbricated) shingle gable cladding, hip knobs at ridges, 1/1 + 6/6
double-hung sash with molded heads, stone/concrete foundation.
Principal facade EAST onto Main St (short end of footprint, justified by
text/photo, not longest edge): symmetrical, central entrance + gable
above, single-story open porch spanning centre two-thirds, hipped porch
roof on 4 turned posts with scroll brackets, plain deck, 1/1 windows
flanking door inside porch. South: large central bay window ground level
under front (south cross) gable, hipped bay roof, paired centre + single
side 1/1, double casement in imbricated gable above; west wing south:
24-pane fixed window, enclosed shed porch (text), open hip-roof porch
wrapping SW corner on 5 non-original 4x4 posts + 2x2 balustrade, single
fixed window. West: low-pitched off-centre (south) gable, no decoration,
long horizontal fixed window north, 2 small casements in porch wall.
North: front-gable casement, 1/1 centre 1st story, wing casements small
E + large W, tall internal brick chimney far west of roof.
West wing expanded in 3 directions (T plan -> rectangle): footprint
14.2x9.5m rectangle fits expanded house; bay/porches project beyond.
Outbuildings (root house, root cellar, garage - contributing) NOT modeled.
Heights: Overture height 4.94 (eave-ish/ML) vs photo: wall eave 3.6,
steep east ridge 7.0 (manifest total 7.01 kept), west ridge 5.7.
Plan coords = footprint metres (x east, y north), near axis-aligned.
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
 {'gersId':'fb260a76-7009-45cb-aa25-0953c36abea9','version':2,
  'outline':[[-114.093403,46.5051279],[-114.0935881,46.5051297],[-114.0935899,46.5050448],[-114.0934048,46.505043],[-114.093403,46.5051279]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000741", "fb260a76-7009-45cb-aa25-0953c36abea9"
EAVE, RIDGE = 3.6, 7.0
X0, X1, Y0, Y1 = -7.1, 7.1, -4.75, 4.75   # west..east, south..north

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    east = ([X1, Y0], [X1, Y1]); south = ([X0, Y0], [X1, Y0])
    north = ([X1, Y1], [X0, Y1]); west = ([X0, Y1], [X0, Y0])
    for seg in (east, south, north, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.42, "trim", 0.05)          # stone found.
        B.strip(seg[0], seg[1], EAVE-0.24, EAVE, "trim", 0.10)  # cornice belt
    # corner pilasters (simple, per text)
    for seg, t in [(east, 0.015), (east, 0.985), (south, 0.01), (south, 0.99),
                   (north, 0.01), (north, 0.99)]:
        B.rect(seg[0], seg[1], t, 0.30, 0.42, EAVE-0.24, mat="trim",
               trim=False, mullions=0)
    # --- roofs. East block x -1.2..X1: steep gable ridge E-W y=0.
    # West wing x X0..-1.2: low off-centre gable ridge y=-1.3, top 5.7.
    ov = 0.32
    B.roof_quad("roof", ([-1.2, Y0-ov], EAVE), ([X1+ov, Y0-ov], EAVE),
                ([X1+ov, 0], RIDGE), ([-1.2, 0], RIDGE))
    B.roof_quad("roof", ([X1+ov, Y1+ov], EAVE), ([-1.2, Y1+ov], EAVE),
                ([-1.2, 0], RIDGE), ([X1+ov, 0], RIDGE))
    # east gable triangle: imbricated shingles -> roof material, vergeboard
    g.triangle("wall", P([X1, Y0], EAVE), P([X1, Y1], EAVE), P([X1, 0], RIDGE))
    for sgn in (-1, 1):  # vergeboard trim strips up gable edges + drops
        a = [X1+0.06, sgn*(Y1-0.05)]; bb = [X1+0.06, 0]
        B.roof_quad("trim", (a, EAVE+0.02), ([a[0], a[1]-sgn*0.34], EAVE+0.02),
                    ([bb[0], bb[1]-sgn*0.34], RIDGE-0.55), (bb, RIDGE-0.2))
        for k in range(5):  # cut-out drops
            t = (k+0.5)/5
            y = a[1]*(1-t); h = EAVE + (RIDGE-EAVE)*t
            B.rect([X1, Y0], [X1, Y1], (y-Y0)/(Y1-Y0), 0.10, h-0.42, h-0.05,
                   mat="trim", trim=False, mullions=0)
    # hip knob finial at east ridge end
    g.cylinder("trim", [X1+0.05, RIDGE-0.05, 0], 0.09, 0.5, segments=8)
    g.sphere("trim", [X1+0.05, RIDGE+0.42, 0], 0.17, segments=10, rings=6)
    # south + north cross gables over bay axis x=3.4 (ridge N-S, top 6.3)
    for sgn, ywall in ((-1, Y0), (1, Y1)):
        B.roof_quad("roof", ([5.9, ywall+sgn*ov], EAVE), ([5.9, 0], 6.3),
                    ([3.4, 0], 6.3), ([3.4, ywall+sgn*ov], RIDGE-0.7)) \
            if False else None
        # two slopes: east slope and west slope of cross gable
        B.roof_quad("roof", ([5.9, ywall+sgn*ov], EAVE), ([3.4, ywall+sgn*ov], 6.3),
                    ([3.4, 0], 6.3), ([5.9, 0], EAVE+0.9))
        B.roof_quad("roof", ([3.4, ywall+sgn*ov], 6.3), ([0.9, ywall+sgn*ov], EAVE),
                    ([0.9, 0], EAVE+0.9), ([3.4, 0], 6.3))
        g.triangle("wall", P([0.9, ywall], EAVE), P([5.9, ywall], EAVE),
                   P([3.4, ywall], 6.3))
        g.cylinder("trim", [3.4, 6.25, -ywall], 0.08, 0.42, segments=8)
        g.sphere("trim", [3.4, 6.62, -ywall], 0.15, segments=10, rings=6)
        for x0_ in (0.9, 5.9):  # vergeboard edges
            B.roof_quad("trim", ([x0_, ywall+sgn*0.06], EAVE+0.02),
                        ([x0_+(0.34 if x0_ < 3.4 else -0.34), ywall+sgn*0.06], EAVE+0.02),
                        ([3.4+(0.3 if x0_ < 3.4 else -0.3), ywall+sgn*0.06], 5.85),
                        ([3.4, ywall+sgn*0.06], 6.15))
    # west wing low offset gable
    B.roof_quad("roof", ([X0-ov, Y0-ov], 3.4), ([-1.0, Y0-ov], 3.4),
                ([-1.0, -1.3], 5.7), ([X0-ov, -1.3], 5.7))
    B.roof_quad("roof", ([-1.0, Y1+ov], 3.4), ([X0-ov, Y1+ov], 3.4),
                ([X0-ov, -1.3], 5.7), ([-1.0, -1.3], 5.7))
    g.triangle("wall", P([X0, Y0], 3.4), P([X0, Y1], 3.4), P([X0, -1.3], 5.7))
    # tall internal brick chimney far west
    B.chimney(-5.9, -1.3, 4.6, 6.9, w=0.72, mat="roof")
    def atx(x): return (x-X0)/(X1-X0)
    def aty(y): return (y-Y0)/(Y1-Y0)
    # --- east principal facade: porch centre two-thirds, hip roof, 4 posts
    # porch deck x X1..X1+1.9, y -3.2..3.2
    B.box("trim", X1, X1+1.95, -3.25, 3.25, 0, 0.38)
    B.hip(X1-0.1, X1+2.15, -3.5, 3.5, 3.02, 3.88, inset=0.85, mat="roof", over=0.12)
    B.strip([X1+2.02, -3.38], [X1+2.02, 3.38], 2.78, 3.04, "trim", 0.0)
    for y in (-3.05, -1.05, 1.05, 3.05):   # 4 turned posts + scroll brackets
        B.column(X1+1.78, y, 0.38, 2.82, r=0.085)
        for sgn in (-1, 1):
            g.box("trim", [X1+1.78, 2.62, -(y+sgn*0.24)], [0.07, 0.07, 0.55],
                  yaw=0)
    B.door(east[0], east[1], 0.5, w=1.05, h0=0.38, h1=2.62, transom=True)
    for y in (-2.15, 2.15):
        B.rect(east[0], east[1], aty(y), 0.95, 1.0, 2.55, mullions=0)
    for y in (-4.05, 4.05):                # outside porch
        B.rect(east[0], east[1], aty(y), 0.85, 1.0, 2.55, mullions=0)
    B.steps(east[0], east[1], 0.5, w=1.7, top=0.38, n=2)
    # --- south bay window under cross gable: x 1.9..4.9, proj 0.85, hip roof
    bay = [([1.9, Y0-0.85], [4.9, Y0-0.85]), ([4.9, Y0-0.85], [4.9, Y0]),
           ([1.9, Y0], [1.9, Y0-0.85])]
    for seg in bay:
        B.wall(seg[0], seg[1], 2.72, "wall", 0.42, 0)
    B.hip(1.75, 5.05, Y0-1.0, Y0+0.15, 2.78, 3.62, inset=0.6, mat="roof", over=0.08)
    B.rect(bay[0][0], bay[0][1], 0.5, 1.5, 0.95, 2.5, mullions=1)   # paired
    B.rect(bay[1][0], bay[1][1], 0.5, 0.62, 0.95, 2.5, mullions=0)  # side single
    B.rect(bay[2][0], bay[2][1], 0.5, 0.62, 0.95, 2.5, mullions=0)
    # double casement in south gable above bay; casement in north gable
    B.rect(south[0], south[1], atx(3.4), 1.05, 4.15, 5.35, mullions=1)
    B.rect(north[0], north[1], 1-atx(3.4), 0.85, 4.15, 5.3, mullions=0)
    # south wall other windows: east of bay, 24-pane fixed in west wing,
    # single fixed onto SW porch
    B.rect(south[0], south[1], atx(6.15), 0.9, 1.0, 2.55, mullions=0)
    B.rect(south[0], south[1], atx(-3.4), 1.9, 0.95, 2.5, mullions=3)
    B.rect(south[0], south[1], atx(-5.9), 0.95, 1.05, 2.45, mullions=0)
    # enclosed shed porch south (text): low projection x -1.4..0.7
    sp = [([-1.4, Y0-1.15], [0.7, Y0-1.15]), ([0.7, Y0-1.15], [0.7, Y0])]
    for seg in sp:
        B.wall(seg[0], seg[1], 2.45, "wall", 0, 0)
    B.roof_quad("roof", ([-1.55, Y0-1.3], 2.5), ([0.85, Y0-1.3], 2.5),
                ([0.85, Y0], 3.05), ([-1.55, Y0], 3.05))
    B.rect(sp[0][0], sp[0][1], 0.5, 1.2, 1.0, 2.15, mullions=1)
    # --- SW wrap porch: hip roof, 5 square 4x4 posts, 2x2 balustrade
    B.box("trim", X0-1.55, -4.6, Y0-1.55, Y0+0.1, 0, 0.34)
    B.hip(X0-1.7, -4.45, Y0-1.7, Y0+0.25, 2.62, 3.38, inset=0.65,
          mat="roof", over=0.08)
    posts = [(X0-1.38, Y0-1.38), (-5.9, Y0-1.38), (-4.75, Y0-1.38),
             (X0-1.38, Y0-0.15), (X0-1.38, Y0+1.15)]
    for x, y in posts:
        B.column(x, y, 0.34, 2.64, r=0.055, square=True)
    B.strip([X0-1.38, Y0-1.38], [-4.75, Y0-1.38], 1.12, 1.24, "trim", 0.02)
    B.strip([X0-1.38, Y0-1.38], [X0-1.38, Y0+1.15], 1.12, 1.24, "trim", 0.02)
    for i in range(9):
        B.rect([X0-1.38, Y0-1.38], [-4.75, Y0-1.38], (i+0.5)/9, 0.05,
               0.45, 1.12, mat="trim", trim=False, mullions=0)
    # --- west elevation: long horizontal window north, casements in porch
    B.rect(west[0], west[1], 1-aty(3.1), 2.3, 1.55, 2.35, mullions=2)
    for y in (-3.6, -2.2):
        B.rect(west[0], west[1], 1-aty(y), 0.7, 1.35, 2.2, mullions=0)
    B.door(west[0], west[1], 1-aty(-0.6), w=0.95, h0=0.34, h1=2.45,
           transom=False)
    # --- north elevation
    B.rect(north[0], north[1], 1-atx(3.4), 0.95, 1.0, 2.55, mullions=0)
    B.rect(north[0], north[1], 1-atx(6.15), 0.9, 1.0, 2.55, mullions=0)
    B.rect(north[0], north[1], 1-atx(-1.9), 0.7, 1.25, 2.3, mullions=0)   # small
    B.rect(north[0], north[1], 1-atx(-5.3), 1.5, 1.05, 2.45, mullions=1)  # large
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Young, Benjamin, House", GERS, B,
        [0.94, 0.92, 0.87, 1], [0.42, 0.38, 0.34, 1], [0.16, 0.20, 0.24, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+continuation and Photos pp.1,3,5 viewed. "
        "1.5-story clapboard Carpenter Gothic cross-gabled cottage; east "
        "principal facade (Main St) with hip-roof porch on 4 turned posts, "
        "imbricated-shingle pedimented gables, vergeboard, hip knobs; south "
        "bay window under cross gable; low offset west gable, SW wrap porch "
        "on 5 square posts, tall west chimney. Eave 3.6/ridge 7.0 (manifest "
        "total 7.01 kept; Overture ML height 4.94 is neither). Footprint "
        "rectangle fits expanded west wing; bay/porches project beyond. "
        "Contributing outbuildings not modeled. No generator/photo textures.",
        texture="clapboard")
