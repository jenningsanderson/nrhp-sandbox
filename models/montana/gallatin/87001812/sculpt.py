#!/usr/bin/env python3
"""MANUAL bespoke: Kolble House (87001812), 716 S. Black, Bozeman, c.1912.
Read nomination text + Photos p.1 (looking east: west front + north side),
caption p.2. Evidence: small Queen Anne, detached 2-story, square plan,
hipped-roof front porch on turned columns, one-bay symmetrical facade,
central entrance, 1/1 double-hung + large cottage window with transom,
frame shiplap siding, shingles in gable ends, rubble foundation, gable roof
green asphalt shingles, returning boxed overhanging eaves, decorative
woodwork / ornate gable screen, shed dormer north, two brick chimneys
(NW corner + centre), roof axis perpendicular to street, gable-roofed rear
addition, barn at rear (not modelled). Footprint 16.3x7.5m E-W: interpreted
as porch (W) + square main block + rear addition (E); flagged. Heights by
photo proportion eave 5.6m / ridge 8.9m (USGS lidar 7.3m sits mid-roof;
manifest total 10.87m rejected). Local u W->E, v S->N.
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
 {'gersId':'6e01cd68-e6c1-424d-b6d2-1ed4f06b3181','version':1,
  'outline':[[-111.0354593,45.6713232],[-111.0352508,45.67132],[-111.0352487,45.671387],[-111.0354572,45.6713902],[-111.0354593,45.6713232]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001812", "6e01cd68-e6c1-424d-b6d2-1ed4f06b3181"
EU = (0.999, -0.022); EV = (0.022, 0.999); ORIGIN = (-8.19, -3.53)
def T(u, v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
V = 7.5; EAVE, TOTAL = 5.6, 8.9

def gable_roof(B, u0, u1, v0, v1, eave, top, over=0.35):
    g = B.g; rv = (v0+v1)/2
    g.quad("roof", P(T(u0-over,v0-over),eave), P(T(u1+over,v0-over),eave),
           P(T(u1+over,rv),top), P(T(u0-over,rv),top), u=4, v=2)
    g.quad("roof", P(T(u1+over,v1+over),eave), P(T(u0-over,v1+over),eave),
           P(T(u0-over,rv),top), P(T(u1+over,rv),top), u=4, v=2)
    for u in (u0, u1):
        g.triangle("wall", P(T(u,v0),eave), P(T(u,v1),eave), P(T(u,rv),top))

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main square block u 1.9..9.4, rear addition u 9.4..16.3
    for (u0, u1, h) in [(1.9, 9.4, EAVE), (9.4, 16.3, 4.0)]:
        for seg in [S(u0,0,u1,0), S(u1,0,u1,V), S(u1,V,u0,V), S(u0,V,u0,0)]:
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.62, "trim", 0.08)       # rubble foundation
            B.strip(seg[0], seg[1], h-0.28, h, "trim", 0.14)     # boxed eave/frieze
    gable_roof(B, 1.9, 9.4, 0, V, EAVE, TOTAL)
    gable_roof(B, 9.4, 16.3, 0.5, V-0.5, 4.0, 6.35)
    front = S(1.9, V, 1.9, 0)   # west facade, t: N->S
    # upper pair + ornate gable screen (fan) in shingled gable
    for t in (0.38, 0.62):
        B.rect(front[0], front[1], t, 0.95, 3.7, 5.25, mullions=0)
    B.disc(front[0], front[1], 0.5, 1.15, 7.5, mat="trim", ring=True, seg=18)
    B.disc(front[0], front[1], 0.5, 0.55, 7.5, mat="accent", off=0.11, seg=18)
    for t in (0.28, 0.72):  # gable screen side scrolls as small discs
        B.disc(front[0], front[1], t, 0.5, 6.7, mat="trim", seg=12)
    # ground: central door, cottage window w/ transom S, 1/1 window N
    B.door(front[0], front[1], 0.5, w=1.05, h0=0.65, h1=2.85, transom=True)
    B.rect(front[0], front[1], 0.78, 1.55, 1.15, 2.75, mullions=1)
    B.rect(front[0], front[1], 0.78, 1.55, 2.82, 3.18, mat="trim", trim=False, mullions=2)
    B.rect(front[0], front[1], 0.2, 0.95, 1.25, 2.9, mullions=0)
    # hipped front porch u 0..1.9, turned columns, spindle railing, steps
    B.hip(0, 0, 0, 0, 0, 0, 0) if False else None
    # porch hip roof in uv (ridge along v)
    pe, pt = 3.5, 4.35
    g.quad("roof", P(T(-0.25,-0.25),pe), P(T(-0.25,V+0.25),pe), P(T(0.95,V-1.1),pt), P(T(0.95,1.1),pt), u=3, v=1)
    g.quad("roof", P(T(2.0,V+0.2),pe+0.25), P(T(-0.25,V+0.25),pe), P(T(0.95,V-1.1),pt), P(T(2.0,V-1.1),pt), u=1, v=1)
    g.quad("roof", P(T(-0.25,-0.25),pe), P(T(2.0,-0.2),pe+0.25), P(T(2.0,1.1),pt), P(T(0.95,1.1),pt), u=1, v=1)
    for v in (0.45, 2.6, 4.9, 7.05):
        c = T(0.28, v); B.column(c[0], c[1], 0.62, pe, r=0.09)
    # porch deck + railing (spindle band) + lattice skirt
    for seg in [S(0,0.1,0,V-0.1), S(0,V-0.1,1.9,V-0.1), S(1.9,0.1,0,0.1)]:
        B.strip(seg[0], seg[1], 0.1, 0.62, "trim", 0.02)
        B.strip(seg[0], seg[1], 1.28, 1.42, "trim", 0.03)
        n, L = B.outward(seg[0], seg[1])
        for i in range(int(L/0.28)):
            B.rect(seg[0], seg[1], (i+0.5)/int(L/0.28), 0.07, 0.68, 1.28, mat="trim", trim=False, mullions=0)
    B.steps(S(0,V,0,0)[0], S(0,V,0,0)[1], 0.5, w=1.6, top=0.62, n=3)
    # north side: windows + shed dormer; south side windows
    north = S(1.9, V, 16.3, V); south = S(16.3, 0, 1.9, 0)
    for t in (0.14, 0.34, 0.62, 0.85):
        B.rect(north[0], north[1], t, 0.95, 1.3, 2.9, mullions=0)
    for t in (0.2, 0.42):
        B.rect(north[0], north[1], t, 0.9, 3.8, 5.2, mullions=0)
    for t in (0.12, 0.32, 0.55, 0.8):
        B.rect(south[0], south[1], t, 0.95, 1.3, 2.9, mullions=0)
    for t in (0.18, 0.4):
        B.rect(south[0], south[1], t, 0.9, 3.8, 5.2, mullions=0)
    # shed dormer on north roof slope u 4.2..7.2
    for seg in [S(4.2,V-0.1,7.2,V-0.1), S(7.2,V-0.1,7.2,V-1.7), S(4.2,V-1.7,4.2,V-0.1)]:
        B.wall(seg[0], seg[1], 6.85, "wall", 5.35, 0)
    for t in (0.28, 0.72):
        B.rect(S(4.2,V-0.1,7.2,V-0.1)[0], S(4.2,V-0.1,7.2,V-0.1)[1], t, 0.85, 5.65, 6.7, mullions=0)
    g.quad("roof", P(T(4.0,V+0.15),6.9), P(T(7.4,V+0.15),6.9),
           P(T(7.4,V-1.9),7.55), P(T(4.0,V-1.9),7.55), u=2, v=1)
    # rear (east) door + window
    rear = S(16.3, 0.5, 16.3, V-0.5)
    B.door(rear[0], rear[1], 0.5, w=1.0, h0=0.62, h1=2.75, transom=False)
    B.rect(rear[0], rear[1], 0.82, 0.85, 1.4, 2.7, mullions=0)
    # two brick chimneys: tall NW exterior + centre (photo: NW stack dominant)
    for (u, v, h, w) in [(3.3, V-0.55, 9.35, 0.68), (6.4, V/2, 9.25, 0.62)]:
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], (h+2.6)/2, -c[1]], [w, h-2.6, w], yaw=yaw)
        g.box("trim", [c[0], h-0.09, -c[1]], [w+0.18, 0.18, w+0.18], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Kolble House", GERS, B,
        [0.82,0.79,0.70,1], [0.25,0.38,0.30,1], [0.45,0.29,0.22,1], EAVE, TOTAL,
        "Manual bespoke from nomination text + Photos p.1 viewed (looking east). Queen Anne shiplap, west gable with ornate fan screen, hipped porch on turned columns with spindle railing, green gable roof, shed dormer north, NW + centre brick chimneys, rear gable addition. Footprint read as porch+square main+rear addition; eave/ridge by photo proportion. No generator, no photo textures.",
        texture="clapboard")
