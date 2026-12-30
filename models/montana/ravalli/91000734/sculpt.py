#!/usr/bin/env python3
"""MANUAL bespoke: Cook, Calvin and Maggie, House (91000734), Stevensville, 1911.
Read S7 + Photo p.1 (caption p.2: north and east elevations, Dec 1990).
Evidence: brick-veneered two-story rectangular 28x34ft (8.5x10.4m) transitional Queen
Anne/Colonial Revival, pyramidal hipped roof composition shingles, gabled portico from
east elevation covering two-story porch, hip knobs at peak ends, imbricated wood shingles
in gable ends, cast decorative concrete block foundation, principal elevation east to
Main St in two bays: north bay two-story gable-roofed porch on Tuscan columns, turned
spindle balustrade, balcony door with stained glass, main porch screened, screen door +
main entrance slightly south of center, wood panel door large single light, southern bay
two-story canted bay with hip corner extending over clipped corner, 1/1 double-hung
windows cast concrete lintels/sills, interior chimney near apex, single-story section
with open porch across two-thirds of west elevation oriented south on Tuscan column
(rear porch since enclosed), north elevation gabled dormer at extreme west without
windows, imbricated shingles, brick chimney west side of dormer. Contributing stable/
garage SW of house is separate - NOT modeled.
Photo: pyramidal hip, front gable portico left with upper balustrade + columns, screened
lower porch, canted bay centre obscured by trees, brick north elevation right with regular
windows, chimney near apex right, lower west wing behind.
Footprint 9.2x10.7m with NE notch = open two-story portico excluded from OSM polygon;
core walls recessed at north bay, columns at footprint east line. West single-story
section outside footprint - modeled protruding west, flagged. Heights: eave 6.5, pyramid
top 9.7, chimney 10.4 by two-story proportion; Overture ML 2.95 rejected (flagged)."""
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
 {'gersId':'dc696923-7fac-46c3-bf68-4b9211e4e6b9','version':2,
  'outline':[[-114.0943653,46.5066746],[-114.094435,46.5066734],[-114.0944315,46.5065775],[-114.0943152,46.5065795],[-114.0943169,46.5066268],[-114.0943635,46.5066259],[-114.0943653,46.5066746]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000734", "dc696923-7fac-46c3-bf68-4b9211e4e6b9"
EAVE, TOP = 6.5, 9.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -3.8, 5.2, -4.6, 6.0     # core ~9.0 x 10.6 m
    # core walls: east south bay full, east north bay recessed (portico), others full
    segs = [([X0, Y0], [X1, Y0]),                 # south
            ([X1, Y0], [X1, 0.6]),                # east, southern bay
            ([X1, 0.6], [1.5, 0.6]),              # porch south return
            ([1.5, 0.6], [1.5, Y1]),              # recessed north-bay wall
            ([1.5, Y1], [X0, Y1]),                # north (partial; porch north open)
            ([X0, Y1], [X0, Y0])]                 # west
    for seg in segs:
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.09)       # decorative concrete block foundation
        B.strip(seg[0], seg[1], 6.15, EAVE, "trim", 0.14)   # eave cornice
    # pyramidal hipped roof over core incl. portico bay footprint
    B.hip(X0, X1, Y0, Y1, EAVE, TOP, 4.1, over=0.4)
    for y in (-0.5, 1.9):  # hip knobs at ridge ends
        B.box("trim", 0.55, 0.85, y-0.15, y+0.15, TOP, TOP+0.35)
    # two-story canted bay, southern east bay
    bay = [([X1, -3.9], [6.0, -3.1]), ([6.0, -3.1], [6.0, -1.2]), ([6.0, -1.2], [X1, -0.4])]
    for seg in bay:
        B.wall(seg[0], seg[1], EAVE, "wall"); B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.08)
        B.rect(seg[0], seg[1], 0.5, 1.05, 1.15, 2.95)
        B.rect(seg[0], seg[1], 0.5, 1.05, 3.95, 5.85)
    B.hip(5.0, 6.15, -4.05, -0.25, EAVE, 7.45, 0.85, over=0.18)  # hip over clipped bay corner
    # gabled portico over two-story porch (NE notch): columns, balcony, balustrade, screen
    for y in (0.95, 3.3, 5.65):
        B.column(5.0, y, 0.6, 3.45, r=0.16)      # Tuscan lower
        B.column(5.0, y, 3.62, 6.35, r=0.15)     # Tuscan upper
    B.column(1.8, 5.8, 0.6, 3.45, r=0.16); B.column(1.8, 5.8, 3.62, 6.35, r=0.15)
    B.box("trim", 1.5, 5.35, 0.6, 6.05, 0, 0.6)              # porch base/foundation
    B.box("trim", 1.5, 5.35, 0.6, 6.05, 3.45, 3.62)          # balcony slab
    # screened lower porch panels between columns (east + north)
    B.wall([5.0, 0.95], [5.0, 5.65], 3.45, "trim", 0.6, 0.0)
    for t in (0.18,0.42,0.66,0.88): B.rect([5.0,0.95],[5.0,5.65],t,0.95,1.0,3.2,mullions=1)
    B.wall([5.0, 5.85], [1.8, 5.85], 3.45, "trim", 0.6, 0.0)
    for t in (0.3,0.7): B.rect([5.0,5.85],[1.8,5.85],t,0.95,1.0,3.2,mullions=1)
    # turned spindle balustrade upper (east + north)
    for (a, bb) in [([5.0, 0.95], [5.0, 5.65]), ([5.0, 5.85], [1.8, 5.85])]:
        B.strip(a, bb, 4.55, 4.7, "trim", 0.0)
        nn, L = B.outward(a, bb); cnt = max(3, int(L / 0.24))
        for i in range(cnt):
            t = (i + 0.5) / cnt
            x=a[0]+(bb[0]-a[0])*t; y=a[1]+(bb[1]-a[1])*t; B.box("trim", x-0.04, x+0.04, y-0.04, y+0.04, 3.62, 4.55)
    # portico gable roof, gable face east with imbricated shingles (trim)
    B.gable(1.3, 5.55, 0.45, 6.15, EAVE, 8.55, axis="x", mat="roof", over=0.28, gable_mat="trim")
    B.disc([5.55, 4.6], [5.55, 2.0], 0.5, 0.7, 7.35, mat="accent", ring=True)
    # doors on recessed wall: main entrance south-of-center, balcony stained-glass door
    rw = ([1.5, 0.6], [1.5, Y1])
    B.door(rw[0], rw[1], 0.22, w=1.1, h0=0.6, h1=2.95, transom=True)
    B.door(rw[0], rw[1], 0.45, w=1.0, h0=3.62, h1=5.9, transom=False)
    B.rect(rw[0], rw[1], 0.78, 1.0, 1.15, 2.95); B.rect(rw[0], rw[1], 0.78, 1.0, 3.95, 5.85)
    B.steps([5.35, 1.0], [5.35, 2.6], 0.5, w=1.7, top=0.55, n=3)
    # windows: north elevation regular (photo right), south, west, east south of bay
    nf = ([X1, Y1], [X0, Y1])
    for t in (0.18, 0.42, 0.66, 0.88):
        B.rect(nf[0], nf[1], t, 0.95, 1.15, 2.95); B.rect(nf[0], nf[1], t, 0.95, 3.95, 5.85)
    sf = ([X0, Y0], [X1, Y0])
    for t in (0.25, 0.55, 0.85):
        B.rect(sf[0], sf[1], t, 0.95, 1.15, 2.95); B.rect(sf[0], sf[1], t, 0.95, 3.95, 5.85)
    ef = ([X1, Y0], [X1, 0.6])
    B.rect(ef[0], ef[1], 0.92, 0.85, 3.95, 5.85)
    # north gabled dormer at extreme west, no windows, shingle gable + chimney west side
    B.box("trim", -3.5, -1.5, 4.6, 6.05, 6.3, 7.9)
    B.gable(-3.5, -1.5, 4.5, 6.15, 7.9, 8.85, axis="y", mat="roof", over=0.2, gable_mat="trim")
    B.chimney(-3.85, 5.2, 6.0, 10.1, w=0.7, mat="wall")
    # interior chimney near apex
    B.chimney(0.7, 2.6, 8.6, 10.4, w=0.75, mat="wall")
    # single-story west section, enclosed rear porch (outside footprint, flagged)
    B.box("wall", -6.1, X0, -3.1, 2.9, 0, 3.25)
    B.box("trim", -6.1, X0, -3.1, 2.9, 0, 0.55)
    B.roof_quad("roof", ([-6.35, -3.35], 3.25), ([-6.35, 3.15], 3.25),
                ([X0+0.2, 3.15], 4.05), ([X0+0.2, -3.35], 4.05))
    wf = ([-6.1, 2.9], [-6.1, -3.1])
    for t in (0.22, 0.5, 0.78):
        B.rect(wf[0], wf[1], t, 1.15, 0.95, 2.65, mullions=1)
    B.column(-5.9, -3.3, 0.55, 3.25, r=0.14)   # Tuscan column, south-oriented porch
    B.door([-6.1, -3.1], [X0, -3.1], 0.35, w=1.0, h0=0.55, h1=2.7, transom=False)
    B.rect([-6.1, -3.1], [X0, -3.1], 0.75, 1.0, 0.95, 2.65)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Cook, Calvin and Maggie, House", GERS, B,
        [0.52, 0.33, 0.27, 1], [0.38, 0.37, 0.36, 1], [0.15, 0.19, 0.24, 1], EAVE, 10.4,
        "Manual bespoke from S7+Photo p.1 viewed (N+E elevations). Brick veneer, pyramidal hip eave 6.5m top 9.7m chimney 10.4m by two-story proportion (Overture ML 2.95 rejected, flagged), gabled two-story portico NE with Tuscan columns/spindle balustrade/screened lower porch, two-story canted bay SE, concrete-block foundation, north shingle dormer without windows, west single-story enclosed porch protruding beyond footprint (flagged). NE footprint notch is open portico. Stable/garage separate, not modeled. No generator, no photo textures.",
        texture="brick")
