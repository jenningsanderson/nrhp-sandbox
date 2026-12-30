#!/usr/bin/env python3
"""MANUAL bespoke: Huntoon Residence (85001408), 722 W. Water, Lewistown,
1916, Link & Haire. Read nomination text + Photos pp.1,3 (captions 2,4).
Evidence: sizeable 1.5-story cut-stone (sandstone, incl. sills) residence,
irregular plan, complex roof; dominant medium-slope wood-shingle gable
roof with gabled eave dormer over solarium and gabled roof dormers either
side of main gable; SW end of central gable intersected by smaller gable
whose downslope runs below main rake (Dutch-hip-like); flat wood fascia,
boxed cornice, barge boards curved at eave (pseudo four-centered arch);
entrance elevation: projected solarium forming one side of offset for
open porch/balcony accessing entry, porch on cut-stone columns; solarium
four ganged fixed windows in subtle keyhole arches; entry door wood with
elliptical plate-glass insert; 1/1 double-hung typical, casements/sliders
in upper dormers, trapezoidal windows on sides of SW dormer; upper dormer
walls wood shingles; concrete basement foundation. Photo p.1 front:
left gabled projection with large window, solarium center-left, recessed
entry center-right with steps/stone piers, large right window, large
front dormer right-of-center with paired windows, chimney left of dormer,
basement windows. Photo p.3 oblique: stone side wall, dormer with
curved barge + shingle cheeks, stone porch column.
FOOTPRINT FLAG: Overture/OSM polygon is an 18.65 x 15.8 m rotated
rectangle - far larger than the house in the photos (facade ~14.6 m by
door/ridge proportion, depth ~9.8 m). Model is evidence-sized, centered
in the footprint, front parallel to its SE edge; margins left empty.
Heights by photo: eave 3.7 m, main ridge 6.6 m, front dormer peak 7.0 m.
Overture ML height 5.05 m / manifest total 8.14 m overridden, flagged.
Local: u SW->NE along SE front edge of footprint, v inward NW.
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
 {'gersId':'0caf3567-4805-4f16-8cf2-984ee44a0949','version':2,
  'outline':[[-109.4291497,47.0605242],[-109.428975,47.060643],[-109.4291228,47.0607438],[-109.4292975,47.060625],[-109.4291497,47.0605242]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "85001408", "0caf3567-4805-4f16-8cf2-984ee44a0949"
EAVE, RIDGE = 3.7, 6.6
U0, U1 = 2.0, 16.6          # evidence facade width 14.6 m inside 18.65 m footprint
VF, VR = 3.4, 12.4          # main front wall / rear wall (v)

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    A, Bp, D = pts[0], pts[1], pts[3]
    FW = math.hypot(Bp[0]-A[0], Bp[1]-A[1]); FD = math.hypot(D[0]-A[0], D[1]-A[1])
    EU = ((Bp[0]-A[0])/FW, (Bp[1]-A[1])/FW); EV = ((D[0]-A[0])/FD, (D[1]-A[1])/FD)
    def T(u, v): return [A[0]+u*EU[0]+v*EV[0], A[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B.c = tuple(T((U0+U1)/2, (VF+VR)/2))
    yaw = math.atan2(-EU[1], EU[0])
    # --- main block walls (front wall behind projections) ---
    faces = {"front": S(U0, VF, 9.2, VF), "frontR": S(11.7, VF, U1, VF),
             "ne": S(U1, VF, U1, VR), "rear": S(U1, VR, U0, VR), "sw": S(U0, VR, U0, VF)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.65, "accent", 0.05)          # basement/foundation
        B.strip(seg[0], seg[1], EAVE-0.22, EAVE, "trim", 0.16)    # boxed cornice / fascia
    # gable ends (stone) + main side-gable roof, ridge along u
    for u in (U0, U1):
        g.triangle("wall", P(T(u, VF), EAVE), P(T(u, VR), EAVE), P(T(u, (VF+VR)/2), RIDGE))
    ov = 0.45
    B.roof_quad("roof", (T(U0-ov, VF-ov), EAVE), (T(U1+ov, VF-ov), EAVE),
                (T(U1+ov, (VF+VR)/2), RIDGE), (T(U0-ov, (VF+VR)/2), RIDGE))
    B.roof_quad("roof", (T(U1+ov, VR+ov), EAVE), (T(U0-ov, VR+ov), EAVE),
                (T(U0-ov, (VF+VR)/2), RIDGE), (T(U1+ov, (VF+VR)/2), RIDGE))
    # stone chimney left of front dormer, behind ridge (photo p.1)
    ch = T(6.6, 8.7)
    g.box("wall", [ch[0], 6.1, -ch[1]], [0.95, 2.9, 0.8], yaw=yaw)
    g.box("trim", [ch[0], 7.62, -ch[1]], [1.1, 0.16, 0.95], yaw=yaw)
    # --- left (SW) projecting gabled bay, Dutch-hip-like intersecting gable ---
    lu0, lu1, lv = U0, 5.9, 2.55
    lface = S(lu0, lv, lu1, lv)
    B.wall(lface[0], lface[1], 3.45, "wall")
    B.strip(lface[0], lface[1], 0, 0.65, "accent", 0.05)
    for seg in (S(lu0, lv, lu0, VF), S(lu1, VF, lu1, lv)):
        B.wall(seg[0], seg[1], 3.45, "wall")
    g.triangle("wall", P(T(lu0, lv), 3.45), P(T(lu1, lv), 3.45), P(T((lu0+lu1)/2, lv), 5.25))
    for sgn, u in ((-1, lu0-0.35), (1, lu1+0.35)):
        B.roof_quad("roof", (T(u, lv-0.35), 3.45), (T(u, 6.4), 3.45),
                    (T((lu0+lu1)/2, 6.4), 5.25), (T((lu0+lu1)/2, lv-0.35), 5.25))
    # Dutch-hip downslope at back of left gable
    B.roof_quad("roof", (T(lu0-0.35, 6.4), 3.45), (T(lu1+0.35, 6.4), 3.45),
                (T((lu0+lu1)/2, 7.6), 5.25), (T((lu0+lu1)/2, 7.6), 5.25))
    B.rect(lface[0], lface[1], 0.52, 1.7, 1.25, 2.75, mullions=1)   # large left window
    B.rect(lface[0], lface[1], 0.52, 1.5, 0.12, 0.58, mullions=1)   # basement window
    # --- solarium projection: 4 keyhole-arch windows, gabled eave dormer ---
    su0, su1, sv = 6.0, 9.2, 2.65
    sface = S(su0, sv, su1, sv)
    B.wall(sface[0], sface[1], 3.5, "wall")
    B.strip(sface[0], sface[1], 0, 0.65, "accent", 0.05)
    for seg in (S(su0, sv, su0, VF), S(su1, VF, su1, sv)):
        B.wall(seg[0], seg[1], 3.5, "wall")
        B.rect(seg[0], seg[1], 0.5, 0.45, 1.5, 2.7, mullions=0)      # trapezoidal side lights approx
    for i in range(4):
        B.arch(sface[0], sface[1], (i+0.5)/4, 0.58, 1.05, 3.05)
    B.rect(sface[0], sface[1], 0.5, 1.6, 0.12, 0.58, mullions=2)    # basement window
    g.triangle("wall", P(T(su0, sv), 3.5), P(T(su1, sv), 3.5), P(T((su0+su1)/2, sv), 5.45))
    for sgn, u in ((-1, su0-0.35), (1, su1+0.35)):
        B.roof_quad("roof", (T(u, sv-0.35), 3.5), (T(u, 6.2), 3.5),
                    (T((su0+su1)/2, 6.2), 5.45), (T((su0+su1)/2, sv-0.35), 5.45))
    # --- recessed entry porch: stone columns/piers, elliptical-glass door ---
    eu0, eu1 = 9.2, 11.7
    eback = S(eu0, 4.35, eu1, 4.35)
    B.wall(eback[0], eback[1], EAVE, "wall", 0, 0.02)
    for seg in (S(eu0, VF, eu0, 4.35), S(eu1, 4.35, eu1, VF)):
        B.wall(seg[0], seg[1], EAVE, "wall")
    B.door(eback[0], eback[1], 0.5, w=1.05, h0=0.72, h1=2.95, transom=False)
    B.disc(eback[0], eback[1], 0.5, 0.44, 2.4, mat="accent", off=0.12, ring=True)  # elliptical insert approx
    for u in (eu0+0.28, eu1-0.28):
        p = T(u, 2.95)
        g.box("wall", [p[0], 1.75, -p[1]], [0.52, 3.5, 0.52], yaw=yaw)   # cut-stone column
        g.box("trim", [p[0], 0.55, -p[1]], [0.72, 1.1, 0.72], yaw=yaw)   # stone pier base
    # porch roof slab under main eave
    B.roof_quad("roof", (T(eu0-0.2, 2.6), 3.62), (T(eu1+0.2, 2.6), 3.62),
                (T(eu1+0.2, 4.5), 3.95), (T(eu0-0.2, 4.5), 3.95))
    B.steps(eback[0], eback[1], 0.5, w=1.9, top=0.72, n=3)
    # right front large window + basement
    f = faces["frontR"]
    B.rect(f[0], f[1], (13.9-11.7)/(U1-11.7), 1.9, 1.2, 2.85, mullions=1)
    B.rect(f[0], f[1], (13.9-11.7)/(U1-11.7), 1.4, 0.12, 0.58, mullions=1)
    # --- large front dormer right-of-center, shingle walls, curved barge ---
    du0, du1, dv = 8.9, 13.3, 4.55
    dface = S(du0, dv, du1, dv)
    B.wall(dface[0], dface[1], 5.85, "roof", 4.15, 0)               # wood-shingle dormer wall
    g.triangle("roof", P(T(du0, dv), 5.85), P(T(du1, dv), 5.85), P(T((du0+du1)/2, dv), 7.05))
    for seg in (S(du0, dv, du0, 7.6), S(du1, 7.6, du1, dv)):
        B.wall(seg[0], seg[1], 5.85, "roof", 4.15, 0)
    for sgn, u in ((-1, du0-0.42), (1, du1+0.42)):
        B.roof_quad("roof", (T(u, dv-0.42), 5.85), (T(u, 7.9), 5.85),
                    (T((du0+du1)/2, 7.9), 7.05), (T((du0+du1)/2, dv-0.42), 7.05))
    for du in (-1.05, 1.05):                                        # paired dormer windows
        B.rect(dface[0], dface[1], 0.5+du/(du1-du0), 1.55, 4.55, 5.65, mullions=1)
    # curved barge boards: trim strips following a shallow curve at eaves
    for sgn in (-1, 1):
        prev = None
        for i in range(7):
            t = i/6
            u = (du0-0.42) + ((du1-du0)/2+0.42)*t if sgn < 0 else (du1+0.42) - ((du1-du0)/2+0.42)*t
            h = 5.82 + 1.23*t - 0.3*math.sin(math.pi*t)             # pseudo four-centered curve
            if prev is not None:
                g.quad("trim", P(T(prev[0], dv-0.5), prev[1]), P(T(u, dv-0.5), h),
                       P(T(u, dv-0.5), h-0.2), P(T(prev[0], dv-0.5), prev[1]-0.2), u=1, v=1)
            prev = (u, h)
    # --- rear dormer (gabled roof dormer other side of main gable) ---
    ru0, ru1, rv = 7.6, 11.0, VR-1.15
    rface = S(ru1, rv, ru0, rv)
    B.wall(rface[0], rface[1], 5.7, "roof", 4.15, 0)
    g.triangle("roof", P(T(ru0, rv), 5.7), P(T(ru1, rv), 5.7), P(T((ru0+ru1)/2, rv), 6.85))
    for sgn, u in ((-1, ru0-0.38), (1, ru1+0.38)):
        B.roof_quad("roof", (T(u, rv+0.38), 5.7), (T(u, rv-3.0), 5.7),
                    (T((ru0+ru1)/2, rv-3.0), 6.85), (T((ru0+ru1)/2, rv+0.38), 6.85))
    for du in (-0.85, 0.85):
        B.rect(rface[0], rface[1], 0.5+du/(ru1-ru0), 1.3, 4.5, 5.5, mullions=1)
    # --- side + rear windows ---
    for name in ("ne", "sw"):
        seg = faces[name]
        for t in (0.3, 0.68):
            B.rect(seg[0], seg[1], t, 1.15, 1.25, 2.8, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.8, 4.6, 5.7, mullions=0)       # gable window
    r = faces["rear"]
    for u in (4.2, 7.4, 12.6, 15.2):
        B.rect(r[0], r[1], (U1-u)/(U1-U0), 1.15, 1.25, 2.8, mullions=0)
    B.door(r[0], r[1], (U1-10.2)/(U1-U0), w=1.0, h0=0.65, h1=2.85, transom=False)
    print(REF, "footprint", round(FW, 2), round(FD, 2))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Huntoon Residence", GERS, B,
        [0.84, 0.74, 0.58, 1], [0.54, 0.47, 0.40, 1], [0.26, 0.23, 0.20, 1],
        EAVE, 7.7,
        "Manual bespoke from nomination text + Photos pp.1,3 viewed. 1.5-story "
        "sandstone, medium-slope shingle gable roof, left Dutch-hip-like intersecting "
        "gable, solarium with 4 keyhole-arch windows under gabled eave dormer, recessed "
        "entry porch on cut-stone columns, large shingle-walled front dormer with curved "
        "barge boards, rear dormer, stone chimney. Evidence-sized 14.6x9.8m centered in "
        "oversized 18.65x15.8m footprint (major mismatch flagged); eave 3.7m/ridge 6.6m "
        "by photo, ML 5.05m overridden. No generator, no photo textures.",
        texture="stone")
