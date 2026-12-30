#!/usr/bin/env python3
"""MANUAL bespoke: Methodist Episcopal Church of Anaconda (94000783).
Read S7 + continuation p.1, Photos pp.1,3,5,7,9 (even=captions).
Cache-first, no NPS fetch.
1890/1897/1905 Late Gothic Revival, single story, cruciform plan, high
intersecting gable roof moderate pitch, square tower SW corner, rear
single-story wing, common-bond red brick (1950s decorative veneer apron
at foundation), stone foundation, asphalt shingles (wood on tower),
tall Gothic stained-glass windows w/ hood moldings each elevation,
buttressed gable corners, large central Gothic window per primary
elevation = lower tripartite band beneath large circular opening in
upper arch (Lowry/Ladies Aid stained glass, elsewhere wood panels),
narrow lanceolate flanks. Tower/steeple twice building height: lower
diagonal buttresses flank paired Gothic + flat-arch windows, upper
octagonal w/ Gothic louvered vents, octagonal steeple w/ gablets at
base, gold cross. Entrance recessed in west wall sheltered by tower,
roof flares at eaves over entrance. Octagonal bay NW corner. 1905 rear
addition lower, hip roof, octagonal bay spanning west side w/ pair
hooded Gothic windows, dormers in hip eave, secondary entrance paired
wood doors under Gothic transom. North brick bearing wall vestige.
FOOTPRINT MISMATCH: ML rectangle 12.5x5.8m partial (low/provisional);
sculpted at evidence scale ~32m incl. rear wing centred on centroid,
long axis from footprint (63deg). Heights: eave 4.6, ridge 8.8,
steeple 17.6 (twice building, S7); Overture ML 3.29 rejected."""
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
 {'gersId':'5a3e2c21-031e-4253-9f5c-fe2ae04ab4c4','version':4,
  'outline':[[-112.951295,46.128301],[-112.951228,46.128278],[-112.951155,46.128379],[-112.951222,46.128402],[-112.951295,46.128301]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000783", "5a3e2c21-031e-4253-9f5c-fe2ae04ab4c4"
ANG = math.radians(63)  # u east-ish (nave axis), v north-ish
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
    def gable(u0, u1, v0, v1, eave, ridge, axis):
        ov = 0.42
        if axis == 'u':  # ridge along u, gables E/W
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave),
                        (T(u1+ov, vm), ridge), (T(u0-ov, vm), ridge))
            B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave),
                        (T(u0-ov, vm), ridge), (T(u1+ov, vm), ridge))
            for u in (u0, u1):
                g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge-0.1))
        else:  # ridge along v, gables S/N
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u0-ov, v1+ov), eave),
                        (T(um, v1+ov), ridge), (T(um, v0-ov), ridge))
            B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u1+ov, v0-ov), eave),
                        (T(um, v0-ov), ridge), (T(um, v1+ov), ridge))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge-0.1))
    def buttress(u, v, du, dv):
        # stepped diagonal corner buttress
        for i, (off, h) in enumerate([(0.42, 2.2), (0.28, 3.6), (0.15, 4.7)]):
            box("wall", u+du*off, v+dv*off, h/2, 0.62-i*0.1, h, 0.62-i*0.1)
            box("trim", u+du*off, v+dv*off, h-0.08, 0.74-i*0.1, 0.16, 0.74-i*0.1)
    def big_window(a, bb, t, length):
        # central Gothic: tripartite lower band + circular opening in arch
        B.gothic(a, bb, t, 2.5, 1.55, 6.9)
        B.disc(a, bb, t, 1.85, 5.35, "trim", 0.10, ring=True, seg=18)
        B.disc(a, bb, t, 1.55, 5.35, "accent", 0.13, seg=18)
        # cross mullion in circular window (Lowry window, p.5)
        B.poly(a, bb, t, 0.13, [(-.5, 4.65), (.5, 4.65), (.5, 6.05), (-.5, 6.05)], "trim", 0.16)
        B.poly(a, bb, t, 1.35, [(-.5, 5.55), (.5, 5.55), (.5, 5.68), (-.5, 5.68)], "trim", 0.16)
        for du in (-0.72, 0, 0.72):  # tripartite band
            B.poly(a, bb, t+du/length, 0.55, [(-.5, 1.7), (.5, 1.7), (.5, 4.15), (-.5, 4.15)], "accent", 0.12)
        B.poly(a, bb, t, 2.3, [(-.5, 4.18), (.5, 4.18), (.5, 4.36), (-.5, 4.36)], "trim", 0.14)

    EAVE, RIDGE = 4.6, 8.8
    # nave u -11..10, v -5.5..5.5 ; transept u -6.5..2.5, v -8..8
    walls(-11, 10, -5.5, 5.5, EAVE, "wall")
    walls(-6.5, 2.5, -8, 8, EAVE, "wall")
    for (u0, u1, v0, v1) in [(-11, 10, -5.5, 5.5), (-6.5, 2.5, -8, 8)]:
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.strip(a, bb, 0, 0.95, "roof", 0.09)    # stone foundation/veneer apron
            B.strip(a, bb, 0.95, 1.12, "trim", 0.13)
    gable(-11, 10, -5.5, 5.5, EAVE, RIDGE, 'u')
    gable(-6.5, 2.5, -8, 8, EAVE, RIDGE, 'v')
    for u, v, du, dv in [(-6.5, -8, -1, -1), (2.5, -8, 1, -1), (-6.5, 8, -1, 1), (2.5, 8, 1, 1),
                         (-11, 5.5, -1, 1), (10, -5.5, 1, -1), (10, 5.5, 1, 1)]:
        buttress(u, v, du, dv)
    # south transept gable: big window + lanceolate flanks (pp.1,5,7)
    centre(-2, 0); a, bb = S(-6.5, -8, 2.5, -8)
    big_window(a, bb, 0.5, 9)
    for u in (-5.4, 1.4):
        B.gothic(a, bb, (u+6.5)/9, 0.78, 1.7, 4.9)
    # north transept gable: same, circular = wood panel (accent darker via roof)
    centre(-2, 0); a, bb = S(2.5, 8, -6.5, 8)
    big_window(a, bb, 0.5, 9)
    for u in (-5.4, 1.4):
        B.gothic(a, bb, (2.5-u)/9, 0.78, 1.7, 4.9)
    # west gable (u=-11): big window + flanks, entrance recessed by tower
    centre(0, 0); a, bb = S(-11, 5.5, -11, -5.5)
    big_window(a, bb, 0.5, 11)
    for v in (-3.9, 3.9):
        B.gothic(a, bb, (5.5-v)/11, 0.78, 1.7, 4.9)
    # nave south wall east of transept: 4 Gothic windows (p.5); west stub 1
    centre(0, 0); a, bb = S(-11, -5.5, 10, -5.5)
    for u in (-9.2, 4.2, 6.4, 8.6):
        B.gothic(a, bb, (u+11)/21, 0.95, 1.7, 4.35)
    # nave north wall: windows + brick bearing wall vestige strip
    centre(0, 0); a, bb = S(10, 5.5, -11, 5.5)
    for u in (-9.2, 4.2, 6.4, 8.6):
        B.gothic(a, bb, (10-u)/21, 0.95, 1.7, 4.35)
    B.strip(a, bb, 0, 3.4, "wall", 0.34)
    # transept side walls (E/W of south arm): lanceolate windows
    for (aa, bbb) in [S(2.5, -8, 2.5, -5.5), S(-6.5, -5.5, -6.5, -8),
                      S(2.5, 5.5, 2.5, 8), S(-6.5, 8, -6.5, 5.5)]:
        centre(-2, 0); a, bb = aa, bbb
        B.gothic(a, bb, 0.5, 0.8, 1.7, 4.6)
    # NW octagonal bay
    p = T(-11, 5.5); g.cylinder("wall", [p[0], 0, -p[1]], 1.55, EAVE, segments=8)
    g.cylinder("roof", [p[0], EAVE, -p[1]], 1.75, 1.5, segments=8, radius_top=0.25)
    # ---- SW tower: square lower, octagonal upper, steeple ----
    TU, TV = -11.2, -8.2  # tower centre, SW of transept/nave junction
    walls(TU-2.1, TU+2.1, TV-2.1, TV+2.1, 8.6, "wall")
    centre(TU, TV)
    for a, bb in [S(TU-2.1, TV-2.1, TU+2.1, TV-2.1), S(TU+2.1, TV-2.1, TU+2.1, TV+2.1),
                  S(TU+2.1, TV+2.1, TU-2.1, TV+2.1), S(TU-2.1, TV+2.1, TU-2.1, TV-2.1)]:
        B.strip(a, bb, 0, 0.95, "roof", 0.09)
        B.strip(a, bb, 5.55, 5.85, "trim", 0.20)   # white band below belfry (photo)
        B.strip(a, bb, 8.35, 8.6, "trim", 0.20)
    for du, dv in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        buttress(TU+du*2.1, TV+dv*2.1, du, dv)
    # paired Gothic + flat-arch windows S and W tower faces
    centre(TU, TV); a, bb = S(TU-2.1, TV-2.1, TU+2.1, TV-2.1)
    for du in (-0.62, 0.62):
        B.gothic(a, bb, (du+2.1)/4.2, 0.72, 1.6, 4.1)
        B.arch(a, bb, (du+2.1)/4.2, 0.66, 4.55, 5.45)
    centre(TU, TV); a, bb = S(TU-2.1, TV+2.1, TU-2.1, TV-2.1)
    for dv in (-0.62, 0.62):
        B.gothic(a, bb, (2.1-dv)/4.2, 0.72, 1.6, 4.1)
        B.arch(a, bb, (2.1-dv)/4.2, 0.66, 4.55, 5.45)
    # main entrance recessed west wall under tower/flared eave
    centre(TU, TV); a, bb = S(TU-2.1, TV+2.1, TU-2.1, TV-2.1)
    B.door(a, bb, 0.5, w=1.5, h0=0.35, h1=2.5, double=True, transom=False)
    B.steps(a, bb, 0.5, w=2.1, top=0.35, n=2)
    B.roof_quad("roof", (T(TU-3.3, TV-1.6), 3.15), (T(TU-3.3, TV+1.6), 3.15),
                (T(TU-2.0, TV+1.6), 3.95), (T(TU-2.0, TV-1.6), 3.95))  # flared eave cover
    # octagonal belfry w/ louvered Gothic vents (light slats)
    p = T(TU, TV)
    g.cylinder("wall", [p[0], 8.6, -p[1]], 2.05, 2.9, segments=8)
    g.cylinder("trim", [p[0], 11.35, -p[1]], 2.28, 0.32, segments=8)
    for k in range(8):
        ang = k*math.pi/4 + math.pi/8
        # vent panel on each octagon face (plan offset, segment facing out)
        cu, cv = TU+1.92*math.cos(ang+ANG)*0+1.92*math.cos(ang), TV+1.92*math.sin(ang)
        # build small segment tangent at (cu,cv) in local coords
        tx, ty = -math.sin(ang), math.cos(ang)
        a2 = T(cu-tx*0.42, cv-ty*0.42); b2 = T(cu+tx*0.42, cv+ty*0.42)
        centre(TU, TV)
        B.gothic(a2, b2, 0.5, 0.78, 9.05, 11.05)
        for hh in (9.45, 9.85, 10.25):
            B.poly(a2, b2, 0.5, 0.62, [(-.5, hh), (.5, hh), (.5, hh+0.13), (-.5, hh+0.13)], "trim", 0.11)
    # octagonal steeple, gablets at base, gold cross (trim)
    g.cylinder("roof", [p[0], 11.62, -p[1]], 2.18, 5.55, segments=8, radius_top=0.14)
    for k in range(4):
        ang = k*math.pi/2
        cu, cv = TU+1.95*math.cos(ang), TV+1.95*math.sin(ang)
        tx, ty = -math.sin(ang), math.cos(ang)
        a2 = T(cu-tx*0.5, cv-ty*0.5); b2 = T(cu+tx*0.5, cv+ty*0.5)
        centre(TU, TV)
        B.poly(a2, b2, 0.5, 0.9, [(-.5, 11.62), (.5, 11.62), (0, 12.85)], "trim", 0.10)
        B.gothic(a2, b2, 0.5, 0.42, 11.75, 12.45)
    box("trim", TU, TV, 17.55, 0.09, 0.85, 0.09)
    box("trim", TU, TV, 17.68, 0.52, 0.09, 0.09)
    # ---- 1905 rear addition east, lower, hip roof, octagonal bay ----
    walls(10, 19.5, -4.8, 4.8, 3.7, "wall")
    centre(14.75, 0)
    for a, bb in [S(10, -4.8, 19.5, -4.8), S(19.5, -4.8, 19.5, 4.8), S(19.5, 4.8, 10, 4.8)]:
        B.strip(a, bb, 0, 0.9, "roof", 0.09); B.strip(a, bb, 0.9, 1.06, "trim", 0.13)
    # hip roof (rotated frustum)
    stages = [(3.7, -0.4), (5.9, 2.6)]
    for (h0, i0), (h1, i1) in zip(stages, stages[1:]):
        aa = [(10+i0, -4.8+i0), (19.5-i0, -4.8+i0), (19.5-i0, 4.8-i0), (10+i0, 4.8-i0)]
        cc = [(10+i1, -4.8+i1), (19.5-i1, -4.8+i1), (19.5-i1, 4.8-i1), (10+i1, 4.8-i1)]
        for k in range(4):
            B.roof_quad("roof", (T(*aa[k]), h0), (T(*aa[(k+1) % 4]), h0),
                        (T(*cc[(k+1) % 4]), h1), (T(*cc[k]), h1))
    box("roof", 14.75, 0, 5.86, 4.3, 0.14, 4.4)
    # octagonal bay spanning west side of addition (south face in photos pp.1,9)
    p = T(13.2, -4.8); g.cylinder("wall", [p[0], 0, -p[1]], 1.9, 3.7, segments=8)
    g.cylinder("roof", [p[0], 3.7, -p[1]], 2.05, 1.35, segments=8, radius_top=0.3)
    centre(13.2, 0); a, bb = S(11.6, -6.55, 14.8, -6.55)
    for du in (-0.75, 0.75):
        B.gothic(a, bb, (du+1.6)/3.2, 0.8, 1.55, 3.25)
    # addition south windows + secondary entrance, dormers in hip eave
    centre(14.75, 0); a, bb = S(10, -4.8, 19.5, -4.8)
    for u in (16.2, 18.3):
        B.gothic(a, bb, (u-10)/9.5, 0.9, 1.55, 3.3)
    B.door(a, bb, (15.0-10)/9.5, w=1.45, h0=0.35, h1=2.45, double=True, transom=False)
    B.gothic(a, bb, (15.0-10)/9.5, 1.45, 2.55, 3.45)  # Gothic transom
    B.steps(a, bb, (15.0-10)/9.5, w=2.0, top=0.35, n=2)
    for u in (12.2, 15.0, 17.8):  # eave dormers (gablets in roof slope)
        box("wall", u, -4.35, 4.25, 0.95, 1.15, 0.95)
        centre(14.75, 0); a, bb = S(u-0.48, -4.85, u+0.48, -4.85)
        B.gothic(a, bb, 0.5, 0.58, 3.85, 4.75)
        g.triangle("wall", P(T(u-0.6, -4.9), 4.82), P(T(u+0.6, -4.9), 4.82), P(T(u, -4.9), 5.35))
    centre(14.75, 0); a, bb = S(19.5, 4.8, 10, 4.8)
    for u in (12.5, 15.5, 18.0):
        B.gothic(a, bb, (19.5-u)/9.5, 0.9, 1.55, 3.3)
    centre(14.75, 0); a, bb = S(19.5, -4.8, 19.5, 4.8)
    for v in (-2.4, 2.4):
        B.gothic(a, bb, (v+4.8)/9.6, 0.9, 1.55, 3.3)
    # chimney on nave roof (p.3)
    box("wall", 5.5, 2.2, 8.6, 0.72, 2.4, 0.72)
    box("trim", 5.5, 2.2, 9.82, 0.9, 0.18, 0.9)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Methodist Episcopal Church of Anaconda", GERS, B,
        [0.56, 0.30, 0.24, 1], [0.24, 0.23, 0.22, 1], [0.20, 0.28, 0.36, 1],
        4.6, 17.98,
        "Manual bespoke S7+Photos pp.1,3,5,7,9: cruciform red-brick Gothic, intersecting gables, buttresses, big circular+tripartite windows, SW square tower/octagonal belfry/steeple+cross, NW octagonal bay, 1905 hip-roof rear wing. FOOTPRINT MISMATCH ML 12.5x5.8m partial; evidence scale centred, eave4.6/ridge8.8/steeple17.6 (twice building). No generator/photo textures.",
        texture="brick")
