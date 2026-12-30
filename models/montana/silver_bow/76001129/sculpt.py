#!/usr/bin/env python3
"""MANUAL bespoke: Burton K. Wheeler House (76001129), Butte, 1232 E. 2nd St.
Read nomination Section 7 + Photos p.1 (front, Oct 1975) and p.3 (rear) viewed.
Evidence: 1.5-story gable-roofed, generally square, faces NORTH, east-west
ridge, stone foundation; first-story brick, upper frame covered wood
shingles; brick watertable 3 rows stretchers front+sides; plank fasciae
east/west eaves, rafters exposed front/rear; large gabled dormer each roof
slope; single brick exterior chimney at rear piercing main + dormer roof;
two recessed one-bay-square porches NE (front, open, concrete, 3 steps from
north, concrete balustrade east, shingled post on brick pier) and SE (rear,
frame-enclosed); recent blue paint, red-and-white trim (1976).
Photo p.1: huge front dormer (triple multi-light window, louver vent in
gable, exposed rafter tails), triple window ground floor centre-west,
small square window west of it, brick ground / shingle upper+dormer,
recessed porch at NE (left in photo) with brick pier. Neighbours not modeled.
Photo p.3 rear: dormer pair window + small square window, chimney east of
dormer centre rising through roofs, arched-top ground window, basement
window, enclosed SE porch with steps (right in photo = east).
Footprint OSM rectangle 10.5 (E-W) x 14.1m (N-S) incl. recessed porches;
fits text/photo. Heights: no Overture height; eave 4.35m / ridge 7.3m by
photo proportion (1.5 story, steep roof). Chimney top 8.6m.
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
 {'gersId':'0c604f4c-54bb-4439-ac71-a68910825b25','version':1,
  'outline':[[-112.5212458,46.0055721],[-112.5213786,46.0055705],[-112.5213755,46.0054448],[-112.5212427,46.0054464],[-112.5212458,46.0055721]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "76001129", "0c604f4c-54bb-4439-ac71-a68910825b25"
EAVE, RIDGE = 4.35, 7.3
X0, X1, Y0, Y1 = -5.25, 5.25, -7.04, 7.04   # footprint rectangle (slight skew ignored, <0.2m)
BRICK_TOP = 3.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    # walls with recessed porch corners NE (x>2.7,y>4.5) and SE (x>2.7,y<-4.5)
    # segments: (a,b) exterior; recess back walls included
    segs = {
        "north": ([X0, Y1], [2.7, Y1]),
        "ne_back_w": ([2.7, Y1], [2.7, 4.5]),      # porch west back wall (door)
        "ne_back_s": ([2.7, 4.5], [X1, 4.5]),      # porch south back wall
        "east": ([X1, 4.5], [X1, -4.5]),
        "se_back_n": ([X1, -4.5], [2.7, -4.5]),
        "se_back_w": ([2.7, -4.5], [2.7, Y0]),
        "south": ([2.7, Y0], [X0, Y0]),
        "west": ([X0, Y0], [X0, Y1]),
    }
    for name, (a, bb) in segs.items():
        B.wall(a, bb, 0.5, "trim", 0, 0.05)                 # stone foundation
        B.wall(a, bb, BRICK_TOP, "wall", 0.35, 0)           # brick first story
        B.wall(a, bb, EAVE, "roof", BRICK_TOP, 0)           # wood-shingle upper (roof mat)
        B.strip(a, bb, 0.5, 0.68, "wall", 0.09)             # brick watertable
    # main gable roof, ridge E-W, generous overhang; shingle gable ends
    B.gable(X0, X1, Y0, Y1, EAVE, RIDGE, axis="x", mat="roof", over=0.5, gable_mat="roof")
    # exposed rafter tails front (north) + rear (south) eaves
    for yy, sgn in ((Y1 + 0.42, 1), (Y0 - 0.42, -1)):
        for i in range(15):
            x = X0 + 0.4 + i * (X1 - X0 - 0.8) / 14
            g.box("trim", [x, EAVE - 0.12, -yy], [0.09, 0.16, 0.55])
    # large gabled dormers, north (triple) + south (pair + small square)
    def dormer(sgn, windows):
        fy = sgn * 6.85            # dormer front plane (set back from eave)
        hw = 2.6                  # half width
        front = ([-hw, fy], [hw, fy]) if sgn > 0 else ([hw, fy], [-hw, fy])
        B.wall(front[0], front[1], 6.95, "roof", 4.1, 0)   # shingled front
        # gable triangle
        g.triangle("roof", P([-hw, fy], 6.95), P([hw, fy], 6.95), P([0, fy], 8.2))
        # dormer roof slopes (ridge N-S) + cheeks
        for sx in (-1, 1):
            B.roof_quad("roof", ([sx * (hw + 0.35), fy + sgn * 0.35], 6.9),
                        ([sx * (hw + 0.35), sgn * 0.6], 6.9),
                        ([0, sgn * 0.6], 8.25), ([0, fy + sgn * 0.35], 8.25))
            B.roof_quad("roof", ([sx * hw, fy], 4.1), ([sx * hw, sgn * 2.2], 5.9),
                        ([sx * hw, sgn * 2.2], 6.95), ([sx * hw, fy], 6.95))
            # exposed rafter tails under dormer eaves
            for k in range(4):
                yy = fy + sgn * (0.1 - k * 0.85)
                g.box("trim", [sx * (hw + 0.22), 6.78, -yy], [0.5, 0.13, 0.09])
        # louver vent in gable
        B.rect(front[0], front[1], 0.5, 0.85, 7.25, 7.72, mat="accent", mullions=2)
        for t, w in windows:
            B.rect(front[0], front[1], t, w, 5.0, 6.72, mullions=2)
    dormer(1, [(0.5, 2.7)])                    # front triple (one wide unit, mullions)
    dormer(-1, [(0.56, 1.9), (0.16, 0.62)])    # rear pair + small square (photo p.3)
    # front (north) ground: triple window centre-west + small square west
    n = segs["north"]
    def at_n(x): return (x - X0) / (2.7 - X0)
    B.rect(n[0], n[1], at_n(-0.9), 2.7, 1.0, 2.85, mullions=2)
    B.rect(n[0], n[1], at_n(-3.9), 0.72, 1.75, 2.55, mullions=0)
    # NE recessed porch: door in west back wall, window south back, pier+post,
    # concrete floor/balustrade east, 3 steps north
    B.door(segs["ne_back_w"][0], segs["ne_back_w"][1], 0.5, w=1.0, h0=0.55, h1=2.6, transom=True)
    B.rect(segs["ne_back_s"][0], segs["ne_back_s"][1], 0.5, 1.0, 1.1, 2.6, mullions=0)
    B.box("trim", 2.7, X1, 4.5, Y1, 0.35, 0.55)                       # concrete porch floor
    g.box("trim", [X1 - 0.3, 1.05, -(Y1 - 0.3)], [0.6, 2.1, 0.6])     # brick pier
    B.column(X1 - 0.3, Y1 - 0.3, 2.1, 4.55, r=0.17, mat="roof", square=True)  # shingled post
    B.box("trim", X1 - 0.18, X1, 4.6, Y1 - 0.65, 0.55, 1.35)          # concrete balustrade east
    B.steps([2.7, Y1], [X1, Y1], 0.45, w=1.7, top=0.55, n=3)
    # SE rear porch frame-enclosed: shingle panels + windows on east/south, steps
    B.wall([X1, -4.5], [X1, Y0], 3.1, "roof", 0.4, 0)
    B.wall([X1, Y0], [2.7, Y0], 3.1, "roof", 0.4, 0)
    B.rect([X1, -4.5], [X1, Y0], 0.5, 1.5, 1.1, 2.6, mullions=1)
    B.door([X1, Y0], [2.7, Y0], 0.35, w=0.95, h0=0.5, h1=2.55, transom=False)
    B.steps([X1, Y0], [2.7, Y0], 0.35, w=1.4, top=0.5, n=3)
    # rear (south) ground: arched-top window, basement window
    s = segs["south"]
    B.arch(s[0], s[1], 0.42, 1.05, 1.05, 2.8)
    B.rect(s[0], s[1], 0.72, 0.9, 0.95, 2.5, mullions=0)
    B.rect(s[0], s[1], 0.42, 0.95, 0.12, 0.55, mullions=0)
    # exterior brick chimney rear, east of centre, through main+dormer roofs
    B.box("trim", 1.55, 2.35, Y0 - 0.55, Y0 + 0.25, 0, 8.45)
    B.box("trim", 1.45, 2.45, Y0 - 0.65, Y0 + 0.35, 8.45, 8.62)
    g.box("accent", [1.95, 8.85, -(Y0 - 0.15)], [0.34, 0.5, 0.34])    # flue pot
    # side windows east/west (inferred regular, neighbours close)
    e = segs["east"]; w = segs["west"]
    for seg in (e, w):
        for t in (0.28, 0.72):
            B.rect(seg[0], seg[1], t, 0.95, 1.05, 2.7, mullions=0)
            B.rect(seg[0], seg[1], t, 0.85, 3.75, 4.55, mullions=0)
    # gable-end attic windows
    for seg in (w, ([X1, Y0], [X1, Y1])):
        B.rect(seg[0], seg[1], 0.5, 0.7, 5.5, 6.4, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Wheeler, Burton K., House", GERS, B,
        [0.58, 0.64, 0.70, 1], [0.38, 0.34, 0.30, 1], [0.15, 0.18, 0.22, 1],
        EAVE, 9.1,
        "Manual bespoke from S7 + Photos pp.1,3 viewed. 1.5-story north-facing house, brick first "
        "story (blue-painted per 1976 text) / wood-shingle upper, E-W gable roof exposed rafters, "
        "large gabled dormers both slopes (front triple window + louver vent), recessed NE porch "
        "brick pier + shingled post + concrete balustrade, enclosed SE rear porch, exterior rear "
        "brick chimney through roofs. Eave 4.35m/ridge 7.3m/chimney pot 9.1m by photo (no Overture "
        "height). Footprint rectangle incl porches fits. No generator, no photo textures.",
        texture="brick")
