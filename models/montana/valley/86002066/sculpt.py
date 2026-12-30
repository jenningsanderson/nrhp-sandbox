#!/usr/bin/env python3
"""MANUAL bespoke: Recreation Hall, Fort Peck (86002066), 1934, Swiss Chalet.
Read nomination text + Photos PDF pp.1,3 (looking east; looking southeast;
captions pp.2,4).
Evidence: 1-story (tall gymnasium volume) rectangular plan, gabled roof,
wood frame, wood horizontal siding, composition roofing, brown-or-gray stain
with slightly darker trim, coloured doors/sash; large 'Recreation Hall' sign;
herringbone pattern echo. Photos: front gable faces WNW, ridge WNW-ESE,
steep gable wide eaves w/ exposed brackets, upper window band (central arched
window flanked by 3 tall rectangular windows each side), sign board below,
full-width front porch/veranda under wide shed roof on heavy braced posts,
glazed double doors left + 3 boarded doors, dark horizontal siding, long side
elevations with few small boarded windows, raised monitor/second gable on
ridge toward rear (photo p.1), platform/deck at porch.
Footprint (ML only): main rectangle in uv u-14.8..24.7 x v-10.9..10.6
(39.5x21.5m) fits gym hall + lot 150x75ft; NW lobe u-23.7..-13.6 wider than
building extends 9m beyond front gable = ML merge, EXCLUDED, porch placed at
front gable (flagged). Eave 5.6, ridge 9.6 = manifest total (ML eave 6.4
approx). Local: u ESE along ridge (front u-), v NE."""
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
 {'gersId':'7a1f27eb-fa42-4bd4-89e4-167d197076c7','version':4,
  'outline':[[-106.4510473,48.0055324],[-106.4505676,48.0053804],[-106.4504451,48.0055533],[-106.4509096,48.0057005],[-106.4508888,48.0057298],[-106.4509699,48.0057555],[-106.4509906,48.0057262],[-106.4510322,48.0057394],[-106.4511485,48.0055752],[-106.4511112,48.0055634],[-106.4511278,48.00554],[-106.4510577,48.0055177],[-106.4510473,48.0055324]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002066", "7a1f27eb-fa42-4bd4-89e4-167d197076c7"
EU = (0.900, -0.435); EV = (0.435, 0.900)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])
U0, U1, V0, V1, EAVE, RIDGE = -14.0, 24.0, -10.0, 10.0, 5.6, 9.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def wall(u0, v0, u1, v1, h, mat="wall", h0=0.0, off=0.0):
        a, bb = S(u0, v0, u1, v1); B.wall(a, bb, h, mat, h0, off)
    def box_uv(u0, u1, v0, v1, h0, h1, mat="trim"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    # main walls + foundation + eave trim
    for seg in [(U0,V1,U1,V1),(U1,V1,U1,V0),(U1,V0,U0,V0),(U0,V0,U0,V1)]:
        wall(*seg, EAVE); wall(*seg, 0.5, "trim", 0, 0.05); wall(*seg, EAVE, "trim", EAVE-0.32, 0.14)
    # steep gable roof, wide Swiss-Chalet eaves (overhang 1.1 sides, 0.9 gables)
    B.roof_quad("roof", (T(U0-0.9,V0-1.1),EAVE), (T(U1+0.9,V0-1.1),EAVE),
                (T(U1+0.9,0),RIDGE), (T(U0-0.9,0),RIDGE))
    B.roof_quad("roof", (T(U1+0.9,V1+1.1),EAVE), (T(U0-0.9,V1+1.1),EAVE),
                (T(U0-0.9,0),RIDGE), (T(U1+0.9,0),RIDGE))
    for u in (U0, U1):  # gable triangles (front/rear)
        g.triangle("wall", P(T(u,V0),EAVE), P(T(u,V1),EAVE), P(T(u,0),RIDGE))
    # exposed rafter tails / brackets under front gable + side eaves
    for v in (-6.0, -3.0, 0.0, 3.0, 6.0):  # gable brackets under slope
        top = EAVE + (RIDGE-EAVE)*(1-abs(v)/10)
        box_uv(U0-0.8, U0-0.05, v-0.1, v+0.1, top-0.85, top-0.45, "trim")
    for side in (V0-0.85, V1+0.85):
        for i in range(16):
            u = U0+1.2+i*2.4
            box_uv(u-0.09, u+0.09, side-0.35, side+0.35, EAVE-0.42, EAVE-0.14, "trim")
    # ridge monitor / clerestory gable toward rear (photo p.1 second peak)
    mu0, mu1 = 2.0, 13.0
    wall(mu0, 2.6, mu1, 2.6, 8.95); wall(mu1, -2.6, mu0, -2.6, 8.95)
    wall(mu0, -2.6, mu0, 2.6, 8.95); wall(mu1, 2.6, mu1, -2.6, 8.95)
    B.roof_quad("roof", (T(mu0-0.4,-3.0),8.95), (T(mu1+0.4,-3.0),8.95),
                (T(mu1+0.4,0),9.95), (T(mu0-0.4,0),9.95))
    B.roof_quad("roof", (T(mu1+0.4,3.0),8.95), (T(mu0-0.4,3.0),8.95),
                (T(mu0-0.4,0),9.95), (T(mu1+0.4,0),9.95))
    for u in (mu0, mu1):
        g.triangle("wall", P(T(u,-2.6),8.95), P(T(u,2.6),8.95), P(T(u,0),9.95))
    for v in (-2.6, 2.6):
        a, bb = S(mu0, v, mu1, v)
        for t in (0.18, 0.4, 0.62, 0.84):
            B.rect(a, bb, t, 1.3, 8.2, 8.85, mullions=0)
    # --- front porch: deck, shed roof, heavy braced posts, sign board
    box_uv(U0-3.4, U0+0.1, V0+0.4, V1-0.4, 0, 0.42, "trim")
    B.roof_quad("roof", (T(U0-3.7,V0+0.1),3.95), (T(U0-3.7,V1-0.1),3.95),
                (T(U0+0.25,V1-0.1),4.85), (T(U0+0.25,V0+0.1),4.85))
    # porch roof fascia + sign board above porch roof on front wall
    wall(U0-3.7, V0+0.1, U0-3.7, V1-0.1, 3.95, "trim", 3.62, 0)
    a, bb = S(U0, -4.6, U0, 4.6)
    B.strip(a, bb, 4.88, 5.78, "trim", 0.30)                    # 'Recreation Hall' sign board
    for v in (-8.6, -4.3, 0.0, 4.3, 8.6):                       # heavy posts + braces
        c = T(U0-3.25, v); B.column(c[0], c[1], 0.42, 3.95, r=0.22, mat="wall", square=True)
        box_uv(U0-3.45, U0-2.55, v-0.09, v+0.09, 3.15, 3.38, "trim")
    # --- front fenestration: upper band central arch + 3 tall each side
    front = S(U0, V0, U0, V1)
    def at_v(v): return (v-V0)/(V1-V0)
    B.arch(front[0], front[1], at_v(0), 1.7, 5.85, 8.15)
    for v, top in [(-7.4,6.35),(-5.0,7.25),(-2.6,7.85),(2.6,7.85),(5.0,7.25),(7.4,6.35)]:
        B.rect(front[0], front[1], at_v(v), 1.55, 5.88, top, mullions=0)
    # doors under porch: glazed double (NE/left in photo = v+) + 3 boarded
    B.door(front[0], front[1], at_v(6.4), w=1.9, h0=0.42, h1=3.15, double=True, transom=True)
    for v in (1.8, -2.8, -7.2):
        a2, b2 = front; B.rect(a2, b2, at_v(v), 1.35, 0.42, 3.05, mat="trim", trim=True, mullions=0)
    # side elevations: few small boarded windows, side doors
    for (v, sgn) in [(V1, 1), (V0, -1)]:
        a, bb = S(U0, v, U1, v) if sgn > 0 else S(U1, v, U0, v)
        for t in (0.10, 0.30, 0.52, 0.74, 0.92):
            B.rect(a, bb, t, 1.05, 2.1, 3.55, mat="trim", mullions=0)
        for t in (0.20, 0.63, 0.84):
            B.rect(a, bb, t, 0.85, 4.15, 5.05, mullions=0)
        B.door(a, bb, 0.42, w=1.15, h0=0.35, h1=2.75, transom=False)
    # rear gable: upper window band echo, double door, small windows
    rear = S(U1, V1, U1, V0)
    B.arch(rear[0], rear[1], 0.5, 1.5, 5.85, 7.9)
    for t in (0.18, 0.32, 0.68, 0.82):
        B.rect(rear[0], rear[1], t, 1.35, 5.9, 7.6, mullions=0)
    B.door(rear[0], rear[1], 0.5, w=1.9, h0=0.35, h1=3.0, double=True, transom=False)
    for t in (0.22, 0.78):
        B.rect(rear[0], rear[1], t, 1.05, 1.2, 2.7, mat="trim", mullions=0)
    # vent stacks (photo p.3 small pipes at rear roof)
    for u, v in [(20.5, -3.5), (-11.0, 6.0)]:
        c = T(u, v); g.cylinder("accent", [c[0], 6.7, -c[1]], 0.14, 2.2, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Recreation Hall", GERS, B,
      [0.36,0.30,0.26,1], [0.30,0.29,0.28,1], [0.55,0.58,0.55,1], EAVE, 10.35,
      "Manual bespoke from nomination text + Photos pp.1,3 viewed. Swiss Chalet dark-stained horizontal siding, steep front gable WNW wide eaves+brackets, upper arched+6 window band, sign board, full-width shed porch on heavy posts, glazed+boarded doors, ridge monitor, long side walls small boarded windows. Main ML rectangle 38x20m used; NW ML lobe beyond front gable excluded as merge (flagged). Eave 5.6/ridge 9.6/monitor 9.95. No generator, no photo textures.",
      texture="clapboard")
