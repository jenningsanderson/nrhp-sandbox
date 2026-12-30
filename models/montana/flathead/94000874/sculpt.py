#!/usr/bin/env python3
"""MANUAL bespoke: Boyd's Shop (94000874), Kalispell, ca.1913 blacksmith shop.
Read nomination S7/S8 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12:
SE, S, W, NW, NE, E views, Dec 1992).
Evidence: front-gabled wood-frame shop, tall shiplap FALSE FRONT (south),
pressed-metal brick-pattern sides/rear, metal roof, exposed rafter tails,
covered row of east windows, shed-roofed metal-clad addition on west side,
front sliding garage door on outside track with person door cut into it,
sign board above door, pebbly concrete foundation, ghost lettering east.
Footprint (OSM via Overture): rotated rectangle 8.95 x 24.2 m, long axis
NNE. Interpreted as main block (east 7.05 m) + west shed addition (1.9 m,
rear 60%) inside the traced outline -- flagged in REVIEW.
Heights Overture-rooted: eave 3.98, total (false front) 6.61; ridge 5.85
by photo proportion behind false front.
Local: u east along front (0..8.95), v north along length (0..24.18),
origin at SW footprint corner. B.c reset per sub-block so Builder.outward
faces away from that block.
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
 {'gersId':'31ee7744-5f16-4fdc-879e-a2fe81a14967','version':2,
  'outline':[[-114.3174129,48.1972327],[-114.3172964,48.1972515],[-114.3173734,48.1974635],[-114.3174899,48.1974447],[-114.3174129,48.1972327]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000874", "31ee7744-5f16-4fdc-879e-a2fe81a14967"
A = (-1.5, -12.8)                      # SW footprint corner (plan m)
EU = (0.972, 0.235); EV = (-0.235, 0.972)
def T(u, v): return [A[0] + u * EU[0] + v * EV[0], A[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE, FALSE = 3.98, 5.85, 6.61
MU0, MU1, LEN = 1.9, 8.95, 24.18       # main block u-range, length

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T((MU0 + MU1) / 2, LEN / 2)
    front = S(MU0, 0, MU1, 0); east = S(MU1, 0, MU1, LEN)
    rear = S(MU1, LEN, MU0, LEN); west = S(MU0, LEN, MU0, 0)
    # main walls: false front rises full FALSE height, sides to eave
    B.wall(front[0], front[1], FALSE, "wall", 0, 0)
    B.wall(east[0], east[1], EAVE, "wall", 0, 0)
    B.wall(rear[0], rear[1], EAVE, "wall", 0, 0)
    B.wall(west[0], west[1], EAVE, "wall", 0, 0)
    for seg in (front, east, rear, west):   # pebbly concrete foundation
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.05)
    # false-front cap + corner boards
    B.strip(front[0], front[1], FALSE - 0.18, FALSE, "trim", 0.09)
    for t in (0.015, 0.985):
        B.rect(front[0], front[1], t, 0.22, 0.38, FALSE - 0.18,
               mat="wall", trim=False, mullions=0)
    # gable roof: ridge along v at main centre, overhang eaves E/W
    uc = (MU0 + MU1) / 2
    for ua, ub in ((MU0 - 0.32, uc), (MU1 + 0.32, uc)):
        g.quad("roof", P(T(ua, 0.28), EAVE), P(T(ua, LEN + 0.25), EAVE),
               P(T(ub, LEN + 0.25), RIDGE), P(T(ub, 0.28), RIDGE), u=8, v=2)
    # rear gable triangle (pressed metal) + small vent
    g.triangle("wall", P(T(MU0, LEN), EAVE), P(T(MU1, LEN), EAVE), P(T(uc, LEN), RIDGE))
    B.disc(rear[0], rear[1], 0.5, 0.45, 4.75, "accent", 0.08, ring=True)
    # exposed rafter tails under both eaves
    yaw = math.atan2(-EV[1], EV[0])
    for v in [1.2 + i * 1.45 for i in range(16)]:
        for u in (MU0 - 0.18, MU1 + 0.18):
            c = T(u, v)
            g.box("trim", [c[0], EAVE - 0.16, -c[1]], [0.42, 0.11, 0.09],
                  yaw=math.atan2(-EU[1], EU[0]))
    # --- front (photo pp.1,3): sliding garage door centre-right, inset
    # person door, transom panes above, sign board, blank shiplap left
    def fu(u): return (u - MU0) / (MU1 - MU0)
    B.rect(front[0], front[1], fu(5.55), 3.1, 0.12, 3.35, mat="accent",
           trim=True, mullions=0)                       # sliding door slab
    for h in (1.05, 2.0):                               # door rails
        B.rect(front[0], front[1], fu(5.55), 3.1, h, h + 0.09,
               mat="trim", trim=False, mullions=0)
    B.door(front[0], front[1], fu(6.35), w=0.95, h0=0.12, h1=2.35,
           double=False, transom=False)                 # person door cut in
    B.rect(front[0], front[1], fu(5.55), 3.1, 3.5, 4.05, mullions=3)  # transom
    B.rect(front[0], front[1], fu(5.3), 2.5, 4.75, 5.35, mat="trim",
           trim=False, mullions=0)                      # sign board (no text)
    B.rect(front[0], front[1], fu(5.3), 2.2, 4.92, 5.18, mat="accent",
           trim=False, mullions=0)
    # --- east side (pp.1,11): covered window row, pressed-metal seams,
    # ghost-sign panel band (lettering not reproduced)
    for v in (3.6, 7.4, 11.2, 15.0, 18.8, 22.2):
        B.rect(east[0], east[1], v / LEN, 1.25, 1.55, 2.95, mullions=1)
    B.rect(east[0], east[1], 13.5 / LEN, 7.5, 3.28, 3.62, mat="trim",
           trim=False, mullions=0)                      # faded sign band above windows
    for v in [2.0 + i * 2.2 for i in range(10)]:
        B.rect(east[0], east[1], v / LEN, 0.07, 0.38, EAVE,
               mat="trim", trim=False, mullions=0)
    B.door(east[0], east[1], 5.6 / LEN, w=1.0, h0=0.1, h1=2.3, transom=False)
    # --- west side + shed addition (pp.5,7): addition u 0..MU0, v 7..20.5,
    # shed roof falling west, metal clad; main west windows above it
    B.c = T(MU0 / 2, 13.75)
    aw = S(0, 20.5, 0, 7); an = S(0, 20.5, MU0, 20.5); as_ = S(MU0, 7, 0, 7)
    B.wall(aw[0], aw[1], 2.45, "wall", 0, 0)
    B.wall(an[0], an[1], 3.15, "wall", 0, 0)
    B.wall(as_[0], as_[1], 3.15, "wall", 0, 0)
    g.quad("roof", P(T(-0.25, 6.8), 2.5), P(T(-0.25, 20.7), 2.5),
           P(T(MU0 + 0.05, 20.7), 3.55), P(T(MU0 + 0.05, 6.8), 3.55), u=5, v=1)
    for v in (9.5, 13.0, 16.5, 19.3):
        B.rect(aw[0], aw[1], (20.5 - v) / 13.5, 1.0, 1.15, 2.25, mullions=0)
    B.door(aw[0], aw[1], (20.5 - 11.2) / 13.5, w=0.95, h0=0.08, h1=2.15,
           transom=False)
    B.c = T((MU0 + MU1) / 2, LEN / 2)
    for v in (3.2, 10.0, 16.5, 22.4):                   # west main windows
        B.rect(west[0], west[1], (LEN - v) / LEN, 1.15, 1.7, 3.05, mullions=1)
    B.door(west[0], west[1], (LEN - 21.2) / LEN, w=1.0, h0=0.1, h1=2.35,
           transom=False)                               # rear-west door (p.7)
    # --- rear (p.9): two small windows, pressed-metal seams
    for u in (3.6, 6.9):
        B.rect(rear[0], rear[1], (MU1 - u) / (MU1 - MU0), 0.95, 1.5, 2.6,
               mullions=1)
    # chimneys: stove pipes on ridge (p.5 shows two stacks)
    for v, h in ((9.0, 6.9), (16.5, 6.55)):
        c = T(uc, v)
        g.cylinder("accent", [c[0], RIDGE - 0.4, -c[1]], 0.17, h - RIDGE + 0.4,
                   segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Boyd's Shop", GERS, B,
        [0.58, 0.52, 0.44, 1], [0.52, 0.53, 0.52, 1], [0.16, 0.14, 0.12, 1],
        EAVE, FALSE,
        "Manual bespoke from nomination S7 + Photos pp.1,3,5,7,9,11 viewed. "
        "Shiplap false front 6.61m (Overture total), eave 3.98m (Overture), "
        "ridge 5.85m by photo proportion; sliding garage door with inset "
        "person door, sign board, covered east window row, west shed "
        "addition inside traced footprint (interpretation flagged), exposed "
        "rafter tails, pressed-metal sides. No generator, no photo textures.",
        texture="clapboard")
