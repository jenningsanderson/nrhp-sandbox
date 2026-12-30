#!/usr/bin/env python3
"""MANUAL bespoke: Barrett, Martin, House (86003675), Dillon, 733 S. Pacific.
Read nomination Section 7 + Photos PDF p.1 (SE primary + SW), p.3 (NW +
garage), p.5 (SW), p.7 (SE+NE), captions, cache-first, no NPS fetch.
1912 Colonial Revival/Prairie: square 2-story wood frame faced red
brick, wide overhanging hipped roof + front porch roof on long
modillions, front (SE) 3 bays with NE bay slightly projecting (cottage
window leaded header flanked 1/1 below, 1/1 above), remaining 2/3 a
1-story porch on 3 corbelled/dentilled brick piers, solid brick railing,
wooden post balcony railing above (1928), entrance with sidelights
flanked SW by cottage window, above porch 1/1 + narrow balcony door,
low hipped dormer 21-light fixed window, brick jack arches/concrete
keystones/sills. SW: angled bay cottage window flanked 1/1, enclosed
porch (1928, 1/1+12/12 sashes with transoms) to rear, 3 1/1 above,
hipped dormer facing E. Clark. NW rear 1-story brick extension at west
corner 2 1/1; NE 3 1/1 both floors; corbelled chimney piercing roof
overhang + second toward centre; concrete block foundation.
Footprint 14.3 (SE) x 15.7 incl. both porches, axis 49deg; main block
inset inferred, porches fill footprint edges. Eave 6.1 (Overture 5.83
close), hip top 8.8 photo-ratio."""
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
 {'gersId':'8c50bbd0-0be1-4911-905e-5c2a6af22a89','version':2,
  'outline':[[-112.6411976,45.2110619],[-112.6413156,45.2109629],[-112.6411626,45.2108729],[-112.6410446,45.2109709],[-112.6411976,45.2110619]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003675", "8c50bbd0-0be1-4911-905e-5c2a6af22a89"
ANG = math.radians(49)  # u NE along SE front, v NW (front -v, SW -u)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def box(mat, u, v, hc, su, sh, sv):
        p = T(u, v); g.box(mat, [p[0], hc, -p[1]], [su, sh, sv], yaw=-ANG)
    def hip_roof(u0, u1, v0, v1, eave, top, inset):
        # hipped roof over rotated rectangle, ridge along u
        vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave),
                    (T(u1-inset, vm), top), (T(u0+inset, vm), top))
        B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave),
                    (T(u0+inset, vm), top), (T(u1-inset, vm), top))
        g.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(u1-inset, vm), top))
        g.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(u0+inset, vm), top))
    def modillions(a, bb):
        centre(0.8, 0.7)
        n, L = B.outward(a, bb); count = max(4, int(L/0.55))
        for i in range(count):
            B.poly(a, bb, (i+0.5)/count, 0.2, [(-.5, 5.62), (.5, 5.62), (.5, 6.02), (-.5, 6.02)], "trim", 0.42)

    U0, U1, V0, V1 = -4.6, 6.2, -4.4, 5.8   # main block
    EAVE, TOP = 6.1, 8.8
    walls(U0, U1, V0, V1, EAVE, "wall")
    # NE bay slightly projecting at front
    walls(3.3, U1, -5.05, V0, EAVE, "wall")
    centre(0.8, 0.7)
    for a, bb in [S(U0, V0, 3.3, V0), S(3.3, -5.05, U1, -5.05), S(U1, -5.05, U1, V1),
                  S(U1, V1, U0, V1), S(U0, V1, U0, V0)]:
        B.strip(a, bb, 0, 0.5, "roof", 0.07)        # concrete block foundation
        B.strip(a, bb, EAVE-0.5, EAVE-0.12, "trim", 0.16)  # frieze
        modillions(a, bb)
    hip_roof(U0-0.95, U1+0.95, -5.95, V1+0.95, EAVE, TOP, 4.4)  # wide overhang
    # chimneys: one piercing NE overhang, one toward centre
    for u, v in [(5.9, 2.8), (0.4, 1.6)]:
        box("wall", u, v, 8.35, 0.85, 2.7, 0.85)
        box("trim", u, v, 9.62, 1.08, 0.3, 1.08)
        box("accent", u, v, 9.87, 0.58, 0.2, 0.58)
    # low hipped dormers front (SE) + SW
    def dormer_front():
        walls(-0.9, 1.9, -4.55, -2.4, 7.55, "trim", 6.2)
        hip_roof(-1.25, 2.25, -4.9, -2.2, 7.55, 8.15, 1.5)
        centre(0.5, -3.4); a, bb = S(1.9, -4.55, -0.9, -4.55)
        B.rect(a, bb, 0.5, 1.9, 6.55, 7.4, mullions=3)  # 21-light fixed
    def dormer_sw():
        walls(-4.85, -2.7, 0.4, 3.0, 7.55, "trim", 6.2)
        # hip cap rotated: ridge along v
        um = -3.78
        B.roof_quad("roof", (T(-5.2, 0.1), 7.55), (T(-5.2, 3.3), 7.55),
                    (T(um, 2.5), 8.15), (T(um, 0.9), 8.15))
        B.roof_quad("roof", (T(-2.35, 3.3), 7.55), (T(-2.35, 0.1), 7.55),
                    (T(um, 0.9), 8.15), (T(um, 2.5), 8.15))
        g.triangle("roof", P(T(-5.2, 3.3), 7.55), P(T(-2.35, 3.3), 7.55), P(T(um, 2.5), 8.15))
        g.triangle("roof", P(T(-2.35, 0.1), 7.55), P(T(-5.2, 0.1), 7.55), P(T(um, 0.9), 8.15))
        centre(-3.8, 1.7); a, bb = S(-4.85, 3.0, -4.85, 0.4)
        B.rect(a, bb, 0.5, 1.7, 6.55, 7.4, mullions=3)
    dormer_front(); dormer_sw()

    # ---- front porch 2/3, brick piers, solid railing, balcony ----
    PU0, PU1, PV0 = U0, 2.7, -6.95
    for ru0, ru1 in [(PU0, 0.55), (2.15, PU1)]:  # solid railing, gap at entry steps
        box("wall", (ru0+ru1)/2, PV0+0.18, 0.5, ru1-ru0, 1.0, 0.36)
        box("trim", (ru0+ru1)/2, PV0+0.18, 1.06, ru1-ru0, 0.14, 0.48)
    box("wall", PU0+0.18, (PV0+V0)/2, 0.55, 0.36, 1.1, V0-PV0)
    for u in (PU0+0.35, -0.95, PU1-0.35):                            # 3 brick piers
        box("wall", u, PV0+0.35, 1.7, 0.72, 3.4, 0.72)
        box("trim", u, PV0+0.35, 3.32, 0.95, 0.3, 0.95)              # corbelled cap
        box("trim", u, PV0+0.35, 1.22, 0.9, 0.2, 0.9)
    box("roof", (PU0+PU1)/2, (PV0+V0)/2, 3.55, PU1-PU0+0.7, 0.28, V0-PV0+0.7)  # porch roof/balcony floor
    # balcony wooden post railing
    box("trim", (PU0+PU1)/2, PV0+0.3, 4.52, PU1-PU0-0.3, 0.12, 0.14)
    box("trim", PU0+0.3, (PV0+V0)/2, 4.52, 0.14, 0.12, V0-PV0-0.3)
    for i in range(17):
        u = PU0+0.45 + i*(PU1-PU0-0.9)/16
        box("trim", u, PV0+0.3, 4.08, 0.11, 0.8, 0.11)
    for i in range(6):
        v = PV0+0.5 + i*(V0-PV0-0.9)/5
        box("trim", PU0+0.3, v, 4.08, 0.11, 0.8, 0.11)
    # front wall behind porch + NE bay + upper
    centre(0.8, 0.7); a, bb = S(2.7, V0, U0, V0)
    def tf(u): return (2.7-u)/(2.7-U0)
    B.rect(a, bb, tf(-2.9), 1.7, 1.25, 3.05, mullions=2)   # cottage, leaded header
    B.poly(a, bb, tf(-2.9), 1.7, [(-.5, 2.62), (.5, 2.62), (.5, 3.05), (-.5, 3.05)], "trim", 0.09)
    B.door(a, bb, tf(1.35), w=1.15, h0=0.85, h1=3.0, transom=False)
    for du in (-0.95, 0.95):
        B.rect(a, bb, tf(1.35+du), 0.42, 1.1, 2.95)        # sidelights
    B.steps(a, bb, tf(1.35), w=1.9, top=0.85, n=4)
    B.rect(a, bb, tf(-2.9), 0.95, 3.95, 5.6, mullions=1)   # upper over porch
    B.door(a, bb, tf(0.75), w=0.72, h0=3.7, h1=5.55, transom=False)  # balcony door
    centre(0.8, 0.7); a, bb = S(U1, -5.05, 3.3, -5.05)      # NE bay front
    B.rect(a, bb, 0.5, 1.65, 1.25, 3.05, mullions=2)
    B.poly(a, bb, 0.5, 1.65, [(-.5, 2.62), (.5, 2.62), (.5, 3.05), (-.5, 3.05)], "trim", 0.09)
    for t in (0.14, 0.86):
        B.rect(a, bb, t, 0.7, 1.35, 2.95, mullions=1)
    B.rect(a, bb, 0.5, 0.95, 3.95, 5.6, mullions=1)
    # ---- SW angled bay + enclosed porch to rear ----
    # angled bay: chamfered box at SW front corner
    box("wall", U0-0.55, -2.6, 1.7, 1.5, 3.4, 2.6)
    box("roof", U0-0.55, -2.6, 3.52, 1.85, 0.24, 3.0)
    centre(-5, -2.6); a, bb = S(U0-1.3, -1.3, U0-1.3, -3.9)
    B.rect(a, bb, 0.5, 1.55, 1.25, 3.0, mullions=2)
    B.poly(a, bb, 0.5, 1.55, [(-.5, 2.6), (.5, 2.6), (.5, 3.0), (-.5, 3.0)], "trim", 0.09)
    walls(-6.95, U0, -0.9, 5.5, 3.25, "wall")               # enclosed porch, glazed
    hip_roof(-7.25, U0+0.2, -1.2, 5.8, 3.25, 3.95, 2.6)
    centre(-5.8, 2.3); a, bb = S(-6.95, 5.5, -6.95, -0.9)
    for i in range(5):
        B.rect(a, bb, (i+0.5)/5, 0.95, 1.15, 2.95, mullions=1)
    centre(-5.8, 2.3); a, bb = S(-6.95, 5.5, U0, 5.5)       # rear porch door
    B.door(a, bb, 0.5, w=1.0, h0=0.6, h1=2.7, transom=True)
    B.steps(a, bb, 0.5, w=1.6, top=0.6, n=3)
    centre(0.8, 0.7); a, bb = S(U0, V1, U0, V0)             # SW upper 3
    for v in (-2.6, 0.7, 3.9):
        B.rect(a, bb, (V1-v)/(V1-V0), 0.95, 3.95, 5.6, mullions=1)
    # ---- NE 3+3, NW rear + extension ----
    centre(0.8, 0.7); a, bb = S(U1, V0, U1, V1)
    for v in (-2.4, 0.7, 3.9):
        B.rect(a, bb, (v-V0)/(V1-V0), 0.95, 1.35, 2.95, mullions=1)
        B.rect(a, bb, (v-V0)/(V1-V0), 0.95, 3.95, 5.6, mullions=1)
    centre(0.8, 0.7); a, bb = S(U0, V1, U1, V1)
    for u in (-1.5, 2.2, 5.0):
        B.rect(a, bb, (u-U0)/(U1-U0), 0.95, 3.95, 5.6, mullions=1)
    for u in (2.2, 5.0):
        B.rect(a, bb, (u-U0)/(U1-U0), 0.95, 1.35, 2.95, mullions=1)
    walls(-4.6, -1.6, V1, V1+1.7, 3.1, "wall")              # NW 1-story extension
    hip_roof(-4.9, -1.3, V1-0.2, V1+2.0, 3.1, 3.8, 1.4)
    centre(-3.1, 6.6); a, bb = S(-4.6, V1+1.7, -1.6, V1+1.7)
    for t in (0.3, 0.7):
        B.rect(a, bb, t, 0.9, 1.3, 2.8, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Barrett, Martin, House", GERS, B,
        [0.58, 0.32, 0.26, 1], [0.32, 0.30, 0.29, 1], [0.17, 0.20, 0.23, 1],
        6.1, 9.97,
        "Manual bespoke Section7+Photos p.1/p.3/p.5/p.7: square 2-story red-brick Colonial Revival/Prairie, wide overhanging hip roof on modillions, front porch 2/3 on 3 corbelled brick piers w/ solid railing + balcony post railing, projecting NE bay cottage windows leaded headers, low hipped dormers front+SW, SW angled bay + enclosed glazed porch, NE 3+3, NW extension, 2 corbelled chimneys. Footprint incl. porches; main inset inferred. No generator/photo textures.",
        texture="brick")
