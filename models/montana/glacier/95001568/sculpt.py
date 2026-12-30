#!/usr/bin/env python3
"""MANUAL bespoke: Goathaunt Bunkhouse (95001568), Glacier NP, 1930.
Read S7 + Photos pp.1 (view NW = front SE elevation), 3 (view SW = rear).
Evidence: small one-story wood-frame, simple rectangular footprint,
concrete-pier foundation; board-and-batten upper walls, six courses of
10in horizontal lapped siding (8in to weather) lower; tar-paper side-gable
roof, exposed rafter ends, metal vent in south (rear) gable slope; front
offset vertical-plank door flanked to west by 6/6 double-hung wood window;
rear and side elevations each a 6/6 window; remnants of dark brown finish.
Photo: dark weathered boards, light-washed roof, door left/window right
on front (west is right facing SE), leaning panel = debris, not modeled.
FOOTPRINT FLAG (MAJOR): Overture polygon 22.7x11.0m is far larger than
this small bunkhouse (boundary ~30x30ft) - apparently merged/wrong
(boathouse area). Evidence cabin 7.6x4.6m sculpted centred, ridge NE-SW
matching polygon long axis (67deg) and photo view directions; rest of
polygon left empty. Heights: manifest total 7.85m rejected; eave 2.65m,
ridge 4.15m by photo proportion.
Local: u NE along front, v NW depth. EU=(.39,.92) EV=(-.92,.39).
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
 {'gersId':'649d0264-1cee-4d51-a286-02e760036b35','version':1,
  'outline':[[-113.8988168,48.9609154],[-113.8989557,48.9609536],[-113.8990764,48.960764],[-113.8989375,48.9607259],[-113.8988168,48.9609154]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95001568", "649d0264-1cee-4d51-a286-02e760036b35"
EU = (0.391, 0.920); EV = (-0.920, 0.391)
def T(u, v): return [(u - 3.8) * EU[0] + (v - 2.3) * EV[0], (u - 3.8) * EU[1] + (v - 2.3) * EV[1]]
L, W, EAVE, RIDGE = 7.6, 4.6, 2.65, 4.15
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(L / 2, W / 2)
    front = (T(0, 0), T(L, 0)); ne = (T(L, 0), T(L, W))
    rear = (T(L, W), T(0, W)); sw = (T(0, W), T(0, 0))
    for seg in (front, ne, rear, sw):
        B.wall(seg[0], seg[1], EAVE, "wall", 0.35, 0)          # board-and-batten upper (texture)
        B.wall(seg[0], seg[1], 1.25, "accent", 0.35, 0.03)     # lapped siding lower band
        for h in (0.62, 0.87, 1.12):                            # lap courses
            B.strip(seg[0], seg[1], h, h + 0.045, "trim", 0.055)
    # concrete piers
    yaw = math.atan2(-EU[1], EU[0])
    for u in (0.4, 2.6, 5.0, 7.2):
        for v in (0.25, W - 0.25):
            c = T(u, v); g.box("trim", [c[0], 0.18, -c[1]], [0.42, 0.36, 0.42], yaw=yaw)
    # side-gable roof, ridge along u, generous eaves (photo)
    for a, bb, c, d in [(T(-0.35, -0.42), T(L + 0.35, -0.42), T(L + 0.35, W / 2), T(-0.35, W / 2)),
                        (T(L + 0.35, W + 0.42), T(-0.35, W + 0.42), T(-0.35, W / 2), T(L + 0.35, W / 2))]:
        g.quad("roof", P(a, EAVE - 0.12), P(bb, EAVE - 0.12), P(c, RIDGE), P(d, RIDGE), u=6, v=2)
    for u in (0, L):  # gable triangles, board-and-batten
        g.triangle("wall", P(T(u, 0), EAVE), P(T(u, W), EAVE), P(T(u, W / 2), RIDGE))
    # exposed rafter ends under front/rear eaves
    for seg in (front, rear):
        for i in range(11):
            B.rect(seg[0], seg[1], (i + 0.5) / 11, 0.09, EAVE - 0.28, EAVE - 0.02, mat="trim", trim=False, mullions=0)
    # metal vent in rear (south) roof slope, near NE end (photo p.1 small vent)
    c = T(6.4, W / 2 + 0.9)
    g.cylinder("trim", [c[0], 3.55, -c[1]], 0.11, 0.75, segments=8)
    g.cylinder("accent", [c[0], 4.28, -c[1]], 0.17, 0.12, segments=8)
    # FRONT: offset plank door (SW of centre in plan = left in photo), 6/6 window west of door
    B.door(front[0], front[1], 2.9 / L, w=0.92, h0=0.35, h1=2.35, transom=False)
    B.poly(front[0], front[1], 2.9 / L, 0.8, [(-.5, 1.4), (.5, 1.4), (.5, 2.3), (-.5, 2.3)], "accent", 0.10)  # solid plank door over glazed panel
    for du in (-0.28, 0, 0.28):  # plank grooves
        B.rect(front[0], front[1], (2.9 + du) / L, 0.045, 0.4, 2.3, mat="trim", trim=False, mullions=0)
    B.rect(front[0], front[1], 5.6 / L, 0.92, 1.15, 2.35, mullions=2)  # 6/6 window
    B.rect(front[0], front[1], 5.6 / L, 0.92, 1.71, 1.78, mat="trim", trim=False, mullions=0)
    # REAR + gable-end windows, each 6/6
    B.rect(rear[0], rear[1], 1 - 3.8 / L, 0.92, 1.15, 2.35, mullions=2)
    B.rect(rear[0], rear[1], 1 - 3.8 / L, 0.92, 1.71, 1.78, mat="trim", trim=False, mullions=0)
    for seg in (ne, sw):
        B.rect(seg[0], seg[1], 0.5, 0.85, 1.15, 2.3, mullions=2)
        B.rect(seg[0], seg[1], 0.5, 0.85, 1.68, 1.75, mat="trim", trim=False, mullions=0)
    # door step stone
    c = T(2.9, -0.45); g.box("trim", [c[0], 0.14, -c[1]], [1.2, 0.28, 0.7], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Goathaunt Bunkhouse", GERS, B,
        [0.38, 0.27, 0.19, 1], [0.58, 0.56, 0.52, 1], [0.16, 0.12, 0.09, 1], EAVE, 4.35,
        "Manual bespoke from S7 + Photos pp.1,3 viewed. Small dark-brown board-and-batten bunkhouse, lapped-siding lower band, tar-paper side-gable roof eave 2.65m/ridge 4.15m by photo proportion (manifest 7.85m rejected), exposed rafter ends, rear-slope metal vent, offset plank door, 6/6 windows front/rear/gable ends, concrete piers. FOOTPRINT MAJOR: 22.7x11.0m polygon far larger than cabin; 7.6x4.6m evidence form centred on polygon axis. No generator, no photo textures.",
        texture="clapboard")
