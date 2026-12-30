#!/usr/bin/env python3
"""MANUAL bespoke: Miles City Waterworks Building and Pumping Plant Park
(79003723), 1911. Read nomination text S7 + Photos pp.1,3,5,7 (interior p.3,
park/context p.5). Evidence: approx 54x35 ft rectangle, main floor + attic +
concrete filter-basin lower level; red brick/reinforced concrete; hip roof,
asbestos shingles, tile hip/ridge rolls; approached in front by 17 steps,
10 ft rise, heavy iron railing; central 4x8 ft oak door, 32x60 in glass
insert, flanked by 5.5x3 ft 8-pane sash, two identical windows either side;
each side three similar windows; back two windows equidistant from central
back door; two dormers, one over front entrance, one over back door;
masonry sills/trim, extruded brick flanking windows, diagonal brick with
masonry trim over openings, decorative eave braces. Additions: lean-to
porch across ~1/3 of back, rock enclosure attached to remainder of back,
similar rock structure in front of and below building (photo p.1 right,
p.7 left foreground: rubble-stone, single plain door).
Photo p.1: straight-on front, very wide overhanging eaves, low hip, shed
dormer centred, stone base/retaining, stair centre. P.7: oblique front +
side (3 side windows), rock enclosure front.
FOOTPRINT: Overture polygon is a rotated rectangle 17.5 x 12.4 m vs text
16.5 x 10.7 m -- used as-is (rooted), flagged minor oversize; front = long
SE edge (park/circular drive), rear = NW edge (river). Stair and rock
additions project outside footprint as in photos, flagged.
HEIGHTS: Overture area-default 5.0 m rejected: raised main floor (10 ft
stair rise in text, modelled 2.4 m exposed lower level), eave 6.3 m,
hip ridge 8.35 m by photo proportion. Flagged estimate.
Local frame: u along front SW->NE, v inward NW, origin front SW corner.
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
 {'gersId':'6856713d-5838-496b-ab6d-bb81f55fbe12','version':1,
  'outline':[[-105.8692385,46.4058076],[-105.8693686,46.4058734],[-105.869521,46.4057557],[-105.8693909,46.40568],[-105.8692385,46.4058076]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "79003723", "6856713d-5838-496b-ab6d-bb81f55fbe12"
EAVE, TOTAL, FLOOR = 6.15, 8.35, 2.4

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # pts: [NE, N, SW, S]; front edge S->NE, rear N<-SW... derive frame
    D, A = pts[3], pts[0]                      # front SW, front NE
    L = math.hypot(A[0]-D[0], A[1]-D[1])
    EU = ((A[0]-D[0])/L, (A[1]-D[1])/L)
    EV = (-EU[1], EU[0])                       # inward NW
    W = L
    # depth from rear SW corner pts[2]
    DEP = (pts[2][0]-D[0])*EV[0] + (pts[2][1]-D[1])*EV[1]
    def T(u, v): return [D[0]+u*EU[0]+v*EV[0], D[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    faces = {"front": S(0, 0, W, 0), "ne": S(W, 0, W, DEP),
             "rear": S(W, DEP, 0, DEP), "sw": S(0, DEP, 0, 0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, FLOOR-0.15, "trim", 0.05)   # concrete lower level
        B.strip(seg[0], seg[1], FLOOR-0.15, FLOOR+0.05, "trim", 0.10)  # water table
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.12)  # eave frieze
    # --- low hip roof, wide overhang (photo p.1) ---
    ov = 1.15
    c = [T(-ov, -ov), T(W+ov, -ov), T(W+ov, DEP+ov), T(-ov, DEP+ov)]
    r0, r1 = T(W*0.28, DEP/2), T(W*0.72, DEP/2)
    B.roof_quad("roof", (c[0], EAVE), (c[1], EAVE), (r1, TOTAL), (r0, TOTAL))
    B.roof_quad("roof", (c[2], EAVE), (c[3], EAVE), (r0, TOTAL), (r1, TOTAL))
    g.triangle("roof", P(c[1], EAVE), P(c[2], EAVE), P(r1, TOTAL))
    g.triangle("roof", P(c[3], EAVE), P(c[0], EAVE), P(r0, TOTAL))
    # tile ridge roll
    yaw = math.atan2(-EU[1], EU[0]); rc = T(W/2, DEP/2)
    g.box("trim", [rc[0], TOTAL+0.05, -rc[1]], [W*0.44, 0.16, 0.30], yaw=yaw)
    # decorative eave braces (corbels) under front/rear eaves
    for name in ("front", "rear"):
        seg = faces[name]
        for i in range(13):
            B.rect(seg[0], seg[1], (i+0.5)/13, 0.16, EAVE-0.75, EAVE-0.28,
                   mat="trim", trim=False, mullions=0)
    # --- shed dormers front + rear, centred over doors ---
    def dormer(front=True):
        v0, v1 = (0.9, 3.4) if front else (DEP-3.4, DEP-0.9)
        u0, u1 = W/2-1.85, W/2+1.85
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1),
                    S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], 7.85, "wall", 6.35, 0)
        a, bb, cc, d = T(u0-0.35, v0-0.45 if front else v0), T(u1+0.35, v0-0.45 if front else v0), \
                       T(u1+0.35, v1+0.2 if front else v1+0.45), T(u0-0.35, v1+0.2 if front else v1+0.45)
        # shed roof slab sloping down toward eave
        hf, hb = (8.05, 8.32) if front else (8.32, 8.05)
        g.quad("roof", P(a, hf), P(bb, hf), P(cc, hb), P(d, hb), u=2, v=1)
        B.strip(S(u0-0.35, v0-0.45, u1+0.35, v0-0.45)[0], S(u0-0.35, v0-0.45, u1+0.35, v0-0.45)[1], hf-0.16, hf, "trim", 0) if front else None
        seg = S(u0, v0, u1, v0) if front else S(u1, v1, u0, v1)
        B.rect(seg[0], seg[1], 0.5, 2.2, 6.70, 7.65, mullions=3)
    dormer(True); dormer(False)
    # --- fenestration: 8-pane sash, masonry lintel + diagonal-brick hint ---
    def sash(seg, t, w=0.95):
        B.rect(seg[0], seg[1], t, w, FLOOR+0.70, FLOOR+2.62, mullions=1)
        for k in (1, 2, 3):  # extra horizontal rails -> 2x4 = 8 panes
            h = FLOOR+0.85 + k*(1.70/4)
            B.poly(seg[0], seg[1], t, w, [(-.5, h-.03), (.5, h-.03), (.5, h+.03), (-.5, h+.03)], "trim", 0.09)
        # diagonal brick / masonry lintel band + centre keystone block
        B.poly(seg[0], seg[1], t, w+0.55, [(-.5, FLOOR+2.68), (.5, FLOOR+2.68),
                                           (.5, FLOOR+3.02), (-.5, FLOOR+3.02)], "trim", 0.08)
        B.poly(seg[0], seg[1], t, 0.24, [(-.5, FLOOR+2.62), (.5, FLOOR+2.62),
                                         (.5, FLOOR+3.10), (-.5, FLOOR+3.10)], "wall", 0.10)
        # extruded brick flanks
        for dt in (-(w/2+0.14), w/2+0.14):
            B.poly(seg[0], seg[1], t+dt/math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]),
                   0.20, [(-.5, FLOOR+0.7), (.5, FLOOR+0.7), (.5, FLOOR+2.7), (-.5, FLOOR+2.7)], "wall", 0.06)
    f = faces["front"]
    for u in (2.3, 5.1, W-5.1, W-2.3):
        sash(f, u/W)
    # central oak door 4x8 ft with large glass insert + sidelight sash
    B.door(f[0], f[1], 0.5, w=1.25, h0=FLOOR, h1=FLOOR+2.44, double=False, transom=False)
    for du in (-1.05, 1.05):
        B.rect(f[0], f[1], 0.5+du/W, 0.75, FLOOR+0.55, FLOOR+2.35, mullions=0)
    B.poly(f[0], f[1], 0.5, 3.3, [(-.5, FLOOR+2.62), (.5, FLOOR+2.62),
                                  (.5, FLOOR+3.02), (-.5, FLOOR+3.02)], "trim", 0.08)
    for name in ("ne", "sw"):                  # three windows each side
        seg = faces[name]
        for t in (0.22, 0.5, 0.78):
            sash(seg, t)
    r = faces["rear"]                          # two windows + central back door
    for t in (0.24, 0.76):
        sash(r, t)
    B.door(r[0], r[1], 0.5, w=1.1, h0=FLOOR, h1=FLOOR+2.3, transom=False)
    # --- 17-step front stair + iron railing (segmented) ---
    B.steps(f[0], f[1], 0.5, w=2.3, top=FLOOR, n=17)
    for side in (-1.25, 1.25):
        for i in range(9):
            u = W/2 + side; v = -0.35 - i*0.62; h = FLOOR - i*(FLOOR/9)
            p = T(u, v)
            g.box("accent", [p[0], h+0.45, -p[1]], [0.07, 0.95, 0.07], yaw=yaw)
            p2 = T(u, v-0.31)
            g.box("accent", [p2[0], h+0.92, -p2[1]], [0.07, 0.07, 0.72], yaw=yaw)
    # landing slab
    lc = T(W/2, -0.45)
    g.box("trim", [lc[0], FLOOR-0.09, -lc[1]], [3.1, 0.18, 1.1], yaw=yaw)
    # --- rock enclosure in front/below, NE end (photo p.1 right) ---
    def rock_box(u0, v0, u1, v1, h):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, "trim", 0, 0)
        a, bb, cc, d = T(u0-0.15, v0-0.15), T(u1+0.15, v0-0.15), T(u1+0.15, v1+0.15), T(u0-0.15, v1+0.15)
        g.quad("roof", P(a, h+0.08), P(bb, h+0.08), P(cc, h+0.08), P(d, h+0.08), u=2, v=2, normal=[0, 1, 0])
    rock_box(W-4.6, -3.6, W+0.4, -0.2, 2.75)
    seg = S(W-4.6, -3.6, W+0.4, -3.6)
    B.door(seg[0], seg[1], 0.62, w=0.95, h0=0.05, h1=2.15, transom=False)
    # --- rear additions: lean-to porch (SW third) + rock enclosure (rest) ---
    rock_box(W*0.38, DEP+0.1, W-0.3, DEP+2.0, 2.9)
    # lean-to: posts + shed roof sloping down away from rear wall
    for u in (0.8, W*0.19, W*0.36):
        p = T(u, DEP+2.1)
        g.box("trim", [p[0], 1.55, -p[1]], [0.16, 3.1, 0.16], yaw=yaw)
    a, bb, cc, d = T(0.2, DEP+2.45), T(W*0.38, DEP+2.45), T(W*0.38, DEP-0.1), T(0.2, DEP-0.1)
    g.quad("roof", P(a, 3.15), P(bb, 3.15), P(cc, 3.85), P(d, 3.85), u=3, v=1)
    # rubble-stone course lines on rock enclosures + lower-level windows
    for seg in [S(W-4.6, -3.6, W+0.4, -3.6), S(W*0.38, DEP+2.0, W-0.3, DEP+2.0)]:
        for h in (0.7, 1.4, 2.1):
            B.strip(seg[0], seg[1], h, h+0.09, "accent", 0.05)
    for u in (3.0, W-3.0):
        B.rect(f[0], f[1], u/W, 0.9, 0.85, 1.75, mullions=1)
    # chimney / vent near ridge NE (photo p.5)
    cp = T(W*0.68, DEP/2)
    g.box("wall", [cp[0], TOTAL+0.35, -cp[1]], [0.65, 1.5, 0.65], yaw=yaw)
    g.box("trim", [cp[0], TOTAL+1.05, -cp[1]], [0.85, 0.16, 0.85], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Miles City Waterworks Building and Pumping Plant Park", GERS, B,
                [0.52, 0.28, 0.20, 1], [0.38, 0.35, 0.32, 1], [0.13, 0.16, 0.15, 1],
                EAVE, TOTAL,
                "Manual bespoke from nomination text + Photos pp.1,3,5,7 viewed. Red brick, "
                "low hip roof wide eaves, shed dormers front/rear, 8-pane sash with masonry "
                "lintels, raised main floor on concrete lower level, 17-step iron-railed stair, "
                "rubble-stone enclosures front/rear + rear lean-to. Footprint 17.5x12.4m vs text "
                "54x35ft (minor oversize flagged); stair/rock additions project outside footprint "
                "as photographed. Heights estimated (Overture 5m default rejected). No generator, "
                "no photo textures.", texture="brick")
