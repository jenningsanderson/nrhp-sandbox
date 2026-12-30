#!/usr/bin/env python3
"""MANUAL bespoke: Houtz House (94000893), 822 Fifth Ave W, Kalispell, 1899.
Read Section 7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10: SE, NE, SW,
NW, W views).
Evidence: two-story Italianate, clapboard walls, wood shingles in gable
ends, composition-shingle (hipped, per photos) roof with wide bracket-
supported eaves; gabled front dormer with arched window + decorative
shinglework; original entry porch with brick supports for Tuscan columns,
dentils under entry cornice; 1/1 double-hung + fixed windows; bay window
on south elevation (photo p.1 far end of south wall, hipped cap); concrete
+ native rock basement; rear wing (bath/kitchen, may be addition) with
attached one-car garage NW corner, shed roof (1927 Sanborn) - garage is
behind/north in photo p.3 and largely outside the footprint rectangle,
modeled only as the low rear wing inside the footprint; chimney near
ridge center (photos).
Local frame from Overture footprint: u S->N along east front (pts[0]->
pts[1], 9.72 m), v inward W (13.64 m). Main block v 0..10.4, low rear
wing v 10.4..13.64 offset north. Heights by photo proportion: eave 6.2 m,
hip ridge 8.7 m, dormer peak 8.9 m. Overture ML height 4.16 m is too low
for two stories + eaves (manifest conflict) and is overridden, flagged.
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
 {'gersId':'0a084818-706d-4292-bf3a-aeb6f3634b9e','version':2,
  'outline':[[-114.31838,48.189182],[-114.318407,48.189268],[-114.318587,48.189243],[-114.31856,48.189157],[-114.31838,48.189182]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000893", "0a084818-706d-4292-bf3a-aeb6f3634b9e"
EAVE, RIDGE = 6.2, 9.0

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    A, Bp, D = pts[0], pts[1], pts[3]
    W = math.hypot(Bp[0]-A[0], Bp[1]-A[1]); DEP = math.hypot(D[0]-A[0], D[1]-A[1])
    EU = ((Bp[0]-A[0])/W, (Bp[1]-A[1])/W); EV = ((D[0]-A[0])/DEP, (D[1]-A[1])/DEP)
    def T(u, v): return [A[0]+u*EU[0]+v*EV[0], A[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B.c = tuple(T(W/2, 5.2))
    MD = 10.4
    faces = {"front": S(0, 0, W, 0), "north": S(W, 0, W, MD),
             "rear": S(W, MD, 0, MD), "south": S(0, MD, 0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.85, "accent", 0.06)        # rock/concrete basement
        B.strip(seg[0], seg[1], EAVE-0.55, EAVE-0.12, "trim", 0.16)  # wide bracketed eave frieze
        # eave brackets
        n = int(math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]) / 0.85)
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.2, EAVE-0.78, EAVE-0.42,
                   mat="trim", trim=False, mullions=0)
    # corner boards (dark in photos)
    for name, ts in (("front", (0.015, 0.985)), ("south", (0.015, 0.985)), ("north", (0.015, 0.985))):
        seg = faces[name]
        for t in ts:
            B.rect(seg[0], seg[1], t, 0.24, 0.85, EAVE-0.55, mat="accent", trim=False, mullions=0)
    # --- hipped roof, wide overhang, ridge along v ---
    ov = 0.55
    r0, r1 = T(W/2, 2.6), T(W/2, MD-2.6)
    c = [T(-ov, -ov), T(W+ov, -ov), T(W+ov, MD+ov), T(-ov, MD+ov)]
    B.roof_quad("roof", (c[0], EAVE), (c[1], EAVE), (r0, RIDGE), (r0, RIDGE))
    B.roof_quad("roof", (c[2], EAVE), (c[3], EAVE), (r1, RIDGE), (r1, RIDGE))
    B.roof_quad("roof", (c[1], EAVE), (c[2], EAVE), (r1, RIDGE), (r0, RIDGE))
    B.roof_quad("roof", (c[3], EAVE), (c[0], EAVE), (r0, RIDGE), (r1, RIDGE))
    # chimney near ridge (photos p.1/p.3)
    ch = T(W/2+0.7, 4.6); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [ch[0], 8.55, -ch[1]], [0.62, 1.5, 0.62], yaw=yaw)
    g.box("trim", [ch[0], 9.32, -ch[1]], [0.76, 0.14, 0.76], yaw=yaw)
    # --- gabled front dormer, arched window, shingle gable (photo p.1/p.3) ---
    du0, du1 = W/2-2.2, W/2+2.2
    dface = S(du0, 0.15, du1, 0.15)
    B.wall(dface[0], dface[1], 7.9, "wall", 5.9, 0)
    g.triangle("wall", P(T(du0, 0.15), 7.9), P(T(du1, 0.15), 7.9), P(T(W/2, 0.15), 9.2))
    for seg in (S(du0, 0.15, du0, 3.4), S(du1, 3.4, du1, 0.15)):
        B.wall(seg[0], seg[1], 7.9, "roof", 5.9, 0)
    for sgn, u in ((-1, du0-0.3), (1, du1+0.3)):
        B.roof_quad("roof", (T(u, -0.05), 7.9), (T(u, 3.7), 7.9),
                    (T(W/2, 3.7), 9.2), (T(W/2, -0.05), 9.2))
    B.arch(dface[0], dface[1], 0.5, 0.85, 6.55, 8.35)
    # smaller rear gable dormer (photos p.5/p.9)
    ru0, ru1 = W/2-1.6, W/2+1.6
    rface = S(ru1, MD-0.35, ru0, MD-0.35)
    B.wall(rface[0], rface[1], 7.4, "wall", 5.9, 0)
    g.triangle("roof", P(T(ru0, MD-0.35), 7.4), P(T(ru1, MD-0.35), 7.4), P(T(W/2, MD-0.35), 8.7))
    for sgn, u in ((-1, ru0-0.28), (1, ru1+0.28)):
        B.roof_quad("roof", (T(u, MD-0.1), 7.4), (T(u, MD-3.2), 7.4),
                    (T(W/2, MD-3.2), 8.7), (T(W/2, MD-0.1), 8.7))
    B.rect(rface[0], rface[1], 0.5, 0.65, 6.4, 7.5, mullions=0)
    # --- front (east): 3 upper windows, door + window below porch side ---
    f = faces["front"]
    for u in (1.9, W/2, W-1.9):
        B.rect(f[0], f[1], u/W, 0.95, 4.05, 5.75, mullions=0)
    B.rect(f[0], f[1], (W-2.1)/W, 0.95, 1.35, 3.05, mullions=0)   # north ground window
    B.door(f[0], f[1], 2.6/W, w=1.05, h0=0.95, h1=3.15, transom=True)
    # --- entry porch, southern half of front: hipped roof, Tuscan columns
    #     on brick supports, dentils under cornice ---
    pu0, pu1, pv = 0.55, 4.7, -1.85
    # porch deck + brick supports + columns
    deck_c = T((pu0+pu1)/2, pv/2)
    g.box("trim", [deck_c[0], 0.45, -deck_c[1]], [pu1-pu0, 0.9, -pv], yaw=yaw)
    for u in (pu0+0.35, (pu0+pu1)/2, pu1-0.35):
        p = T(u, pv+0.3)
        g.box("accent", [p[0], 0.65, -p[1]], [0.55, 1.3, 0.55], yaw=yaw)  # brick support
        B.column(p[0], p[1], 1.3, 3.45, r=0.13)
    pface = S(pu0, pv, pu1, pv)
    B.strip(pface[0], pface[1], 3.45, 3.72, "trim", 0.1)          # entry cornice
    for i in range(14):                                            # dentils
        B.rect(pface[0], pface[1], (i+0.5)/14, 0.14, 3.28, 3.45, mat="trim", trim=False, mullions=0)
    for seg in (S(pu0, pv, pu0, 0), S(pu1, 0, pu1, pv)):
        B.strip(seg[0], seg[1], 3.45, 3.72, "trim", 0.1)
    # hipped porch roof
    papex = T((pu0+pu1)/2, pv/2)
    pc = [T(pu0-0.25, pv-0.25), T(pu1+0.25, pv-0.25), T(pu1+0.25, 0.15), T(pu0-0.25, 0.15)]
    for i in range(4):
        g.triangle("roof", P(pc[i], 3.72), P(pc[(i+1) % 4], 3.72), P(papex, 4.9))
    B.steps(f[0], f[1], 2.6/W, w=1.6, top=0.9, n=3)
    # --- south elevation: upper 3, lower 2 + bay window at west end ---
    sseg = faces["south"]   # v MD->0
    def ts(v): return (MD-v)/MD
    for v in (2.2, 5.2, 8.2):
        B.rect(sseg[0], sseg[1], ts(v), 0.95, 4.05, 5.75, mullions=0)
    for v in (2.4, 5.4):
        B.rect(sseg[0], sseg[1], ts(v), 0.95, 1.35, 3.05, mullions=0)
    # bay: three faces projecting south at v~8.6, hipped cap (photo p.1)
    bu, bv0, bv1 = -0.95, 7.7, 9.5
    bay_faces = [S(bu, bv1, bu, bv0), S(0, bv0, bu, bv0+0.55), S(bu, bv1-0.55, 0, bv1)]
    for seg in bay_faces:
        B.wall(seg[0], seg[1], 3.35, "wall", 0.55, 0)
    B.rect(bay_faces[0][0], bay_faces[0][1], 0.5, 1.0, 1.25, 3.0, mullions=0)
    for seg in bay_faces[1:]:
        B.rect(seg[0], seg[1], 0.5, 0.6, 1.25, 3.0, mullions=0)
    bapex = T(-0.45, (bv0+bv1)/2)
    bc = [T(bu-0.2, bv1+0.15), T(bu-0.2, bv0-0.15), T(0.15, bv0-0.15), T(0.15, bv1+0.15)]
    for i in range(4):
        g.triangle("roof", P(bc[i], 3.35), P(bc[(i+1) % 4], 3.35), P(bapex, 4.05))
    # --- north elevation: upper 3, lower small + tall (photo p.3) ---
    nseg = faces["north"]   # v 0->MD
    for v in (2.0, 5.0, 8.0):
        B.rect(nseg[0], nseg[1], v/MD, 0.95, 4.05, 5.75, mullions=0)
    B.rect(nseg[0], nseg[1], 2.1/MD, 0.8, 1.9, 3.0, mullions=0)
    B.rect(nseg[0], nseg[1], 6.2/MD, 0.9, 1.2, 3.05, mullions=0)
    # --- rear main wall + low rear wing (north-offset) ---
    rseg = faces["rear"]
    B.rect(rseg[0], rseg[1], 0.5, 0.95, 4.05, 5.75, mullions=0)
    B.rect(rseg[0], rseg[1], 0.22, 0.9, 1.35, 3.05, mullions=0)
    wu0, wu1, wv1 = W/2-0.4, W-0.5, DEP-0.15
    wing = [S(wu0, wv1, wu0, MD-0.4), S(wu1, MD-0.4, wu1, wv1), S(wu1, wv1, wu0, wv1)]
    for seg in wing:
        B.wall(seg[0], seg[1], 3.1, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "accent", 0.05)
    # shed roof sloping down to rear (garage/wing, text)
    B.roof_quad("roof", (T(wu0-0.25, MD-0.5), 3.75), (T(wu1+0.25, MD-0.5), 3.75),
                (T(wu1+0.25, wv1+0.25), 3.1), (T(wu0-0.25, wv1+0.25), 3.1))
    B.rect(wing[2][0], wing[2][1], 0.35, 0.85, 1.25, 2.6, mullions=0)
    B.door(wing[0][0], wing[0][1], 0.55, w=0.95, h0=0.3, h1=2.45, transom=False)
    print(REF, "W", round(W, 2), "DEP", round(DEP, 2))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Houtz House", GERS, B,
        [0.95, 0.93, 0.87, 1], [0.40, 0.38, 0.36, 1], [0.30, 0.28, 0.26, 1],
        EAVE, 9.4,
        "Manual bespoke from S7 + Photos pp.1,3,5,7,9 viewed. Two-story Italianate "
        "clapboard, hipped roof wide bracketed eaves, gabled front dormer arched "
        "window + shingle gable, entry porch Tuscan columns on brick supports with "
        "dentil cornice, south bay window hipped cap, rock basement, low rear wing. "
        "Eave 6.2m/ridge 8.7m by photo proportion; Overture ML 4.16m overridden as "
        "too low for two stories (flagged). No generator, no photo textures.",
        texture="clapboard")
