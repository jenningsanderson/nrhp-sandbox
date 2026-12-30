#!/usr/bin/env python3
"""MANUAL bespoke model: Johnson--Lee House, Kalispell (94000894).

Read nomination Section 7 (.cache-nrhp-text/94000894.txt) and viewed
Photos PDF pp.1,3,5,7,9 + captions pp.2,4,6,8,10 (cache-first, no NPS
fetch). NOT the generic generator; no photo textures.
Evidence: "one-story wood frame residence with Craftsman-style details
including the wide bracket-supported eaves, the full-width hipped front
porch supported by groups of four columns on piers sided with wood
shingles, and the gabled dormers on the north and south"; composition
shingle roof, "narrow-reveal clapboard" walls, "wood shingles in the
gable ends and the dormers and below the first-floor window sills",
1-over-1 double-hung windows, full concrete basement, diamond-shaped
entry window (photo p.1 on north side wall near front). Captions: p.1
as from NW (front + north side), p.3 as from NE (rear gable + shed
porch), p.5 as from SW (south side + dormer), p.7 as from SE (south
side + rear screened porch), p.9 rear garage. Front faces west to
2nd Ave. W. N.; steep front gable with attic window + knee brackets
(p.1), two brick chimneys, porch steps center, door left of steps,
front window right.
Footprint: Overture GERS 8b75098f-531a-4086-bafc-ba6617279828 (OSM
w879107489), 8.82 x 10.23 m rectangle. Interpreted as front-porch strip
(west 2.1 m) + house body; rear shed/screened porch (photos pp.3,7)
projects ~1.4 m east beyond the footprint - FLAGGED. Contributing rear
garage (text + photo p.9) is a separate footprint not in the manifest
match and is NOT modeled (no rooted location) - FLAGGED gap.
Local frame: u = metres east from west (front) edge, w = metres north
from south wall. Heights: eave 3.55 m, ridge 6.42 m = Overture total
height (photo steep-gable ratio agrees); manifest eave 4.71 m is an ML
mean, superseded. Palette from B/W photos labeled inference: light
clapboard, dark composition roof/shingle gables, cream trim.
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
 {'gersId':'8b75098f-531a-4086-bafc-ba6617279828','version':2,
  'outline':[[-114.3194573,48.2058918],[-114.3194235,48.2058021],[-114.3193082,48.2058214],[-114.319342,48.2059111],[-114.3194573,48.2058918]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000894", "8b75098f-531a-4086-bafc-ba6617279828"
EAVE, RIDGE, PORCH_EAVE = 3.55, 6.42, 3.0
D, W, BODY = 8.82, 10.23, 2.1  # depth east, width north, body starts u=BODY

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            if (mid[0] - self.ref[0]) * n[0] + (mid[1] - self.ref[1]) * n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); g = B.g
    o = pts[1]  # SW corner
    ux, uy = pts[2][0] - o[0], pts[2][1] - o[1]
    L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    wx, wy = -uy, ux
    if (pts[0][0] - o[0]) * wx + (pts[0][1] - o[1]) * wy < 0:
        wx, wy = -wx, -wy
    def F(u, w): return [o[0] + ux * u + wx * w, o[1] + uy * u + wy * w]
    C = F(D / 2, W / 2)
    def face(a, b, ref=None):
        B.ref = ref or C; return F(*a), F(*b)
    def rect_walls(u0, u1, w0, w1, h, mat="wall", h0=0.0):
        B.ref = F((u0 + u1) / 2, (w0 + w1) / 2)
        for a, b in [((u0, w0), (u1, w0)), ((u1, w0), (u1, w1)),
                     ((u1, w1), (u0, w1)), ((u0, w1), (u0, w0))]:
            B.wall(F(*a), F(*b), h, mat, h0, 0.0)
        B.ref = None
    def beam(u0, w0, u1, w1, h0, h1, mat="trim", thick=0.12):
        a, b = F(u0, w0), F(u1, w1)
        yaw = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        g.box(mat, [(a[0] + b[0]) / 2, (h0 + h1) / 2, -(a[1] + b[1]) / 2],
              [math.hypot(b[0] - a[0], b[1] - a[1]), h1 - h0, thick], yaw=yaw)
    def post(u, w, h0, h1, s=0.13, mat="trim"):
        p = F(u, w); g.box(mat, [p[0], (h0 + h1) / 2, -p[1]], [s, h1 - h0, s])

    # house body (east of porch strip) + concrete basement band
    rect_walls(BODY, D, 0, W, 0.55, "trim")
    rect_walls(BODY, D, 0, W, EAVE, "wall", 0.55)
    # main steep gable, ridge east-west at w=W/2, wide bracketed eaves
    for sgn, w_eave in [(0, -0.5), (1, W + 0.5)]:
        B.roof_quad("roof", (F(BODY - 0.35, w_eave), EAVE - 0.12),
                    (F(D + 0.35, w_eave), EAVE - 0.12),
                    (F(D + 0.35, W / 2), RIDGE), (F(BODY - 0.35, W / 2), RIDGE))
    for u in (BODY, D):  # shingle gable ends (roof material)
        g.triangle("roof", P(F(u, 0), EAVE), P(F(u, W), EAVE), P(F(u, W / 2), RIDGE))
    beam(BODY - 0.35, W / 2, D + 0.35, W / 2, RIDGE - 0.06, RIDGE + 0.05, "roof", 0.22)
    # knee brackets under front gable + side eaves
    for w in (0.55, W - 0.55):  # corner knee brackets under front gable eave
        beam(BODY - 0.5, w, BODY + 0.05, w, EAVE + 0.28, EAVE + 0.42, "trim", 0.13)
        post(BODY - 0.05, w, EAVE - 0.35, EAVE + 0.35, 0.13)
    for u in (3.2, 5.4, 7.6):
        for w in (-0.35, W + 0.35):
            post(u, w * 0.96, EAVE - 0.85, EAVE - 0.15, 0.13)

    # front (west body wall u=BODY): door left of steps, window right, attic
    Fr = face((BODY, W), (BODY, 0)); B.ref = C
    B.door(*Fr, (W - 4.45) / W, w=1.0, h0=0.75, h1=2.85, transom=True)
    B.rect(*Fr, (W - 7.2) / W, 1.5, 1.15, 2.75, mullions=1)
    B.rect(*Fr, 0.5, 0.85, 4.35, 5.75)  # attic window in gable (photo p.1)
    B.ref = None
    # north side: diamond window near front + two 1-over-1 (photo p.1)
    N = face((D, W), (BODY, W)); B.ref = C
    def nt(u): return (D - u) / (D - BODY)
    B.poly(*N, nt(3.15), 0.85, [(0, 1.55), (0.5, 2.15), (0, 2.75), (-0.5, 2.15)], "trim", 0.06)
    B.poly(*N, nt(3.15), 0.68, [(0, 1.66), (0.5, 2.15), (0, 2.64), (-0.5, 2.15)], "accent", 0.09)
    for u in (5.3, 7.5):
        B.rect(*N, nt(u), 0.9, 1.15, 2.8)
        B.poly(*N, nt(u), 1.05, [(-.5, 0.62), (.5, 0.62), (.5, 1.05), (-.5, 1.05)], "roof", 0.05)
    B.rect(*N, nt(6.4), 0.8, 0.12, 0.48)  # basement window
    B.ref = None
    # south side: single, single, pair (photo p.5) + shingle sill panels
    S = face((BODY, 0), (D, 0)); B.ref = C
    def st(u): return (u - BODY) / (D - BODY)
    for u, wd in [(3.5, 0.9), (5.1, 0.9), (7.3, 1.6)]:
        B.rect(*S, st(u), wd, 1.15, 2.8, mullions=1 if wd > 1.2 else 0)
        B.poly(*S, st(u), wd + 0.15, [(-.5, 0.62), (.5, 0.62), (.5, 1.05), (-.5, 1.05)], "roof", 0.05)
    B.rect(*S, st(6.2), 0.8, 0.12, 0.48)
    B.ref = None
    # rear (east): attic window + ground window
    R = face((D, 0), (D, W)); B.ref = C
    B.rect(*R, 0.5, 0.85, 4.35, 5.75)
    B.rect(*R, 7.6 / W, 0.9, 1.15, 2.8)
    B.ref = None

    # gabled dormers north + south (text), shingle cheeks, 1-over-1 window
    for side in (0, 1):  # 0 south, 1 north
        w_face = -0.18 if side == 0 else W + 0.18
        w_back = 2.1 if side == 0 else W - 2.1
        u0, u1 = 4.85, 6.55
        # cheeks
        for u in (u0, u1):
            g.quad("roof", P(F(u, w_face), 3.35), P(F(u, w_back), 4.55),
                   P(F(u, w_back), 5.35), P(F(u, w_face), 4.95))
        # face + window
        B.ref = F(5.7, W / 2)
        a, b = (F(u0, w_face), F(u1, w_face)) if side == 0 else (F(u1, w_face), F(u0, w_face))
        B.wall(a, b, 4.95, "roof", 3.35, 0.0)
        B.rect(a, b, 0.5, 0.8, 3.75, 4.8)
        g.triangle("roof", P(F(u0, w_face), 4.95), P(F(u1, w_face), 4.95),
                   P(F(5.7, w_face), 5.55))
        B.ref = None
        # dormer gable roof slopes
        for u in (u0 - 0.18, u1 + 0.18):
            B.roof_quad("roof", (F(u, w_face - 0.15 if side == 0 else w_face + 0.15), 4.95),
                        (F(u, w_back), 5.15), (F(5.7, w_back), 5.75),
                        (F(5.7, w_face - 0.15 if side == 0 else w_face + 0.15), 5.55))
    # two brick chimneys on ridge (photo p.1)
    for u in (3.9, 6.7):
        p = F(u, W / 2)
        g.box("roof", [p[0], (5.6 + 7.15) / 2, -p[1]], [0.62, 1.55, 0.62])  # brick, roof palette
        g.box("trim", [p[0], 7.12, -p[1]], [0.78, 0.14, 0.78])

    # full-width hipped front porch in west strip
    rect_walls(0.15, BODY, 0.15, W - 0.15, 0.55, "trim")  # porch deck/foundation
    # hipped porch roof: eave rectangle -> ridge segment against body
    eave_pts = [( -0.3, -0.35), (-0.3, W + 0.35)]
    B.roof_quad("roof", (F(-0.3, -0.35), PORCH_EAVE), (F(-0.3, W + 0.35), PORCH_EAVE),
                (F(BODY + 0.1, W - 1.5), 3.85), (F(BODY + 0.1, 1.5), 3.85))
    for w_e, w_r in [(-0.35, 1.5), (W + 0.35, W - 1.5)]:  # hip ends
        g.triangle("roof", P(F(-0.3, w_e), PORCH_EAVE), P(F(BODY + 0.1, w_e + (0.5 if w_e < 0 else -0.5)), PORCH_EAVE + 0.25),
                   P(F(BODY + 0.1, w_r), 3.85))
        B.roof_quad("roof", (F(-0.3, w_e), PORCH_EAVE),
                    (F(BODY + 0.1, w_e + (0.5 if w_e < 0 else -0.5)), PORCH_EAVE + 0.25),
                    (F(BODY + 0.1, w_r), 3.85), (F(BODY + 0.1, w_r), 3.85))
    beam(-0.3, -0.35, -0.3, W + 0.35, PORCH_EAVE - 0.22, PORCH_EAVE, "trim", 0.16)
    # shingle piers + groups of four columns + railing, steps center
    pier_w = [0.75, 3.75, 6.5, 9.5]
    for w in pier_w:
        p = F(0.35, w)
        g.box("roof", [p[0], 0.85, -p[1]], [0.72, 1.15, 0.72])  # shingle pier
        g.box("trim", [p[0], 1.47, -p[1]], [0.85, 0.12, 0.85])
        for du, dw in [(-0.17, -0.17), (-0.17, 0.17), (0.17, -0.17), (0.17, 0.17)]:
            post(0.35 + du, w + dw, 1.53, PORCH_EAVE - 0.2, 0.11)
    for w0, w1 in [(0.75, 3.75), (6.5, 9.5)]:  # railing bays (steps between)
        beam(0.35, w0 + 0.4, 0.35, w1 - 0.4, 1.32, 1.42, "accent", 0.08)
        beam(0.35, w0 + 0.4, 0.35, w1 - 0.4, 0.62, 0.7, "accent", 0.08)
        for i in range(9):
            post(0.35, w0 + 0.55 + i * (w1 - w0 - 1.1) / 8, 0.62, 1.36, 0.055, "accent")
    for i in range(4):  # center steps down westward
        beam(-0.15 - i * 0.34, 4.35, -0.15 - i * 0.34, 5.9,
             0.12, 0.62 - i * 0.15, "trim", 0.36)
    # rear shed/screened porch projecting east (photos pp.3,7) - beyond footprint
    rect_walls(D, D + 1.45, 1.2, 4.6, 0.5, "trim")
    B.ref = F(D + 0.7, 2.9)
    for a, b in [((D + 1.45, 1.2), (D + 1.45, 4.6)), ((D + 1.45, 4.6), (D, 4.6)),
                 ((D, 1.2), (D + 1.45, 1.2))]:
        B.wall(F(*a), F(*b), 2.55, "wall", 0.5, 0.0)
    B.ref = F(D + 0.7, 2.9)
    B.rect(F(D + 1.45, 1.2), F(D + 1.45, 4.6), 0.32, 1.15, 0.95, 2.35, mullions=1)
    B.door(F(D + 1.45, 1.2), F(D + 1.45, 4.6), 0.78, w=0.9, h0=0.55, h1=2.45, transom=False)
    B.rect(F(D, 4.6), F(D + 1.45, 4.6), 0.5, 1.1, 0.95, 2.35, mullions=1)
    B.ref = None
    B.roof_quad("roof", (F(D - 0.1, 0.95), 3.15), (F(D - 0.1, 4.85), 3.15),
                (F(D + 1.7, 4.85), 2.62), (F(D + 1.7, 0.95), 2.62))
    return B

def main():
    B = build()
    result = write_model(REF, "Johnson--Lee House", GERS, B,
        wall=[0.79, 0.75, 0.67, 1], roof=[0.34, 0.31, 0.28, 1],
        accent=[0.20, 0.24, 0.22, 1], eave=EAVE, total=7.19,
        note="Manual model from nomination Section 7 + Photos pp.1,3,5,7,9; front west, full-width hipped porch in footprint west strip, gabled dormers N+S, diamond window north; ridge 6.42m Overture total, chimneys 7.19m; rear shed porch projects beyond footprint (flagged), rear garage not modeled (separate footprint).",
        texture="clapboard")
    print(result)

if __name__ == "__main__":
    main()
