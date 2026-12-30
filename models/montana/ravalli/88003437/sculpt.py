#!/usr/bin/env python3
"""MANUAL bespoke model: Lost Horse Fireman's Cabin (88003437), Darby.
Read Section 7 (.cache-nrhp-text/88003437.txt) + viewed Photos PDF pp.1,3,5
(sheet 6pp; cache-first, no NPS fetch). No generic generator, no photo textures.
Evidence: 18x24ft cabin, 8-10in lodgepole logs saddle-notched, 11 logs high,
concrete foundation, drive-through porch east 12x20ft on 10in posts / mortared
stone, 4ft pole railing, 32in Z-frame door centered east + fixed 8-pane
44x28in window each side, sliding 46x28in centered north+south walls, west
Z-door + fixed windows (text placement contradictory, photo p.1 followed),
cedar-shingle roof, log rafters/purlins/ridgepole exposed, porch log joists/
rafters, brick chimney 18x28in slightly south-west of center.
Footprint: Overture polygon (Lost Horse Work Center, provisional match) is a
rotated cabin+porch outline: local u=31deg (east-ish) main u[-4.7,2.0]
v[-4.5,4.5] (6.7x9.0m vs text 5.5x7.3m, oversized ~1.2x, flagged), porch
u[2.0,5.3] v[-3.3,3.5] (3.3x6.8 vs text 3.7x6.1). Heights: eave 2.65m
(11 logs), ridge 4.85, porch ridge 4.15 by photo proportion; Overture
height 2.45m is eave-level only.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'34e26e10-4004-4da1-a347-4ee69105cb59','version':2,
  'outline':[[-114.4934438,46.1307755],[-114.4935111,46.1307476],[-114.4934507,46.1306776],[-114.4933754,46.1307087],[-114.4933836,46.1307182],[-114.4933469,46.1307334],[-114.4933929,46.1307867],[-114.4934375,46.1307682],[-114.4934438,46.1307755]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "88003437", "34e26e10-4004-4da1-a347-4ee69105cb59"
EAVE, RIDGE, P_EAVE, P_RIDGE = 2.65, 4.85, 2.55, 4.15
ANG = math.radians(31); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                if key == "positions":
                    a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1])
                else:
                    a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def log_wall(B, a, b, h=EAVE):
    """11 horizontal logs: proud bands + dark tar-chinking lines."""
    B.wall(a, b, h, "wall", 0.28, 0.0)
    for i in range(11):
        h0 = 0.28 + i*(h-0.28)/11
        B.strip(a, b, h0, h0+0.045, "accent", 0.055)          # chinking shadow
        B.strip(a, b, h0+0.10, h0+0.16, "wall", 0.045)        # log crown highlight

def z_door(B, a, b, t, w=0.81):
    B.door(a, b, t, w=w, h0=0.30, h1=2.32, double=False, transom=False)
    for hh in (0.62, 1.28, 1.95):                              # Z-frame ledges
        B.poly(a, b, t, w*0.9, [(-.5, hh), (.5, hh), (.5, hh+0.13), (-.5, hh+0.13)], "trim", 0.10)

def build():
    pts, _b = footprint(GERS)
    loc = [[-4.7, -4.5], [2.0, -4.5], [2.0, 4.5], [-4.7, 4.5]]  # main cabin
    B = Builder(loc); g = B.g
    south, east, north, west = (loc[0], loc[1]), (loc[1], loc[2]), (loc[2], loc[3]), (loc[3], loc[0])
    B.box("trim", -4.85, 2.15, -4.65, 4.65, 0.0, 0.30)         # concrete foundation
    for a, b in (south, east, north, west):
        log_wall(B, a, b)
    # saddle-notch corner crowns: alternating log ends past each corner
    for cx, cy in loc:
        sx = 1 if cx > 0 else -1; sy = 1 if cy > 0 else -1
        for i in range(11):
            hh = 0.40 + i*0.215
            if i % 2 == 0:
                B.box("wall", min(cx, cx+sx*0.34), max(cx, cx+sx*0.34), cy-0.11, cy+0.11, hh-0.10, hh+0.10)
            else:
                B.box("wall", cx-0.11, cx+0.11, min(cy, cy+sy*0.34), max(cy, cy+sy*0.34), hh-0.10, hh+0.10)
    # roof: gable ridge along v, cedar shingles, exposed purlin/ridge ends
    B.gable(-4.7, 2.0, -4.5, 4.5, EAVE, RIDGE, axis="y", mat="roof", over=0.45, gable_mat="wall")
    for vv in (-4.95, 4.95):
        for uu, hh in ((-3.6, 3.35), (-1.35, RIDGE-0.12), (0.9, 3.35)):
            B.box("trim", uu-0.09, uu+0.09, min(vv, vv*0.92), max(vv, vv*0.92), hh-0.09, hh+0.09)
    for i in range(9):                                          # rafter tails E/W eaves
        vv = -4.0 + i*1.0
        B.box("trim", 1.85, 2.45, vv-0.05, vv+0.05, EAVE-0.16, EAVE-0.04)
        B.box("trim", -5.15, -4.55, vv-0.05, vv+0.05, EAVE-0.16, EAVE-0.04)
    # east wall (under porch): centered door, 44x28in 8-pane windows each side
    z_door(B, east[0], east[1], 0.5)
    for t in (0.26, 0.74):
        B.rect(east[0], east[1], t, 1.12, 1.25, 1.96, mat="accent", mullions=3)
    # west wall per photo p.1: large window north, door, small window south
    B.rect(west[0], west[1], 0.22, 1.12, 1.25, 1.96, mat="accent", mullions=3)
    z_door(B, west[0], west[1], 0.52)
    B.rect(west[0], west[1], 0.78, 0.61, 1.25, 1.96, mat="accent", mullions=1)
    # north/south gable walls: centered sliding 46x28in window
    B.rect(north[0], north[1], 0.5, 1.17, 1.25, 1.96, mat="accent", mullions=1)
    B.rect(south[0], south[1], 0.5, 1.17, 1.25, 1.96, mat="accent", mullions=1)
    # brick chimney slightly south-west of center
    B.box("trim", -2.05, -1.60, -0.95, -0.25, 3.4, 5.35)
    B.box("accent", -2.12, -1.53, -1.02, -0.18, 5.35, 5.48)
    # --- drive-through porch east: posts, stone piers, pole railing, gable ---
    B.box("wall", 2.0, 5.35, -3.45, 3.65, 0.0, 0.22)           # porch floor/stone base
    posts = [-3.05, -1.02, 1.02, 3.25]
    for vv in posts:
        B.box("trim", 4.82, 5.28, vv-0.24, vv+0.24, 0.28, 0.62)  # mortared stone pier
        B.column(5.05, vv, 0.55, P_EAVE, r=0.13, mat="wall")      # 10in post
        B.box("wall", 4.92, 5.18, vv-0.07, vv+0.07, P_EAVE-0.55, P_EAVE-0.05)  # brace block
    for v0, v1 in zip(posts, posts[1:]):                        # 4ft pole railing, front
        for hh in (0.72, 1.08, 1.42):
            B.box("wall", 4.99, 5.11, v0+0.1, v1-0.1, hh, hh+0.09)
        for k in range(1, 5):
            vv = v0 + (v1-v0)*k/5
            B.box("wall", 5.0, 5.10, vv-0.04, vv+0.04, 0.55, 1.45)
    B.box("wall", 4.88, 5.22, -3.35, 3.55, P_EAVE-0.18, P_EAVE+0.02)  # front log beam
    B.gable(2.0, 5.3, -3.3, 3.5, P_EAVE, P_RIDGE, axis="x", mat="roof", over=0.35, gable_mat="wall")
    # vertical-board porch gable front + sign plaque (p.3)
    for k in range(9):
        vv = -2.7 + k*0.72
        hh = P_RIDGE - abs(vv-0.1)/3.4*(P_RIDGE-P_EAVE)
        B.box("accent", 5.30, 5.36, vv-0.03, vv+0.03, P_EAVE, max(P_EAVE+0.1, hh-0.08))
    g.triangle("wall", [5.18, P_EAVE, 3.3], [5.18, P_EAVE, -3.5], [5.18, P_RIDGE-0.05, -0.1],
               normal=[1, 0, 0])  # vertical-board porch gable front plane (p.3)
    B.box("trim", 5.32, 5.40, -0.35, 0.55, 3.05, 3.55)
    for i in range(4):                                          # porch ceiling joists
        uu = 2.5 + i*0.85
        B.box("wall", uu-0.06, uu+0.06, -3.25, 3.45, P_EAVE-0.22, P_EAVE-0.08)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Lost Horse Fireman's Cabin (24RA197)", GERS, B,
                wall=[0.42, 0.30, 0.19, 1], roof=[0.40, 0.34, 0.27, 1],
                accent=[0.16, 0.14, 0.12, 1], eave=EAVE, total=RIDGE,
                note="Manual model from nomination Section 7 + Photos pp.1,3,5; "
                     "11-log walls eave 2.65m, ridge 4.85m, drive-through porch "
                     "east; Overture footprint is rotated cabin+porch outline "
                     "oversized ~1.2x vs text 18x24ft+12x20ft porch (flagged), "
                     "Overture height 2.45m is eave-level.",
                texture="clapboard")

if __name__ == "__main__":
    main()
