#!/usr/bin/env python3
"""MANUAL bespoke: Quartz Lake Patrol Cabin (86000361), Glacier NP, 1930.
Read S7 + Photos pp.1,3,5,7 (interiors 3,5,7; exterior p.1).
Evidence: one-story saddle-notched log cabin ~12x18 ft (3.7x5.5m), ~5 logs
high, stone corner piers, pitched gable metal roof, 8 ft (2.4m) front
gable extension on log columns/cross beam/vertical logs forming open
porch, metal chimney at west end of gable, plywood/barred windows,
facing NE to lake. Photo p.1: door in long side wall near porch corner,
light metal roof, log ends proud at corners, stovepipe through roof slope.
FOOTPRINT FLAG: Overture polygon 12.5x8.4m is ~2x the evidence cabin+
porch (7.9x3.7m); ML footprint oversized. Sculpted at evidence size,
long axis along footprint long axis, porch toward NE end.
Heights: piers 0.35, eave 2.55, ridge 3.85 by 5-log wall + photo pitch;
Overture area-default 5.0/8.36m rejected as implausible for 12ft cabin.
Local: u along cabin long axis toward porch/front (NE), v across."""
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
 {'gersId':'679a993b-4bf2-4c19-95c1-34c4e0b9a52b','version':1,
  'outline':[[-114.1359226,48.8221649],[-114.1359181,48.8220936],[-114.1357525,48.8220981],[-114.135757,48.8221694],[-114.1359226,48.8221649]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000361", "679a993b-4bf2-4c19-95c1-34c4e0b9a52b"
# footprint long axis direction approx (12.46,-7.38) normalized, porch to NE = -u end?
# pts (-6.23,3.69)..(6.23,-3.69): NE end is (-6,3.7) side. u toward NE:
EU = (-0.86, 0.51); EV = (-0.51, -0.86)
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 2.55, 3.85
def build():
    pts, b = footprint(GERS)
    # cabin body u in [-2.75, 2.75] (5.5m), porch extension u [2.75, 5.15], width v +-1.83
    B = Builder([T(-2.75,-1.83), T(5.15,-1.83), T(5.15,1.83), T(-2.75,1.83)]); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box_uv(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    # log walls: stacked horizontal log courses (geometry) on all four sides
    sides = [S(-2.75,-1.83,2.75,-1.83), S(2.75,-1.83,2.75,1.83),
             S(2.75,1.83,-2.75,1.83), S(-2.75,1.83,-2.75,-1.83)]
    for seg in sides:
        B.wall(seg[0], seg[1], EAVE, "wall", 0.30, 0)
        for i in range(6):  # log course shadow lines / proud rounds
            h = 0.48 + i*0.36
            B.strip(seg[0], seg[1], h, h+0.10, "accent", 0.045)
    # saddle-notch proud log ends at corners
    for u, v in [(-2.75,-1.83),(-2.75,1.83),(2.75,-1.83),(2.75,1.83)]:
        for i in range(5):
            box_uv(u, v, 0.55, 0.55, 0.42+i*0.42, 0.72+i*0.42)
    # stone corner piers + porch column piers
    for u, v in [(-2.6,-1.65),(-2.6,1.65),(2.6,-1.65),(2.6,1.65),(5.0,-1.65),(5.0,1.65)]:
        box_uv(u, v, 0.55, 0.55, 0, 0.38, "trim")
    # gable ends (log) front/back of cabin body
    for u in (-2.75, 2.75):
        seg = S(u, -1.83, u, 1.83)
        B.poly(seg[0], seg[1], 0.5, 3.66, [(-.5,EAVE),(.5,EAVE),(0,RIDGE)], "wall", 0.0)
        for i in range(3):
            h = EAVE + 0.32 + i*0.34; w = 3.66*(RIDGE-h)/(RIDGE-EAVE)
            B.poly(seg[0], seg[1], 0.5, w, [(-.5,h),(.5,h),(.5,h+0.09),(-.5,h+0.09)], "accent", 0.04)
    # roof: two metal slopes over cabin + porch extension, wide eaves, purlin ends
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(-3.15, sgn*2.25), EAVE-0.05), (T(5.55, sgn*2.25), EAVE-0.05),
                    (T(5.55, 0), RIDGE), (T(-3.15, 0), RIDGE))
        # eave purlin log
        seg = S(-3.1, sgn*2.18, 5.5, sgn*2.18)
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE-0.08, "wall", 0)
    # ridge cap
    box_uv(1.2, 0, 8.8, 0.22, RIDGE-0.02, RIDGE+0.10, "trim")
    # porch: front columns, cross beam, vertical log screen in gable (photo)
    for v in (-1.65, 1.65):
        c = T(5.0, v); g.cylinder("wall", [c[0], 0.35, -c[1]], 0.14, EAVE-0.35, segments=10)
    box_uv(5.0, 0, 0.28, 3.7, EAVE-0.42, EAVE-0.12, "wall")  # cross beam
    for v in (-1.1, -0.55, 0, 0.55, 1.1):  # vertical logs in porch gable
        top = RIDGE - abs(v)/1.83*(RIDGE-EAVE) - 0.05
        c = T(5.0, v); g.cylinder("wall", [c[0], EAVE-0.12, -c[1]], 0.09, top-(EAVE-0.12), segments=8)
    # door in long side near porch (photo p.1, v=- side) + step
    seg = sides[0]
    B.door(seg[0], seg[1], 0.82, w=0.85, h0=0.38, h1=2.15, transom=False)
    B.steps(seg[0], seg[1], 0.82, w=1.1, top=0.38, n=2)
    # plywood/barred windows: side walls + rear gable wall
    B.rect(sides[0][0], sides[0][1], 0.35, 0.9, 1.15, 2.05, mat="trim", mullions=2)
    B.rect(sides[2][0], sides[2][1], 0.45, 0.9, 1.15, 2.05, mat="trim", mullions=2)
    B.rect(sides[2][0], sides[2][1], 0.80, 0.75, 1.25, 2.0, mat="trim", mullions=1)
    B.rect(sides[3][0], sides[3][1], 0.5, 0.85, 1.15, 2.05, mat="trim", mullions=2)
    for seg,t in [(sides[0],0.35),(sides[2],0.45)]:
        for dt in (-0.04,0.0,0.04):
            B.rect(seg[0], seg[1], t+dt, 0.05, 1.15, 2.05, mat="accent", trim=False, mullions=0)
    # metal stovepipe chimney near rear (west) end through roof slope (photo)
    c = T(-1.9, 0.55)
    g.cylinder("accent", [c[0], 3.1, -c[1]], 0.11, 1.35, segments=10)
    g.cylinder("accent", [c[0], 4.42, -c[1]], 0.16, 0.10, segments=10)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Quartz Lake Patrol Cabin", GERS, B,
      [0.42,0.31,0.20,1], [0.72,0.70,0.64,1], [0.25,0.18,0.12,1], EAVE, 4.52,
      "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. 12x18ft saddle-notched log cabin, stone piers, 8ft front gable porch extension on log columns, metal roof, stovepipe. Evidence size 7.9x3.7m; Overture footprint 12.5x8.4m oversized (flagged), heights area-default rejected. No generator, no photo textures.",
      texture="clapboard")
