#!/usr/bin/env python3
"""MANUAL bespoke: Goff House (88001283), Hamilton, 1910.
Read nomination text + Photos p.1 (caption p.2, view west).
Evidence: 2-story wood frame, steep 12/12 cross-gable plan, full-width
front porch; tall narrow double-hung windows w/ trim + cornice moulding;
concrete block foundation, moderate wood water table; narrow 3in clapboard,
vertical corner trim; frieze below horizontal box soffit, moulded fascia,
eave returns; porch Doric columns, square-spindle railing; wood shingles;
carved relief front door + narrow transom; front fixed plate glass +
multi-pane transom; south 2-story angle (half-hexagonal) bay w/ balustrade
above; gable ends imbricated shingle above 2nd-floor windows; diamond
attic lite; metal wood-stove chimney; stained glass in one sash; rear
full-width porch originally open, now infilled, concrete stoop, short
double-hung multi-pane windows; transitional Queen Anne/Colonial Revival,
Doric columns/dentilated hoods/eave returns + shingle gables/bay/stained
glass. Outbuilding 115-1/2 at back of lot NOT modelled (separate).
Photo p.1 (camera SE looking west): east front gable dominant, paired
2nd windows, diamond attic lite, full porch on round columns w/ railing,
south angle bay left w/ cross gable, chimney left of ridge, white clapboard.
FOOTPRINT: OSM polygon 17.3x9.5m rotated ~5deg, includes front porch +
rear infilled porch; model in rotated local frame (u=east/front, v=north)
rooted in it: main u-5.5..5.0 v-3.9..3.9, porch to u7.4, rear porch to
u-8.1. Heights: 12/12 pitch on 7.8m width => eave 5.5m, ridge 9.4m;
Overture height 5.38m read as eave (manifest total 7.47 too low for
12/12, flagged).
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
 {'gersId':'816176c8-8c92-464d-b4cf-70f9fb24ba5b','version':2,
  'outline':[[-114.162136,46.2474242],[-114.1621921,46.2474211],[-114.1621844,46.2473545],[-114.161967,46.2473666],[-114.1619756,46.2474408],[-114.1621369,46.2474319],[-114.162136,46.2474242]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001283", "816176c8-8c92-464d-b4cf-70f9fb24ba5b"
ANG = math.radians(4.8); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 5.5, 9.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0, 0)
    U0, U1, V0, V1 = -5.5, 5.0, -3.9, 3.9
    faces = {"front": S(U1, V0, U1, V1), "south": S(U1, V0, U0, V0),
             "rear": S(U0, V1, U0, V0), "north": S(U0, V1, U1, V1)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.07)       # concrete block foundation
        B.strip(seg[0], seg[1], 0.5, 0.72, "trim", 0.10)    # water table
        B.strip(seg[0], seg[1], 5.12, 5.42, "trim", 0.09)   # frieze / box soffit
    for u, v in [(U0, V0), (U0, V1), (U1, V0), (U1, V1)]:   # corner trim
        p = T(u, v); g.box("trim", [p[0], EAVE / 2, -p[1]], [0.2, EAVE, 0.2],
                           yaw=math.atan2(-EU[1], EU[0]))
    # main roof: ridge along u, steep; eave returns at front
    # roof planes (u,v,h)
    g.quad("roof", P(T(U0 - .35, V0 - .45), EAVE), P(T(U1 + .45, V0 - .45), EAVE),
           P(T(U1 + .45, 0), RIDGE), P(T(U0 - .35, 0), RIDGE), u=5, v=2)
    g.quad("roof", P(T(U1 + .45, V1 + .45), EAVE), P(T(U0 - .35, V1 + .45), EAVE),
           P(T(U0 - .35, 0), RIDGE), P(T(U1 + .45, 0), RIDGE), u=5, v=2)
    # front + rear gable triangles: imbricated shingle (roof mat) upper, wall lower band
    for u, sgn in [(U1, 1), (U0, -1)]:
        g.triangle("roof", P(T(u, V0), EAVE), P(T(u, V1), EAVE), P(T(u, 0), RIDGE))
        seg = S(u, V0, u, V1) if sgn > 0 else S(u, V1, u, V0)
        B.strip(seg[0], seg[1], EAVE - 0.35, EAVE + 0.02, "trim", 0.06)
    # south cross-gable over angle bay: ridge along v at u=0.7
    g.quad("roof", P(T(-0.95, V0 - 1.05), EAVE), P(T(-0.95, 0.2), EAVE),
           P(T(0.7, 0.2), RIDGE - 1.15), P(T(0.7, V0 - 1.05), RIDGE - 1.15), u=3, v=2)
    g.quad("roof", P(T(2.35, 0.2), EAVE), P(T(2.35, V0 - 1.05), EAVE),
           P(T(0.7, V0 - 1.05), RIDGE - 1.15), P(T(0.7, 0.2), RIDGE - 1.15), u=3, v=2)
    g.triangle("roof", P(T(-0.95, V0 - 0.95), EAVE), P(T(2.35, V0 - 0.95), EAVE),
               P(T(0.7, V0 - 0.95), RIDGE - 1.15))
    # north cross-gable (smaller, inferred from cross-gable plan)
    g.quad("roof", P(T(2.6, -0.4), EAVE), P(T(2.6, V1 + .45), EAVE),
           P(T(0.7, V1 + .45), RIDGE - 1.1), P(T(0.7, -0.4), RIDGE - 1.1), u=2, v=2)
    g.quad("roof", P(T(-1.2, V1 + .45), EAVE), P(T(-1.2, -0.4), EAVE),
           P(T(0.7, -0.4), RIDGE - 1.1), P(T(0.7, V1 + .45), RIDGE - 1.1), u=2, v=2)
    g.triangle("roof", P(T(-0.9, V1), EAVE), P(T(2.3, V1), EAVE), P(T(0.7, V1), RIDGE - 1.1))
    # --- south 2-story half-hexagonal angle bay + balustrade ---
    bay = [(-0.9, V0), (-0.15, V0 - 1.05), (1.55, V0 - 1.05), (2.3, V0)]
    B.c = T(0.7, -2.0)
    for i in range(3):
        a, bb = T(*bay[i]), T(*bay[i + 1])
        B.wall(a, bb, EAVE - 0.15)
        B.strip(a, bb, 0, 0.5, "trim", 0.07)
        B.strip(a, bb, 2.95, 3.12, "trim", 0.08)
        B.rect(a, bb, 0.5, 0.85, 1.15, 2.75, mullions=0)
        B.rect(a, bb, 0.5, 0.85, 3.55, 5.05, mullions=0)
    B.c = (0, 0)
    # balustrade rail across bay top front
    for i in range(9):
        p = T(-0.05 + i * 0.2, V0 - 1.12)
        g.box("trim", [p[0], EAVE + 0.25, -p[1]], [0.07, 0.55, 0.07])
    p = T(0.7, V0 - 1.12)
    g.box("trim", [p[0], EAVE + 0.55, -p[1]], [1.85, 0.09, 0.12], yaw=math.atan2(-EU[1], EU[0]))
    # --- front facade (east): door, plate window, paired upper, diamond ---
    f = faces["front"]
    B.door(f[0], f[1], 0.30, w=1.05, h0=0.55, h1=2.75, transom=True)
    B.rect(f[0], f[1], 0.68, 1.7, 1.05, 2.75, mullions=1)          # plate glass
    B.rect(f[0], f[1], 0.68, 1.7, 2.82, 3.2, mat="accent", trim=False, mullions=3)  # multi-pane transom
    for t in (0.42, 0.58):
        B.rect(f[0], f[1], t, 0.85, 3.75, 5.35, mullions=0)        # paired upper
        B.rect(f[0], f[1], t, 1.0, 5.35, 5.52, mat="trim", trim=False, mullions=0)  # dentilated hood
    B.poly(f[0], f[1], 0.5, 0.62, [(0, 6.25), (0.5, 6.75), (0, 7.25), (-0.5, 6.75)], "accent", 0.09)  # diamond lite
    B.poly(f[0], f[1], 0.5, 0.8, [(0, 6.15), (0.5, 6.75), (0, 7.35), (-0.5, 6.75)], "trim", 0.06)
    # side windows tall narrow
    s, n = faces["south"], faces["north"]
    for t in (0.18, 0.82):   # south, clear of bay (bay centre t~0.41)
        B.rect(s[0], s[1], t, 0.85, 1.15, 2.8, mullions=0)
        B.rect(s[0], s[1], t, 0.85, 3.7, 5.3, mullions=0)
    for t in (0.2, 0.5, 0.8):
        B.rect(n[0], n[1], t, 0.85, 1.15, 2.8, mullions=0)
        B.rect(n[0], n[1], t, 0.85, 3.7, 5.3, mullions=0)
    r = faces["rear"]
    for t in (0.3, 0.7):
        B.rect(r[0], r[1], t, 0.85, 3.7, 5.3, mullions=0)
    # --- full-width front porch: deck, Doric columns, spindle railing, hip roof ---
    def lbox(u0, u1, v0, v1, h0, h1, mat="trim"):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0],
              yaw=math.atan2(-EU[1], EU[0]))
    lbox(U1, 7.4, V0, V1, 0, 0.55)                       # porch deck/foundation
    for v in (V0 + 0.25, -1.3, 1.3, V1 - 0.25):
        p = T(7.15, v); B.column(p[0], p[1], 0.55, 3.25, r=0.14)
    # railing: top rail + spindles front (gap at door v~-1.56) and sides
    lbox(7.08, 7.22, -0.6, V1 - 0.1, 1.32, 1.45); lbox(7.08, 7.22, V0 + 0.1, -2.5, 1.32, 1.45)
    for i in range(26):
        v = V0 + 0.3 + i * 0.29
        if -2.5 < v < -0.6: continue
        p = T(7.15, v); g.box("trim", [p[0], 0.95, -p[1]], [0.06, 0.8, 0.06])
    for v in (V0 + 0.12, V1 - 0.12):
        lbox(U1, 7.2, v - 0.06, v + 0.06, 1.32, 1.45)
    # porch hip roof
    g.quad("roof", P(T(U1 - .1, V0 - .35), 3.62), P(T(7.65, V0 - .35), 3.62),
           P(T(6.6, 0), 4.15), P(T(U1 - .1, 0), 4.15), u=3, v=1)
    g.quad("roof", P(T(7.65, V1 + .35), 3.62), P(T(U1 - .1, V1 + .35), 3.62),
           P(T(U1 - .1, 0), 4.15), P(T(6.6, 0), 4.15), u=3, v=1)
    g.triangle("roof", P(T(7.65, V0 - .35), 3.62), P(T(7.65, V1 + .35), 3.62), P(T(6.6, 0), 4.15))
    lbox(U1, 7.55, V0 - 0.3, V1 + 0.3, 3.25, 3.45, mat="trim")  # porch entablature/frieze
    B.steps(f[0], f[1], 0.30, w=1.6, top=0.55, n=3)  # approx at front wall line
    # --- rear infilled porch (west) ---
    B.c = T(-6.8, 0)
    for seg in [S(-8.1, -3.5, -8.1, 3.5), S(-5.5, -3.5, -8.1, -3.5), S(-8.1, 3.5, -5.5, 3.5)]:
        B.wall(seg[0], seg[1], 3.15)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.06)
    g.quad("roof", P(T(-8.35, -3.75), 3.15), P(T(-5.4, -3.75), 3.85),
           P(T(-5.4, 3.75), 3.85), P(T(-8.35, 3.75), 3.15), u=2, v=3)
    rw = S(-8.1, -3.5, -8.1, 3.5)
    B.door(rw[0], rw[1], 0.5, w=1.0, h0=0.45, h1=2.5, transom=False)
    for t in (0.18, 0.82):
        B.rect(rw[0], rw[1], t, 0.9, 1.3, 2.5, mullions=2)
    B.c = (0, 0)
    # metal wood-stove chimney near north slope (photo left of ridge)
    p = T(-2.6, 1.1); g.cylinder("accent", [p[0], 7.6, -p[1]], 0.16, 2.1, segments=10)
    g.cone("accent", [p[0], 9.7, -p[1]], 0.3, 0.3, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Goff House", GERS, B,
        [0.92, 0.90, 0.84, 1], [0.36, 0.33, 0.30, 1], [0.18, 0.22, 0.27, 1],
        EAVE, 10.0,
        "Manual bespoke from nomination text + Photos p.1 viewed. White narrow clapboard, steep 12/12 cross-gable (eave 5.5m from Overture 5.38, ridge 9.4m; manifest total 7.47 rejected), imbricated gable shingles, diamond attic lite, full-width Doric porch, south half-hex angle bay + balustrade, rear infilled porch, stove chimney. Footprint incl porches, rotated frame. No generator, no photo textures.",
        texture="clapboard")
