#!/usr/bin/env python3
"""MANUAL bespoke: Joliet High School (86000887). Read inventory Physical
Description + Photos p.1(1912 postcard)/3(1938)/5(1985 looking NW),
captions pp.2/4/6. Cache-first, no NPS fetch.
1912 main: 12ft rubble-stone/concrete basement, common-bond brick,
continuous sandstone belt course/watertable, south facade symmetrical
projecting central gable (7 tall narrow windows both levels, exposed
shaped rafters), flanked 7 windows either side upper, sandstone sills,
belt course across cornice w/ corbelled stone detailing (partial E/W),
east wood-frame gable vestibule (wood shingles, clapboard, cornerboards,
double doors, patterned-shingle gable) flanked 2 2/1 windows lower,
east upper row of 9 tall + sandstone-framed panel, north upper 5 tall
alternating 4 chimney piers, lower multipane + panelled rear door,
west lower wood gable vestibule + east lower 3 wide. Alterations:
entrance enclosed, belfry REMOVED (omit; 1912/1938 photos show it),
most windows infilled (some lower/east panels modeled as plywood trim).
1938 gym west: Flemish-bond polychrome brick, soldier row under windows,
stone-coping cornice w/ dressed-stone detail, N/S 3 tall windows, E row
8 paired multipane sandstone-framed, W square stage projection,
GYMNASIUM stone panel + metal double doors/sidelights at join.
FOOTPRINT MISMATCH MAJOR: Overture/OSM campus polygon 168x123m incl.
later elementary/additions (excluded from nomination); sculpted historic
1912+1938 core only ~50m wide centred on centroid, axis 27deg from
polygon grid. Heights photo-ratio: basement 2.7, cornice 7.7 (Overture
ML 6.12 low), central gable 10.0, gym parapet 7.3."""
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
 {'gersId':'6f82927e-a4f3-4a6e-9861-8edb7bbd7157','version':2,
  'outline':[[-108.9752217,45.4870831],[-108.9752858,45.4871695],[-108.9756127,45.4870503],[-108.9755432,45.4869566],[-108.9757064,45.4868971],[-108.9756019,45.4867564],[-108.9754442,45.486814],[-108.9753733,45.4867185],[-108.975045,45.4868383],[-108.9751134,45.4869305],[-108.9749292,45.4869977],[-108.9748754,45.4869252],[-108.9742125,45.487167],[-108.9741827,45.4871269],[-108.9739445,45.4872138],[-108.9737866,45.4870011],[-108.9735536,45.4870861],[-108.9736629,45.4872332],[-108.973581,45.4872631],[-108.9736389,45.487341],[-108.973739,45.4873045],[-108.9738277,45.4874239],[-108.9737935,45.4874364],[-108.9738342,45.4874912],[-108.9737119,45.4875358],[-108.9738854,45.4877696],[-108.9739483,45.4877467],[-108.9740092,45.4878288],[-108.9744502,45.4876679],[-108.9742275,45.4873679],[-108.9742773,45.4873498],[-108.9742959,45.4873747],[-108.9745287,45.4872898],[-108.9745093,45.4872636],[-108.9750216,45.4870767],[-108.9750088,45.4870595],[-108.9750405,45.4870479],[-108.9750998,45.4871276],[-108.9752217,45.4870831]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000887", "6f82927e-a4f3-4a6e-9861-8edb7bbd7157"
ANG = math.radians(27)  # u east-ish along south facade, v north-ish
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
    def bands(u0, u1, v0, v1, cornice):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.strip(a, bb, 0, 2.7, "trim", 0.07)          # stone basement (light)
            B.strip(a, bb, 2.7, 2.95, "trim", 0.16)       # sandstone belt/watertable
            B.strip(a, bb, cornice-0.62, cornice-0.38, "trim", 0.12)  # belt across cornice
            B.strip(a, bb, cornice-0.38, cornice, "wall", 0.18)       # corbelled band
            B.strip(a, bb, cornice, cornice+0.18, "trim", 0.22)       # coping
    def corbels(a, bb, h, n):
        for i in range(n):
            B.poly(a, bb, (i+0.5)/n, 0.34, [(-.5, h), (.5, h), (.5, h+0.34), (-.5, h+0.34)], "trim", 0.21)
    def vestibule(u_face, v_c, outward):  # wood gable vestibule on E (+1) / W (-1) wall
        u0, u1 = (u_face, u_face+1.7) if outward > 0 else (u_face-1.7, u_face)
        walls(u0, u1, v_c-1.5, v_c+1.5, 3.1, "trim")
        # gable roof ridge along u
        B.roof_quad("roof", (T(u0-0.2, v_c-1.75), 3.1), (T(u1+0.2, v_c-1.75), 3.1),
                    (T(u1+0.2, v_c), 4.25), (T(u0-0.2, v_c), 4.25))
        B.roof_quad("roof", (T(u1+0.2, v_c+1.75), 3.1), (T(u0-0.2, v_c+1.75), 3.1),
                    (T(u0-0.2, v_c), 4.25), (T(u1+0.2, v_c), 4.25))
        uf = u1 if outward > 0 else u0
        g.triangle("trim", P(T(uf, v_c-1.5), 3.1), P(T(uf, v_c+1.5), 3.1), P(T(uf, v_c), 4.18))
        centre((u0+u1)/2, v_c); a, bb = S(uf, v_c-1.5, uf, v_c+1.5) if outward > 0 else S(uf, v_c+1.5, uf, v_c-1.5)
        B.door(a, bb, 0.5, w=1.5, h0=0.25, h1=2.45, double=True, transom=False)
        B.steps(a, bb, 0.5, w=1.9, top=0.25, n=2)

    # main block u -6..28 (34m), v -9..9 ; gym u -24..-7, v -10..10
    MU0, MU1, V0, V1, CORN = -6.0, 28.0, -9.0, 9.0, 7.7
    walls(MU0, MU1, V0, V1, CORN, "wall")
    bands(MU0, MU1, V0, V1, CORN)
    box("roof", 11, 0, CORN-0.42, 33.4, 0.16, 17.4)  # flat roof behind parapet
    # central projecting gable pavilion (south, enclosed entrance)
    PU0, PU1 = 6.0, 16.0
    walls(PU0, PU1, -10.3, V0, CORN, "wall")
    centre(11, -9.6)
    for a, bb in [S(PU0, -10.3, PU1, -10.3), S(PU1, -10.3, PU1, V0), S(PU0, V0, PU0, -10.3)]:
        B.strip(a, bb, 0, 2.7, "trim", 0.07); B.strip(a, bb, 2.7, 2.95, "trim", 0.16)
    # gable roof over pavilion, ridge along v, shaped rafter tails at front
    B.roof_quad("roof", (T(PU0-0.45, -10.75), CORN), (T(PU0-0.45, -6.0), CORN),
                (T(11, -6.0), 10.0), (T(11, -10.75), 10.0))
    B.roof_quad("roof", (T(PU1+0.45, -6.0), CORN), (T(PU1+0.45, -10.75), CORN),
                (T(11, -10.75), 10.0), (T(11, -6.0), 10.0))
    g.triangle("wall", P(T(PU0, -10.3), CORN), P(T(PU1, -10.3), CORN), P(T(11, -10.3), 9.92))
    centre(11, -9.6); a, bb = S(PU0, -10.3, PU1, -10.3)
    for i in range(7):  # 7 tall narrow, both levels (lower = enclosed entry level)
        u = PU0+1.15+i*1.28
        B.rect(a, bb, (u-PU0)/10, 0.72, 4.35, 6.95, mullions=1)
        if i == 3:
            B.door(a, bb, (u-PU0)/10, w=1.45, h0=0.35, h1=2.6, double=True, transom=True)
        else:
            B.rect(a, bb, (u-PU0)/10, 0.72, 0.85, 2.45, mullions=1)
    B.steps(a, bb, 0.5, w=3.2, top=0.35, n=2)
    B.rect(a, bb, 0.5, 0.85, 8.15, 8.95, mullions=1)  # gable window (p.3/5)
    for k in range(7):  # exposed rafter tails under front rake
        u = PU0+0.7+k*1.45; h = CORN+0.15+ (1-abs(u-11)/5.5)*1.55
        B.poly(a, bb, (u-PU0)/10, 0.14, [(-.5, h-0.42), (.5, h-0.42), (.5, h), (-.5, h)], "trim", 0.42)
    corbels(a, bb, CORN-0.38, 16)
    # south wings: 7 upper either side, lower windows/infill
    centre(11, 0); a, bb = S(MU0, V0, MU1, V0)
    for side in (-1, 1):
        for i in range(7):
            u = 11 + side*(6.1+i*1.62)
            if MU0+0.6 < u < MU1-0.6:
                B.rect(a, bb, (u-MU0)/34, 0.85, 4.35, 6.95, mullions=1)
    for u in (-3.5, 0.5, 3.8, 18.2, 21.6, 25.0):
        B.rect(a, bb, (u-MU0)/34, 1.15, 0.85, 2.45, mullions=2)
    for u in (23.3, 26.6):  # plywood infill panels (1985, p.5)
        B.poly(a, bb, (u-MU0)/34, 1.15, [(-.5, 0.8), (.5, 0.8), (.5, 2.5), (-.5, 2.5)], "trim", 0.09)
    corbels(a, bb, CORN-0.38, 44)
    # east wall: upper 9 + panel, lower vestibule + 2, 3 wide lower south
    centre(11, 0); a, bb = S(MU1, V0, MU1, V1)
    for i in range(9):
        v = -7.2+i*1.55
        B.rect(a, bb, (v-V0)/18, 0.82, 4.35, 6.95, mullions=1)
    B.poly(a, bb, (7.6-V0)/18, 2.3, [(-.5, 4.2), (.5, 4.2), (.5, 7.1), (-.5, 7.1)], "wall", 0.10)
    B.poly(a, bb, (7.6-V0)/18, 2.5, [(-.5, 4.08), (.5, 4.08), (.5, 4.22), (-.5, 4.22)], "trim", 0.12)
    for v in (-6.8, -3.9, 3.9, 6.8):
        B.rect(a, bb, (v-V0)/18, 1.25, 0.85, 2.45, mullions=2)
    vestibule(MU1, 0.0, +1)
    corbels(a, bb, CORN-0.38, 12)
    # north rear: upper 5 + 4 chimney piers, lower multipane + door
    centre(11, 0); a, bb = S(MU1, V1, MU0, V1)
    for i in range(5):
        u = 2.5+i*4.4
        B.rect(a, bb, (MU1-u)/34, 1.15, 4.35, 6.95, mullions=2)
    for i in range(4):
        u = 4.7+i*4.4
        B.poly(a, bb, (MU1-u)/34, 1.05, [(-.5, 2.95), (.5, 2.95), (.5, CORN+0.55), (-.5, CORN+0.55)], "wall", 0.20)
        B.poly(a, bb, (MU1-u)/34, 1.25, [(-.5, CORN+0.42), (.5, CORN+0.42), (.5, CORN+0.62), (-.5, CORN+0.62)], "trim", 0.24)
    for u in (-2.0, 3.0, 8.0, 15.0, 20.0, 25.0):
        B.rect(a, bb, (MU1-u)/34, 1.7, 0.85, 2.45, mullions=3)
    B.door(a, bb, (MU1-11.5)/34, w=1.05, h0=0.3, h1=2.5, transom=False)
    # west wall of main (mostly gym join) + lower vestibule south part
    centre(11, 0); a, bb = S(MU0, V1, MU0, V0)
    for v in (-6.5, 6.5):
        B.rect(a, bb, (V1-v)/18, 0.9, 4.35, 6.95, mullions=1)
    vestibule(MU0, -5.5, -1)
    # ---- 1938 gymnasium west ----
    GU0, GU1, GV0, GV1, GCORN = -24.0, -7.0, -10.0, 10.0, 7.3
    walls(GU0, GU1, GV0, GV1, GCORN, "wall")
    bands(GU0, GU1, GV0, GV1, GCORN)
    box("roof", -15.5, 0, GCORN-0.42, 16.4, 0.16, 19.4)
    # south + north: 3 tall windows, soldier row beneath
    for (aa, sgn) in [(S(GU0, GV0, GU1, GV0), 1), (S(GU1, GV1, GU0, GV1), -1)]:
        centre(-15.5, 0); a, bb = aa
        for u in (-20.5, -15.5, -10.5):
            t = (u-GU0)/17 if sgn > 0 else (GU1-u)/17
            B.rect(a, bb, t, 1.7, 3.6, 6.55, mullions=2)
            B.poly(a, bb, t, 1.95, [(-.5, 3.32), (.5, 3.32), (.5, 3.56), (-.5, 3.56)], "trim", 0.11)
            B.rect(a, bb, t, 1.15, 0.85, 2.4, mullions=1)
        corbels(a, bb, GCORN-0.38, 20)
    # east gym wall row of 8 paired (at join, visible in gap) + GYM panel/doors south join
    centre(-15.5, 0); a, bb = S(GU1, GV0, GU1, GV1)
    for i in range(8):
        v = -8.4+i*2.4
        B.rect(a, bb, (v-GV0)/20, 1.35, 3.9, 6.4, mullions=2)
    centre(-15.5, 0); a, bb = S(GU0, GV0, GU1, GV0)
    B.poly(a, bb, 0.88, 3.4, [(-.5, 3.05), (.5, 3.05), (.5, 3.55), (-.5, 3.55)], "trim", 0.14)  # GYMNASIUM panel, no lettering
    B.door(a, bb, 0.88, w=1.8, h0=0.3, h1=2.65, double=True, transom=False)
    for du in (-1.35, 1.35):
        B.rect(a, bb, 0.88+du/17, 0.55, 0.55, 2.65, mullions=0)  # sidelights
    # west stage projection
    walls(GU0-1.8, GU0, -4.5, 4.5, 6.1, "wall")
    centre(GU0-0.9, 0)
    for a, bb in [S(GU0-1.8, -4.5, GU0-1.8, 4.5)]:
        B.strip(a, bb, 0, 2.7, "trim", 0.07); B.strip(a, bb, 5.85, 6.1, "trim", 0.18)
        for v in (-2.6, 0, 2.6):
            B.rect(a, bb, (v+4.5)/9, 0.95, 3.7, 5.5, mullions=1)
    box("roof", GU0-0.9, 0, 6.02, 1.9, 0.16, 9.2)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Joliet High School", GERS, B,
        [0.58, 0.36, 0.28, 1], [0.36, 0.34, 0.32, 1], [0.15, 0.19, 0.23, 1],
        7.7, 10.0,
        "Manual bespoke inventory+Photos pp.1,3,5: 1912 brick main, stone basement/belt, central projecting gable 7+7+7 south, east vestibule+9 upper, north 5+chimney piers, 1938 gym west, belfry removed omitted, infill panels. FOOTPRINT MISMATCH campus 168x123m; historic core centred. Cornice7.7/gable9.5 photo-ratio. No generator/photo textures.",
        texture="brick")
