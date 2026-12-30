#!/usr/bin/env python3
"""MANUAL bespoke: St. Leo's Catholic Church (82003163), Lewistown, 1915-16,
Link & Haire. Read S7 + Photos pp.1,3,5,7,9,11,13,15,17,19,23 (captions
2,4,6,8,10,12,14,16,18,20,24: SE corner ca.1917 + 1979, W transept rose,
W window, entrance ramp, base of bell tower, brickwork/blind arcading,
chimney tower, terra cotta, tower detail).
Evidence: roman cross plan at Broadway/Second Ave N, Italian Early Christian
+ Italian Romanesque, 95-foot campanile left of entry incorporated into
facade, blind arcading, rose windows (3), exterior buttressing, patterned
brick (basket weave/diagonal/vertical), cast terra cotta near entry + upper
campanile, dentil mouldings/cornices in low-pitched gable ends + lateral
sides, corbeled decorated wooden beams projecting from gable ends/sides,
reinforced concrete basement, vitrified Lewistown brick + buff terra cotta
trim, gabled steel roof, concrete steps to 3 door sets on Broadway, nave
arched ceiling 45ft, main floor 76.5ft entrance to altar railing, half-circle
sanctuary/apse, sacristies each side of apse, Second Ave entrance near rear,
rear entrance, 8 nave stained windows, transept windows, baptistry windows in
tower. Photos: facade rose over blind-arcade band over 3 arched doors, small
NE side bay with gablet + paired windows, campanile square with paired slit
windows, rose/clock openings, terra-cotta shield, open belfry with balustrade,
wide overhanging flat/hip cap + cross; side buttressed tall arched windows;
transept gable rose (p.3) with bracket beams; chimney tower at rear.
Footprint (OSM w192542442, named Saint Leo Catholic Church): rotated cross
42x22m. Local u toward SE facade, v toward NE. Facade u~24, tower SW corner
v-10.5..-4.5, nave v-8..6.5, transept u-6..4 v-9.5..11, apse to u-16.
76.5ft entrance-to-altar-rail fits facade-to-transept length. Heights:
campanile 95ft=29.0m total (text, overrides Overture ML 8.51/11.71 main-block
only), nave eave 11.0 (45ft ceiling), ridge 14.6 low-pitched.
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
 {'gersId':'8f65c471-81cf-40a0-84f1-2bfd46f395dd','version':2,
  'outline':[[-109.4259319,47.0670129],[-109.4257694,47.0668937],[-109.4256051,47.0669976],[-109.4257813,47.0671269],[-109.4257603,47.0671402],[-109.4258407,47.0671992],[-109.4258772,47.0671761],[-109.4259611,47.0672376],[-109.4260674,47.0671704],[-109.4260888,47.0671861],[-109.4261329,47.0671582],[-109.4260284,47.0670816],[-109.4260474,47.0670696],[-109.4259525,47.0669999],[-109.4259319,47.0670129]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82003163", "8f65c471-81cf-40a0-84f1-2bfd46f395dd"
EU = (0.763, -0.646); EV = (0.646, 0.763)      # SE (facade), NE
ORG = (-4.08, 3.63)                            # footprint vertex mean
EAVE, RIDGE, TOTAL = 11.0, 14.6, 29.0
def T(u, v): return [ORG[0] + u * EU[0] + v * EV[0], ORG[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def gable_local(B, u0, u1, v0, v1, eave, top, axis="u", over=0.55):
    g = B.g
    if axis == "u":   # ridge SE-NW, gables at u ends, wide eaves (photo)
        vm = (v0 + v1) / 2
        B.roof_quad("roof", (T(u0 - 0.35, v0 - over), eave), (T(u1 + 0.35, v0 - over), eave),
                    (T(u1 + 0.35, vm), top), (T(u0 - 0.35, vm), top))
        B.roof_quad("roof", (T(u1 + 0.35, v1 + over), eave), (T(u0 - 0.35, v1 + over), eave),
                    (T(u0 - 0.35, vm), top), (T(u1 + 0.35, vm), top))
        for u in (u0, u1):
            g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))
    else:             # ridge NE-SW (transept), gables at v ends
        um = (u0 + u1) / 2
        B.roof_quad("roof", (T(u1 + over, v0 - 0.35), eave), (T(u1 + over, v1 + 0.35), eave),
                    (T(um, v1 + 0.35), top), (T(um, v0 - 0.35), top))
        B.roof_quad("roof", (T(u0 - over, v1 + 0.35), eave), (T(u0 - over, v0 - 0.35), eave),
                    (T(um, v0 - 0.35), top), (T(um, v1 + 0.35), top))
        for v in (v0, v1):
            g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), top))

def box_local(B, mat, u0, u1, v0, v1, h0, h1):
    c = T((u0 + u1) / 2, (v0 + v1) / 2)
    yaw = math.atan2(-EU[1], EU[0])
    B.g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=yaw)

def rose(B, seg, t, diam, hc):
    B.disc(seg[0], seg[1], t, diam, hc, "accent", 0.09, ring=True, seg=24)
    B.disc(seg[0], seg[1], t, diam * 0.34, hc, "trim", 0.12, seg=14)
    B.disc(seg[0], seg[1], t, diam * 0.16, hc, "accent", 0.14, seg=10)
    B.rect(seg[0], seg[1], t, 0.13, hc - diam / 2, hc + diam / 2,
           mat="trim", trim=False, mullions=0)
    B.rect(seg[0], seg[1], t, diam, hc - 0.065, hc + 0.065,
           mat="trim", trim=False, mullions=0)
    # ring of small lights
    n, L = B.outward(seg[0], seg[1])
    for i in range(8):
        ang = i * math.pi / 4
        tt = t + math.cos(ang) * diam * 0.36 / L
        B.disc(seg[0], seg[1], tt, diam * 0.17, hc + math.sin(ang) * diam * 0.36,
               "trim", 0.115, seg=8)

def arcade(B, seg, h0, h1, count):
    """Blind arcading band: small arches in trim/accent (photos pp.1,11,15)."""
    for i in range(count):
        t = (i + 0.5) / count
        B.arch(seg[0], seg[1], t, 0.42, h0, h1, mat="accent")

def brackets(B, seg, h, count):
    """Corbeled wooden beam ends under eaves (text + photo p.3)."""
    for i in range(count):
        t = (i + 0.5) / count
        B.rect(seg[0], seg[1], t, 0.24, h, h + 0.85, mat="trim", trim=False,
               mullions=0)

def gable_brackets(B, seg, vm_t, eave, top, halfw, count):
    """Beam ends following the sloping gable eaves (photo p.3)."""
    for i in range(count):
        t = (i + 0.5) / count
        h = top - (top - eave) * abs(t - vm_t) / (halfw) - 0.95
        if h > eave + 0.15:
            B.rect(seg[0], seg[1], t, 0.24, h, h + 0.8, mat="trim",
                   trim=False, mullions=0)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main volumes -------------------------------------------------------
    volumes = [
        (-6, 24, -8.0, 6.5, EAVE, RIDGE, "u"),        # nave
        (-6, 4, -9.5, 11.0, EAVE, 14.2, "v"),         # transept
        (-12, -6, -5.5, 4.5, 10.0, 13.0, "u"),        # sanctuary
        (-12, -4, 6.5, 10.0, 7.0, 8.6, "u"),          # NE sacristy
        (-12, -6, -9.0, -5.5, 7.0, 8.6, "u"),         # SW sacristy
        (20, 24, 6.5, 8.6, 7.6, 9.4, "u"),            # NE facade side bay
    ]
    for (u0, u1, v0, v1, eave, ridge, axis) in volumes:
        B.c = T((u0 + u1) / 2, (v0 + v1) / 2)
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1),
                    S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], eave, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.06)      # concrete basement
            B.strip(seg[0], seg[1], eave - 0.45, eave - 0.18, "trim", 0.13)  # dentil cornice
        gable_local(B, u0, u1, v0, v1, eave, ridge, axis)
    # semicircular apse NW of sanctuary + half-cone roof
    B.c = T(-12, -0.5)
    cu, cv, r = -12.0, -0.5, 4.9
    arc = [(cu - r * math.sin(math.pi * i / 10), cv - r * math.cos(math.pi * i / 10))
           for i in range(11)]  # v-5.4 -> u-16.9 -> v4.4
    for i in range(10):
        a, bb = T(*arc[i]), T(*arc[i + 1])
        B.wall(a, bb, 10.0, "wall", 0, 0)
        B.strip(a, bb, 0, 0.9, "trim", 0.06)
        g.triangle("roof", P(a, 10.0), P(bb, 10.0), P(T(cu, cv), 13.0))
    for i in (2, 5, 8):  # apse windows
        a, bb = T(*arc[i]), T(*arc[i + 1])
        B.arch(a, bb, 0.5, 0.95, 3.2, 8.2)
    # --- facade (SE, u=24) --------------------------------------------------
    B.c = T(10, -0.75)
    fac = S(24, -8.0, 24, 6.5)
    rose(B, fac, 0.535, 3.7, 10.3)
    arcade(B, S(24, -4.6, 24, 6.0), 6.15, 7.15, 11)
    for v in (-2.6, 0.4, 3.4):   # three arched door sets
        t = (v + 8.0) / 14.5
        B.arch(fac[0], fac[1], t, 1.85, 1.25, 5.35)
        B.door(fac[0], fac[1], t, w=1.65, h0=1.25, h1=4.35, double=True,
               transom=False)
    B.steps(fac[0], fac[1], (0.4 + 8.0) / 14.5, w=8.6, top=1.25, n=6)
    gable_brackets(B, S(24, -8.0, 24, 6.5), 0.5, EAVE, RIDGE, 0.5, 9)
    box_local(B, "accent", 23.85, 24.0, -0.85, -0.7, RIDGE, RIDGE + 1.15)  # cross
    box_local(B, "accent", 23.85, 24.0, -1.25, -0.3, RIDGE + 0.72, RIDGE + 0.87)
    # NE side bay paired windows + arcade gablet (photo p.1 right)
    bay = S(24, 6.5, 24, 8.6)
    for t in (0.32, 0.68):
        B.arch(bay[0], bay[1], t, 0.62, 2.4, 5.4)
    arcade(B, bay, 6.3, 7.15, 4)
    # --- nave sides: tall arched windows between buttresses -----------------
    for side, seg, us in [("SW", S(4, -8.0, 18.5, -8.0), [6.5, 10.0, 13.5, 17.0]),
                          ("NE", S(18.5, 6.5, 4, 6.5), [6.5, 10.0, 13.5, 17.0])]:
        B.c = T(11, -0.75)
        for u in us:
            t = (u - 4) / 14.5 if side == "SW" else (18.5 - u) / 14.5
            B.arch(seg[0], seg[1], t, 1.35, 3.1, 9.6, keystone=True)
            B.rect(seg[0], seg[1], t, 0.8, 0.35, 1.15, mullions=0)  # basement
        vv = -8.0 if side == "SW" else 6.5
        s = -1 if side == "SW" else 1
        for u in [4.8, 8.25, 11.75, 15.25, 18.4]:   # buttresses
            box_local(B, "wall", u - 0.42, u + 0.42, min(vv, vv + s * 0.55),
                      max(vv, vv + s * 0.55), 0, 7.6)
            box_local(B, "wall", u - 0.34, u + 0.34, min(vv, vv + s * 0.4),
                      max(vv, vv + s * 0.4), 7.6, 9.3)
            box_local(B, "trim", u - 0.44, u + 0.44, min(vv, vv + s * 0.57),
                      max(vv, vv + s * 0.57), 9.3, 9.55)
        brackets(B, seg, 10.05, 12)
    # --- transept gable ends: rose + tall windows + arcade ------------------
    for name, seg in [("SW", S(-6, -9.5, 4, -9.5)), ("NE", S(4, 11.0, -6, 11.0))]:
        B.c = T(-1, 0.75)
        rose(B, seg, 0.5, 3.3, 10.15)
        arcade(B, seg, 6.3, 7.25, 9)
        for t in (0.22, 0.5, 0.78):
            B.arch(seg[0], seg[1], t, 1.25, 2.2, 5.9)
        gable_brackets(B, seg, 0.5, EAVE, 14.2, 0.5, 8)
    # Second Ave entrance near rear (NE side) + rear door
    B.c = T(-8, 8)
    ne_rear = S(-4, 10.0, -12, 10.0)
    B.door(ne_rear[0], ne_rear[1], 0.78, w=1.3, h0=0.9, h1=3.6, double=True,
           transom=True)
    B.steps(ne_rear[0], ne_rear[1], 0.78, w=2.2, top=0.9, n=4)
    # chimney tower at rear (photos pp.1,13)
    B.c = T(-10, 8.2)
    box_local(B, "wall", -11.1, -9.2, 7.3, 9.2, 0, 15.2)
    for seg in [S(-9.2, 7.3, -9.2, 9.2), S(-11.1, 9.2, -9.2, 9.2)]:
        B.arch(seg[0], seg[1], 0.5, 0.7, 11.5, 14.3)
        B.rect(seg[0], seg[1], 0.5, 0.45, 6.0, 10.8, mullions=0)
    box_local(B, "roof", -11.45, -8.85, 6.95, 9.55, 15.2, 15.75)  # cap slab
    # --- campanile (SW of facade) -------------------------------------------
    B.c = T(21.5, -7.5)
    TU0, TU1, TV0, TV1 = 18.5, 24.5, -10.5, -4.5
    tf = {"se": S(TU1, TV0, TU1, TV1), "sw": S(TU0, TV0, TU1, TV0),
          "nw": S(TU0, TV1, TU0, TV0), "ne": S(TU1, TV1, TU0, TV1)}
    for a, bb in tf.values():
        B.wall(a, bb, 23.0, "wall", 0, 0)
        B.strip(a, bb, 0, 0.9, "trim", 0.06)
        B.strip(a, bb, 22.35, 22.75, "trim", 0.20)   # balustrade/cornice band
        B.strip(a, bb, 10.7, 11.0, "trim", 0.12)
    for name in ("se", "sw"):
        a, bb = tf[name]
        rose(B, (a, bb), 0.5, 2.15, 19.6)             # rose/clock opening
        B.rect(a, bb, 0.5, 1.15, 21.15, 22.25, mat="trim", trim=False,
               mullions=0)                            # terra-cotta shield panel
        for t in (0.38, 0.62):                        # paired slit windows
            B.rect(a, bb, t, 0.34, 15.6, 17.9, mullions=0)
            B.rect(a, bb, t, 0.34, 11.6, 13.6, mullions=0)
            B.arch(a, bb, t, 0.55, 2.3, 5.6)         # baptistry windows
        arcade(B, (a, bb), 6.3, 7.2, 5)
    # open belfry: corner piers + arched openings, 23.0..26.4
    for (uu, vv) in [(TU0, TV0), (TU0, TV1), (TU1, TV0), (TU1, TV1)]:
        box_local(B, "wall", uu - 0.55, uu + 0.55, vv - 0.55, vv + 0.55, 23.0, 26.4)
    for name in ("se", "sw", "nw", "ne"):
        a, bb = tf[name]
        B.wall(a, bb, 26.4, "wall", 25.55, 0)         # arch head band
        B.poly(a, bb, 0.5, 2.5, [(-.5, 23.15), (.5, 23.15), (.5, 24.65),
               (0.35, 25.55), (0, 25.9), (-0.35, 25.55), (-.5, 24.65)],
               "accent", 0.06)
        B.strip(a, bb, 23.0, 23.35, "trim", 0.16)     # balustrade rail
    # wide overhanging cap + low hip + cross to 95ft
    box_local(B, "roof", TU0 - 0.75, TU1 + 0.75, TV0 - 0.75, TV1 + 0.75, 26.4, 27.05)
    cu, cv = (TU0 + TU1) / 2, (TV0 + TV1) / 2
    corners = [(TU0 - 0.55, TV0 - 0.55), (TU1 + 0.55, TV0 - 0.55),
               (TU1 + 0.55, TV1 + 0.55), (TU0 - 0.55, TV1 + 0.55)]
    for i in range(4):
        g.triangle("roof", P(T(*corners[i]), 27.05),
                   P(T(*corners[(i + 1) % 4]), 27.05), P(T(cu, cv), 28.15))
    box_local(B, "accent", cu - 0.07, cu + 0.07, cv - 0.07, cv + 0.07, 28.05, TOTAL)
    box_local(B, "accent", cu - 0.07, cu + 0.07, cv - 0.42, cv + 0.42, 28.55, 28.7)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Leo's Catholic Church", GERS, B,
                [0.59, 0.41, 0.33, 1], [0.30, 0.28, 0.27, 1], [0.15, 0.22, 0.28, 1],
                EAVE, TOTAL,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15,17,19,23 "
                "viewed. Roman-cross vitrified brick + buff terra cotta, low "
                "gable nave eave 11.0/ridge 14.6m, facade rose + blind arcade "
                "+ 3 arched doors, transept roses, buttressed tall windows, "
                "semicircular apse, sacristies, chimney tower, 95ft (29.0m) "
                "campanile with open belfry/balustrade/overhanging cap+cross "
                "(text height overrides Overture ML main-block height). No "
                "generator, no photo textures.",
                texture="brick")
