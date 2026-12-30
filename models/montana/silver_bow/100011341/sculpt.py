#!/usr/bin/env python3
"""MANUAL bespoke: Castle Rock Lodge (100011341), Camp Castle Rock, Butte.
NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG, checked
2026-12-17); sculpted from Montana SHPO listing summary + Girl Scouts of
Montana/Wyoming lodge photo viewed. Evidence: built 1928, vernacular rustic,
exposed rafter tails, horizontal peeled logs, granite cobble foundation, open
gathering room with exposed trusses, kitchen main floor, upper loft. Photo:
1.5-2 story horizontal-log lodge, gabled roof, covered front porch with log
posts/rails across right portion, prominent stone chimney rising at porch,
white-trimmed multi-pane windows, white door + wide window on side elevation.
FOOTPRINT FLAG (MAJOR): Overture ML polygon is only 8.3x7.1m, near-square -
too small/square for a gathering-room lodge whose photo front is ~2x its
depth; modeled evidence form 15x8.5m centered on footprint, long axis NE
(29deg, footprint orientation), principal facade SE long side with porch.
Eave 5.4m, ridge 8.4m (Overture ML total 8.88m comparable). Rear inferred.
Other camp buildings (cabins etc.) not modeled - lodge only.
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
 {'gersId':'1397a7cc-6655-4238-8bec-91282bc26460','version':4,
  'outline':[[-112.579304,45.895389],[-112.579348,45.895445],[-112.579442,45.895408],[-112.579398,45.895353],[-112.579304,45.895389]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100011341", "1397a7cc-6655-4238-8bec-91282bc26460"
EU = (0.875, 0.485); EV = (-0.485, 0.875); ORIGIN = (2.06, -3.72)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V1, EAVE, TOP = -7.5, 7.5, 8.5, 5.4, 8.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, 0)
    block(U0, U1, 0, V1, EAVE)
    # granite cobble foundation
    for seg in [S(U0, 0, U1, 0), S(U1, 0, U1, V1), S(U1, V1, U0, V1), S(U0, V1, U0, 0)]:
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.09)
    # horizontal log courses: thin shadow strips front/back/sides
    faces = [S(U0, 0, U1, 0), S(U1, V1, U0, V1), S(U0, V1, U0, 0), S(U1, 0, U1, V1)]
    h = 1.05
    while h < EAVE - 0.2:
        for seg in faces:
            B.strip(seg[0], seg[1], h, h+0.07, "roof", 0.045)
        h += 0.46
    # gable roof ridge along u, wide overhangs, gable ends log
    vm = V1/2
    B.roof_quad("roof", (T(U0-0.7, -0.85), EAVE), (T(U1+0.7, -0.85), EAVE), (T(U1+0.7, vm), TOP), (T(U0-0.7, vm), TOP))
    B.roof_quad("roof", (T(U1+0.7, V1+0.85), EAVE), (T(U0-0.7, V1+0.85), EAVE), (T(U0-0.7, vm), TOP), (T(U1+0.7, vm), TOP))
    for u in (U0, U1):
        g.triangle("wall", P(T(u, 0), EAVE), P(T(u, V1), EAVE), P(T(u, vm), TOP))
    # exposed rafter tails under front/back eaves
    yaw = math.atan2(-EU[1], EU[0])
    for i in range(13):
        u = U0 + 0.6 + i * 1.18
        for v in (-0.55, V1+0.55):
            c = T(u, v)
            g.box("roof", [c[0], EAVE-0.18, -c[1]], [0.14, 0.16, 0.9], yaw=yaw)
    front = S(U0, 0, U1, 0)
    def at(u): return (u - U0) / (U1 - U0)
    # covered porch across right (NE) portion of front
    B.roof_quad("roof", (T(-1.2, -2.7), 3.35), (T(U1+0.4, -2.7), 3.35), (T(U1+0.4, 0.25), 4.35), (T(-1.2, 0.25), 4.35))
    for u in (-0.9, 1.6, 4.1, 6.6, 7.4):
        c = T(u, -2.45); B.column(c[0], c[1], 0.25, 3.35, r=0.17, mat="roof")
    # log porch rails (two horizontal rails + deck)
    for hh in (0.95, 1.45):
        seg = S(-0.9, -2.45, 7.4, -2.45); B.strip(seg[0], seg[1], hh, hh+0.13, "roof", 0.0)
    B.roof_quad("trim", (T(-1.1, -2.65), 0.25), (T(7.6, -2.65), 0.25), (T(7.6, 0.1), 0.25), (T(-1.1, 0.1), 0.25))
    B.steps(front[0], front[1], at(0.4), w=1.8, top=0.3, n=2)
    # stone chimney at porch, rising past ridge
    c = T(2.6, -0.35)
    g.box("trim", [c[0], 3.9, -c[1]], [1.35, 7.8, 1.05], yaw=yaw)
    g.box("roof", [c[0], 7.85, -c[1]], [1.55, 0.18, 1.25], yaw=yaw)
    # front windows/door: loft windows above porch, ground under porch, left bay
    B.rect(front[0], front[1], at(5.6), 1.25, 4.45, 5.25, mullions=2)
    B.rect(front[0], front[1], at(-4.6), 1.3, 3.9, 5.0, mullions=2)
    B.rect(front[0], front[1], at(-4.6), 1.5, 1.15, 2.75, mullions=2)
    B.rect(front[0], front[1], at(-6.6), 1.0, 1.15, 2.6, mullions=1)
    B.door(front[0], front[1], at(0.4), w=1.05, h0=0.28, h1=2.55, transom=False)
    for u in (4.3, 6.4):
        B.rect(front[0], front[1], at(u), 1.25, 1.1, 2.7, mullions=2)
    # SW side elevation (photo): white door + wide multi-pane window, loft window
    sw = S(U0, V1, U0, 0)
    B.door(sw[0], sw[1], 1-2.2/V1, w=1.0, h0=0.15, h1=2.4, transom=False)
    B.rect(sw[0], sw[1], 1-5.2/V1, 1.9, 1.2, 2.75, mullions=3)
    B.rect(sw[0], sw[1], 0.5, 1.1, 5.9, 7.0, mullions=1)
    # NE side + rear (inferred regular)
    ne = S(U1, 0, U1, V1)
    B.rect(ne[0], ne[1], 0.35, 1.4, 1.2, 2.7, mullions=2)
    B.rect(ne[0], ne[1], 0.7, 1.2, 1.2, 2.7, mullions=1)
    B.rect(ne[0], ne[1], 0.5, 1.1, 5.9, 7.0, mullions=1)
    rear = S(U1, V1, U0, V1)
    for u in (-5.0, -1.5, 2.0, 5.5):
        B.rect(rear[0], rear[1], (U1-u)/(U1-U0), 1.3, 1.2, 2.75, mullions=2)
    B.door(rear[0], rear[1], at(-6.5) if False else (U1+6.5)/(U1-U0), w=1.0, h0=0.15, h1=2.4, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Castle Rock Lodge", GERS, B,
      [0.42, 0.27, 0.17, 1], [0.24, 0.19, 0.15, 1], [0.16, 0.20, 0.22, 1], EAVE, TOP,
      "Manual bespoke. NPS PDFs not-digitized placeholder; SHPO summary + GSMW lodge photo viewed. 1928 horizontal peeled-log lodge, granite cobble foundation, exposed rafter tails, covered log porch, stone chimney. MAJOR footprint mismatch: ML polygon 8.3x7.1m too small/square; evidence form 15x8.5m centered on footprint. Eave 5.4/ridge 8.4m. Lodge only, camp cabins not modeled. No generator, no photo textures.",
      texture="clapboard")
