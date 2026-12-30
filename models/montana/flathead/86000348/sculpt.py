#!/usr/bin/env python3
"""MANUAL bespoke: Logan Creek Patrol Cabin (86000348), Glacier NP, 1925.
Read nomination description + interior continuation + Photos p.1 exterior
(caption p.2; pp.3,5,7 interiors, captions 4,6,8).
Evidence: one-story rectangular 28x18 ft log structure, corrugated metal-clad
gable roof, metal bent over purlin ends, square-cut crowns of irregular
lengths covered by eaves, saddle-notched logs, concrete+sapling chinking,
concrete foundation, four-light casement windows east+west walls barricaded
with metal bars/wire (interior note: multi-light, two per side elevation),
vertical poles with log brackets midway along east+west walls supporting
eave purlin, 13 purlins, concrete-block exterior chimney north (rear) wall,
concrete front stoop, solid wood door with partial metal sheeting, painted
brown, unique lack of porch/gable overdoor. Interior: vertical-plank door,
pole window/door surrounds.
Photo p.1: front gable end, central plank door, horizontal log courses with
protruding corner crowns, wide eaves, no front windows, no porch.
FOOTPRINT FLAG (major): Overture/OSM polygon ~9.4x9.0m near-square vs
nominated 28x18ft = 8.53x5.49m. Model is evidence form centered in footprint,
ridge along footprint long axis (NE, 27.9deg), door SW gable, chimney NE
(rear/north) gable. Heights: eave 2.55m ridge 4.35m by photo/door proportion;
manifest area-default 5.0/8.25m rejected (flagged).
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
 {'gersId':'8598a4ec-57a9-41a7-8175-b00e0e54246e','version':1,
  'outline':[[-113.764082,48.7238947],[-113.7641935,48.7238533],[-113.7641469,48.7237792],[-113.7640331,48.7238191],[-113.764082,48.7238947]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000348", "8598a4ec-57a9-41a7-8175-b00e0e54246e"
A = math.radians(27.9); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0]); EAVE, RIDGE = 2.55, 4.35
U, V = 4.27, 2.74   # half 28ft, half 18ft

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def W(a, bb, h, mat="wall", h0=0.0, off=0.0): B.wall(T(*a), T(*bb), h, mat, h0, off)
    def R(a, bb, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(*a), T(*bb), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def Q(p4, mat="roof"): g.quad(mat, *[P(T(u, v), h) for u, v, h in p4], u=4, v=2)
    def TRI(p3, mat="wall"): g.triangle(mat, *[P(T(u, v), h) for u, v, h in p3])
    def BOX(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    faces = {"SW": ((-U,-V),(-U,V)), "SE": ((-U,-V),(U,-V)),
             "NE": ((U,V),(U,-V)), "NW": ((U,V),(-U,V))}
    # concrete foundation + log walls with stacked course strips
    for a, bb in faces.values():
        W(a, bb, EAVE); W(a, bb, 0.38, "trim", 0, 0.09)
    course = 0.27
    h = 0.38
    while h < EAVE - 0.05:
        for a, bb in faces.values():
            W(a, bb, min(h+0.07, EAVE), "roof", h, 0.045)       # chinking shadow line
        h += course
    # saddle-notch corner crowns: alternating protruding log ends
    for cu, cv in [(-U,-V),(-U,V),(U,-V),(U,V)]:
        for i in range(8):
            hh = 0.45 + i*course
            if i % 2 == 0: BOX("wall", cu-0.34, cu+0.34, cv-0.15, cv+0.15, hh, hh+0.2)
            else: BOX("wall", cu-0.15, cu+0.15, cv-0.34, cv+0.34, hh, hh+0.2)
    # gable ends (log profile) SW + NE with course strips
    for u in (-U, U):
        TRI([(u,-V,EAVE),(u,V,EAVE),(u,0,RIDGE)])
        for i in range(1, 6):
            hh = EAVE + i*0.3; half = V*(RIDGE-hh)/(RIDGE-EAVE)
            if half > 0.25:
                seg = ((u,-half),(u,half)) if u < 0 else ((u,half),(u,-half))
                W(seg[0], seg[1], hh+0.06, "roof", hh, 0.04)
    # corrugated metal gable roof, wide eaves, ribs, purlin ends
    for sgn in (-1, 1):
        ve = sgn*(V+0.72)
        Q([(-U-0.62,ve,EAVE-0.12),(U+0.62,ve,EAVE-0.12),(U+0.62,0,RIDGE+0.1),(-U-0.62,0,RIDGE+0.1)])
        for i in range(17):                                      # corrugation ribs
            u = -U-0.5 + i*(2*U+1.0)/16
            Q([(u,ve,EAVE-0.08),(u+0.045,ve,EAVE-0.08),(u+0.045,0,RIDGE+0.14),(u,0,RIDGE+0.14)], "accent")
        for i in range(13):                                      # 13 purlin ends under eave
            u = -U+0.35 + i*(2*U-0.7)/12
            BOX("wall", u-0.07, u+0.07, sgn*V-0.05, sgn*(V+0.55), EAVE-0.32, EAVE-0.16)
    BOX("trim", -U-0.62, U+0.62, -0.14, 0.14, RIDGE+0.06, RIDGE+0.2)  # ridge cap
    # vertical poles + log brackets midway on long walls
    for sgn in (-1, 1):
        c = T(0, sgn*(V+0.42)); B.column(c[0], c[1], 0.0, EAVE-0.18, r=0.11, mat="wall", square=True)
        BOX("wall", -0.42, 0.42, sgn*(V+0.3)-0.09, sgn*(V+0.3)+0.09, EAVE-0.42, EAVE-0.24)
    # door SW gable: solid plank + partial metal sheeting, concrete stoop, NO porch
    SW = faces["SW"]
    B.door(T(*SW[0]), T(*SW[1]), 0.5, w=0.95, h0=0.38, h1=2.42, transom=False)
    for du in (-0.3, 0.0, 0.3):                                  # plank grooves
        R(SW[0], SW[1], 0.5+du/(2*V), 0.045, 0.42, 2.38, mat="roof", trim=False)
    R(SW[0], SW[1], 0.5, 0.6, 0.45, 1.15, mat="roof", trim=False)
    R(SW[0], SW[1], 0.5, 0.62, 1.55, 2.3, mat="wall", trim=False)  # solid plank upper (cover glazing)  # metal sheeting lower door
    BOX("trim", -U-0.85, -U+0.05, -0.75, 0.75, 0, 0.38)         # concrete stoop
    BOX("trim", -U-1.15, -U-0.8, -0.6, 0.6, 0, 0.19)
    # windows: two four-light casements per long wall, bars/wire
    for name in ("SE", "NW"):
        a, bb = faces[name]
        for t in (0.28, 0.72):
            R(a, bb, t, 0.85, 1.25, 2.15, mull=1)
            R(a, bb, t, 0.85, 1.66, 1.74, mat="trim", trim=False)   # horizontal light bar
            for s in (-0.28, 0.28):                                  # security bars
                R(a, bb, t+s/ (2*U), 0.04, 1.22, 2.18, mat="trim", trim=False)
    # concrete-block exterior chimney NE (rear/north) gable
    BOX("trim", U-0.05, U+0.68, -0.48, 0.48, 0, 4.95)
    for hh in [0.6*i for i in range(1, 8)]:                      # block courses
        BOX("roof", U+0.62, U+0.7, -0.48, 0.48, hh, hh+0.045)
    BOX("trim", U-0.12, U+0.75, -0.56, 0.56, 4.82, 4.98)
    BOX("accent", U+0.12, U+0.5, -0.2, 0.2, 4.98, 5.08)         # flue opening cap
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Logan Creek Patrol Cabin", GERS, B,
        [0.42,0.30,0.20,1],[0.45,0.46,0.46,1],[0.16,0.19,0.22,1], EAVE, RIDGE,
        "Manual bespoke from nomination+Photos p.1 exterior viewed. 28x18ft saddle-notched log cabin, corrugated metal gable roof w/ purlin ends + midway eave poles, 2 barred 4-light casements per long wall, plank door + concrete stoop, NO porch, concrete-block chimney NE gable. Evidence form centered in near-square OSM footprint (major mismatch flagged). Eave 2.55m ridge 4.35m; area-default 5.0/8.25 rejected. No generator, no photo textures.",
        texture="clapboard")
