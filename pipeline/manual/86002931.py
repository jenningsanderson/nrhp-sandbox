#!/usr/bin/env python3
"""MANUAL bespoke: Lincoln Lodge (86002931), Stemple Pass Rd, Lincoln.
Read S7 + Photos pp.1,3,5,7,9 (p.7 ca.1960 addition non-contributing,
p.9 1922 laundry log building separate - neither modeled). Evidence:
2-story gable-roofed log building on concrete foundation, 32x80 ft
(9.75x24.4m), large peeled unhewn pine/tamarack logs, overlapping full
saddle notches, south elevation one 4/4 + seven 6/6 double-hung windows
BOTH floors, east gable 3x 6/6 each floor, wood-shingle gable above eaves
to overhanging roof on five large wooden brackets, 6/6 window upper gable,
metal fire escape centre of east gable, north identical fenestration +
small T-111 lean-to toward centre.
FOOTPRINT FLAG (MAJOR): Overture polygon 46.9x23.5m merges lodge + west
addition + north structures. Model = lodge only 24.4x9.75m aligned to
footprint south+east edges (local u=east7deg, v=north). Heights: eave 5.8,
ridge 9.9 by 2 stories + steep roof in photos; Overture ML 3.16m and
manifest total 6.36m rejected as impossible for 2-story lodge (flagged)."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "86002931", "5f33efd3-2101-4526-b5cb-82cb93c249a6"
A = math.radians(7); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, TOP = 5.8, 9.9
U0, U1, V0, V1 = -1.0, 23.4, -7.0, 2.75   # 24.4 x 9.75 m, south+east edges of footprint
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"south": S(U0, V0, U1, V0), "east": S(U1, V0, U1, V1),
             "north": S(U1, V1, U0, V1), "west": S(U0, V1, U0, V0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.06)   # concrete foundation
        # horizontal log courses as geometry strips
        for i in range(1, 15):
            B.strip(seg[0], seg[1], i*0.39, i*0.39+0.045, "wall", 0.035)
    def at_u(u): return (u-U0)/(U1-U0)
    def at_v(v): return (v-V0)/(V1-V0)
    # south principal facade: 8 bays both floors (text), door at bay 5 ground (photo)
    s = faces["south"]; bays = [U0+2.0+i*3.05 for i in range(8)]
    for i, u in enumerate(bays):
        B.rect(s[0], s[1], at_u(u), 0.95, 3.55, 5.15, mullions=1)
        if i == 4:
            B.door(s[0], s[1], at_u(u), w=1.05, h0=0.35, h1=2.45, transom=False)
        else:
            B.rect(s[0], s[1], at_u(u), 0.95, 0.95, 2.55, mullions=1)
    # north identical fenestration + lean-to toward centre (p.5)
    n = faces["north"]
    for i, u in enumerate(bays):
        B.rect(n[0], n[1], 1-at_u(u), 0.95, 3.55, 5.15, mullions=1)
        if i not in (3, 4):
            B.rect(n[0], n[1], 1-at_u(u), 0.95, 0.95, 2.55, mullions=1)
    # lean-to: small shed volume on north, centre-east
    yaw = math.atan2(-EU[1], EU[0])
    for seg in [S(12.5, V1+1.5, 17.5, V1+1.5), S(17.5, V1+1.5, 17.5, V1), S(12.5, V1, 12.5, V1+1.5)]:
        B.wall(seg[0], seg[1], 2.5, "roof", 0, 0)
    B.roof_quad("roof", (T(12.3, V1-0.1), 3.1), (T(17.7, V1-0.1), 3.1),
                (T(17.7, V1+1.7), 2.5), (T(12.3, V1+1.7), 2.5))
    # east gable end: 3 windows each floor
    e = faces["east"]
    for v in (-5.2, -2.1, 1.0):
        B.rect(e[0], e[1], at_v(v), 0.95, 0.95, 2.55, mullions=1)
        B.rect(e[0], e[1], at_v(v), 0.95, 3.55, 5.15, mullions=1)
    # west gable end (addition attached historically; windows inferred)
    w = faces["west"]
    for v in (-5.2, -2.1, 1.0):
        B.rect(w[0], w[1], 1-at_v(v), 0.95, 3.55, 5.15, mullions=1)
    B.door(w[0], w[1], 1-at_v(-2.1), w=1.05, h0=0.35, h1=2.45, transom=False)
    # saddle-notch log ends protruding at corners, stacked
    for (cu, cv) in [(U0, V0), (U0, V1), (U1, V0), (U1, V1)]:
        for i in range(12):
            h = 0.45+i*0.46
            for du, dv, ln, wd in [(0.28, 0, 0.75, 0.30), (0, 0.28, 0.30, 0.75)]:
                su = 1 if cu == U1 else -1; sv = 1 if cv == V1 else -1
                c = T(cu+su*du*(1 if i % 2 == 0 else 0.4), cv+sv*dv*(1 if i % 2 else 0.4))
                g.box("wall", [c[0], h, -c[1]], [ln, 0.34, wd], yaw=yaw)
    # ---- steep gable roof, ridge along u, wide overhangs, metal ----
    cv = (V0+V1)/2
    B.roof_quad("roof", (T(U0-0.9, V0-0.65), EAVE), (T(U1+0.9, V0-0.65), EAVE),
                (T(U1+0.9, cv), TOP), (T(U0-0.9, cv), TOP))
    B.roof_quad("roof", (T(U1+0.9, V1+0.65), EAVE), (T(U0-0.9, V1+0.65), EAVE),
                (T(U0-0.9, cv), TOP), (T(U1+0.9, cv), TOP))
    # wood-shingle gables + upper 6/6 window + five brackets each end
    for u, flip in [(U1, False), (U0, True)]:
        g.triangle("wall", P(T(u, V0), EAVE), P(T(u, V1), EAVE), P(T(u, cv), TOP-0.25))
        seg = S(u+ (0.07 if not flip else -0.07), V0, u+(0.07 if not flip else -0.07), V1)
        tt = 0.5
        B.rect(seg[0], seg[1], tt, 0.9, 7.0, 8.5, mullions=1)
        for i in range(5):
            v = V0+1.1+i*(V1-V0-2.2)/4
            # bracket: diagonal strut under overhang (stepped boxes)
            for k in range(3):
                du = (0.25+k*0.28) * (1 if not flip else -1)
                c = T(u+du, v)
                g.box("wall", [c[0], EAVE+0.15+k*0.42, -c[1]], [0.34, 0.16, 0.16], yaw=yaw)
    # metal fire escape centre of east gable: platforms + stair + rails (accent)
    def abox(u, v, wdt, dep, h0, h1):
        c = T(u, v); g.box("accent", [c[0], (h0+h1)/2, -c[1]], [wdt, h1-h0, dep], yaw=yaw)
    abox(U1+0.55, -2.1, 1.1, 2.4, 3.35, 3.48)          # upper platform
    abox(U1+1.05, -2.1, 0.07, 2.4, 4.25, 4.33)         # rail
    for i in range(8):                                  # stair down southward
        abox(U1+0.55, -3.5-i*0.32, 0.95, 0.36, 3.1-i*0.38, 3.22-i*0.38)
    abox(U1+1.0, -4.6, 0.07, 2.6, 2.6, 2.68)
    # stovepipes through south slope (photo)
    for u in (9.5, 15.5):
        c = T(u, cv-1.6)
        g.cylinder("accent", [c[0], 8.2, -c[1]], 0.11, 1.3, segments=8)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Lincoln Lodge", GERS, B,
      [0.34, 0.24, 0.17, 1], [0.62, 0.62, 0.60, 1], [0.18, 0.22, 0.26, 1], EAVE, TOP,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. 24.4x9.75m (32x80ft text) 2-story log lodge, 8-bay S/N fenestration, 3-window east gable, shingle gables on 5 brackets, saddle-notch corners, east fire escape, north lean-to. Footprint merges addition+other structures (major flag); addition/laundry not modeled. Eave 5.8/ridge 9.9; ML height rejected. No generator, no photo textures.",
      texture="clapboard")
