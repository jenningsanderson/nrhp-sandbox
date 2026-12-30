#!/usr/bin/env python3
"""MANUAL bespoke: I.G. Baker House (80002403), 1867, Fort Benton.
Read S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10; p.1 east elevation
looking west, p.3 east+north elevations looking southwest, interiors/sign).
Evidence: one-story four-room rectangular adobe covered with clapboard
siding, 46x38 ft (14.0x11.6m), four windows across front with door in
centre, lean-to/catslide gabled roof, front portico extends almost across
front on four columns with shed roof, enclosed rear porch 4 ft wide across
entire back under main roof, left-side rear room extended 5 ft beyond front
with window facing front; 1876 remodel: clapboard, shingle roof, portico;
exterior restored to 1876. Photo p.1: white clapboard, symmetrical 2+door+2,
portico over middle bays on 4 slender columns, shingle side-gable roof;
p.3: plain north gable end, catslide rear slope.
FOOTPRINT: rotated rectangle 13.7x12.8m in uv (u=144.8deg NW along front,
v=SW inward) - fits 46ft front + depth incl. portico/rear porch. Front
faces NE to Front St (east elevation). Heights: Overture ML 8.05m rejected
(one-story house; adjacent building in photo) - eave 3.35m, ridge 5.55m
offset toward front for catslide, rear eave 2.55m, by photo proportion.
Local: u NW along front, v SW inward. Main v -5.0..6.6, portico to v=-6.7.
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
 {'gersId':'705f6643-e338-440a-abbb-5fafc82ecc85','version':8,
  'outline':[[-110.6662061,47.8188717],[-110.6663561,47.8189427],[-110.6664544,47.818849],[-110.6664378,47.8188411],[-110.6664523,47.8188274],[-110.6664008,47.818803],[-110.6663864,47.8188168],[-110.6663044,47.818778],[-110.6662826,47.8187988],[-110.6662633,47.8187897],[-110.6662625,47.8187893],[-110.6662457,47.8188053],[-110.6662452,47.8188058],[-110.6662389,47.8188118],[-110.6662341,47.8188164],[-110.6662284,47.8188218],[-110.6662279,47.8188223],[-110.6662112,47.8188382],[-110.6662106,47.8188388],[-110.6662114,47.8188392],[-110.6662307,47.8188483],[-110.6662061,47.8188717]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002403", "705f6643-e338-440a-abbb-5fafc82ecc85"
_ang = math.radians(144.8)
EU = (math.cos(_ang), math.sin(_ang)); EV = (-EU[1], EU[0])  # u NW, v SW
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, VF, VR = -7.0, 7.0, -5.0, 6.6     # 14.0 x 11.6 m
EAVE, RIDGE, REAR_EAVE, RIDGE_V = 3.35, 5.55, 2.55, -0.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(0, 0.8); g = B.g
    front = S(U0, VF, U1, VF); rear = S(U1, VR, U0, VR)
    B.wall(front[0], front[1], EAVE, "wall")
    B.wall(rear[0], rear[1], REAR_EAVE, "wall")          # enclosed rear porch
    for u in (U0, U1):                                    # gable ends
        seg = S(u, VF, u, VR) if u == U1 else S(u, VR, u, VF)
        B.wall(seg[0], seg[1], EAVE, "wall")
        # gable infill above eave: front slope up to ridge, catslide down
        # crossing eave height at v=4.68 (rear wall rectangle covers below)
        g.triangle("wall", P(T(u, VF), EAVE), P(T(u, 4.68), EAVE), P(T(u, RIDGE_V), RIDGE))
    # catslide roof: short front slope, long rear slope to rear-porch eave
    g.quad("roof", P(T(U0-0.4, VF-0.45), EAVE), P(T(U1+0.4, VF-0.45), EAVE),
           P(T(U1+0.4, RIDGE_V), RIDGE), P(T(U0-0.4, RIDGE_V), RIDGE), u=6, v=2)
    g.quad("roof", P(T(U1+0.4, VR+0.4), REAR_EAVE), P(T(U0-0.4, VR+0.4), REAR_EAVE),
           P(T(U0-0.4, RIDGE_V), RIDGE), P(T(U1+0.4, RIDGE_V), RIDGE), u=6, v=3)
    # left-side (SE, u<0) rear-room extension projecting beyond front
    seg = S(-7.0, -6.15, -4.9, -6.15); B.wall(seg[0], seg[1], EAVE, "wall")
    seg2 = S(-4.9, -6.15, -4.9, VF); B.wall(seg2[0], seg2[1], EAVE, "wall")
    B.rect(seg[0], seg[1], 0.5, 1.0, 0.95, 2.65, mullions=1)
    # front: 2 windows + centre door + 2 windows (one on extension above)
    def at(u): return (u-U0)/(U1-U0)
    for u in (-2.9, 2.9, 5.6):
        B.rect(front[0], front[1], at(u), 1.05, 0.95, 2.65, mullions=1)
    B.rect(front[0], front[1], 0.5, 1.15, 0.12, 2.6, mat="accent", mullions=1)
    B.steps(front[0], front[1], 0.5, w=1.9, top=0.24, n=2)
    # portico: shed roof almost across front (middle ~9.6m), 4 slender columns
    g.quad("roof", P(T(-4.8, -6.85), 2.95), P(T(4.8, -6.85), 2.95),
           P(T(4.8, VF+0.1), 3.3), P(T(-4.8, VF+0.1), 3.3), u=5, v=1)
    B.strip(S(-4.8, -6.85, 4.8, -6.85)[0], S(-4.8, -6.85, 4.8, -6.85)[1],
            2.78, 2.97, "trim", 0.03)                     # portico fascia
    for u in (-4.55, -1.55, 1.55, 4.55):
        c = T(u, -6.65); B.column(c[0], c[1], 0, 2.82, r=0.085, mat="trim")
    # porch deck
    a, bb, c, d = T(-4.8, -6.85), T(4.8, -6.85), T(4.8, VF), T(-4.8, VF)
    g.quad("trim", P(a, 0.14), P(bb, 0.14), P(c, 0.14), P(d, 0.14), u=5, v=1, normal=[0, 1, 0])
    # gable ends: plain north (photo p.3), one window south end
    seg = S(U0, VR, U0, VF)
    B.rect(seg[0], seg[1], 0.45, 0.95, 0.95, 2.5, mullions=1)
    # rear enclosed porch: band of windows + door
    for u in (-5.2, -2.6, 2.6, 5.2):
        B.rect(rear[0], rear[1], (U1-u)/(U1-U0), 1.15, 0.95, 2.25, mullions=1)
    B.door(rear[0], rear[1], 0.5, w=1.0, h0=0.1, h1=2.3, transom=False)
    # foundation strip
    for seg in [front, rear]:
        B.strip(seg[0], seg[1], 0, 0.32, "trim", 0.05)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Baker, I. G., House", GERS, B,
        [1.0, 0.99, 0.96, 1], [0.42, 0.38, 0.34, 1], [0.18, 0.22, 0.26, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. White clapboard "
        "over adobe, 46x38ft one-story, catslide gable roof (ridge offset to "
        "front, rear eave 2.55m over enclosed rear porch), front portico shed "
        "roof on 4 slender columns, 2+door+2 front, left extension window, "
        "plain north gable end. Eave 3.35m ridge 5.55m by photo proportion "
        "(Overture ML 8.05m rejected for one-story house, flagged). "
        "Footprint rotated rectangle fits front+portico depth, front NE. "
        "No generator, no photo textures.",
        texture="clapboard")
