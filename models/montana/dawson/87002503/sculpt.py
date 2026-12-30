#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office, Glendive (87002503), 1935, Louis A. Simon.
Read nomination physical description (.cache-nrhp-text/87002503.txt) + Photos
PDF pp.1,3 (captions 2,4: p.1 looking northeast, p.3 looking north, Apr 1987).
Evidence: rectangular one-story brick post office, front hip roof and rear flat
roof, Colonial style front facade, concrete foundation, American-bond brick;
front divided into five bays, side into six bays; front door thick wood frame
with entablature, crown molding, frieze lettered 'United States Post Office,
Glendive, Montana', architrave with molding and broken pediment; wood double-
hung 12/12 windows, flat arches with concrete keystones and concrete sills;
fascia and dentils of angled brick under eaves; brick quoins at corners;
stretcher belt course across front above windows; concrete water table;
concrete stoop with iron railing; metal downspouts with box ornamentation at
each side of front; basement windows in concrete boxes with steel railings;
rear part and loading door original (Sanborn).
Photos: p.3 front - 5 bays (2 windows, central door, 2), hip roof, broken
pediment, quoins, belt course, basement windows, iron fence (not modeled);
p.1 corner - SW side 6 bays, hip roof over front portion only, flat-roofed
rear workroom, tall brick chimney at rear, flagpole (not modeled).
FOOTPRINT FLAG (MAJOR): Overture/Microsoft-ML polygon is a stepped blob
41x30 m in building axes (u SE, v NE), area ~864 m2, merging the post office
with ground/structures to the SW and NW. The evidence rectangle rooted on the
polygon's front (u=20.5, 17.9 m = 5 bays) and NE side (v=14.9) edges is
u[-0.3,20.5] x v[-3.0,14.9] (20.8 x 17.9 m, 6-bay side); the SW side and
rear faces lie inside the merged polygon. Model is that rectangle only;
merged SW/NW portions left empty. Side depth 20.8 m is inferred from the
NE edge, not directly surveyed - flagged.
Heights: no Overture height (area-default 6.5 m in placeholder). One tall
story on raised basement: eave 5.4 m, hip ridge 8.05 m, chimney 9.4 m by
photo proportion.
Local axes: u = SE (0.866,-0.5), v = NE (0.5,0.866) in plan metres.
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
 {'gersId':'68ed9a9f-f530-4e98-8a82-8e7417b7fbad','version':4,
  'outline':[[-104.713492,47.106538],[-104.713372,47.106678],[-104.71361,47.106772],[-104.713639,47.106738],[-104.71376,47.106785],[-104.713822,47.106712],[-104.713934,47.106757],[-104.714039,47.106633],[-104.713737,47.106514],[-104.71366,47.106604],[-104.713492,47.106538]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87002503", "68ed9a9f-f530-4e98-8a82-8e7417b7fbad"
A, Bv = (0.866, -0.5), (0.5, 0.866)
YAW = math.atan2(-A[1], A[0])
EAVE, RIDGE = 5.4, 8.05
U0, U1, V0, V1 = -0.3, 20.5, -3.0, 14.9   # rear, front, SW side, NE side

def T(u, v): return [u * A[0] + v * Bv[0], u * A[1] + v * Bv[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=YAW)
    faces = {"front": S(U1, V0, U1, V1), "sw": S(U1, V0, U0, V0),
             "rear": S(U0, V0, U0, V1), "ne": S(U0, V1, U1, V1)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.07)            # concrete foundation/water table
        B.strip(seg[0], seg[1], EAVE - 0.38, EAVE - 0.10, "wall", 0.16)  # angled-brick dentil fascia
        B.strip(seg[0], seg[1], EAVE - 0.10, EAVE + 0.08, "trim", 0.22)  # eave/cornice
    # belt course above windows, front + sides
    for name in ("front", "sw", "ne"):
        seg = faces[name]; B.strip(seg[0], seg[1], 4.42, 4.62, "wall", 0.10)
    # dentils under front eave
    f = faces["front"]
    for i in range(40):
        B.rect(f[0], f[1], (i + .5) / 40, 0.20, EAVE - 0.36, EAVE - 0.12,
               mat="wall", trim=False, mullions=0)
    # hip roof over front portion u[9.0,U1], ridge along v; flat roof over rear
    hu0, hu1, hv0, hv1 = 8.8, U1 + 0.35, V0 - 0.35, V1 + 0.35
    ridge_u, rv0, rv1 = 14.6, 1.2, 10.7
    B.roof_quad("roof", (T(hu1, hv0), EAVE + 0.05), (T(hu1, hv1), EAVE + 0.05),
                (T(ridge_u, rv1), RIDGE), (T(ridge_u, rv0), RIDGE))          # front slope
    B.roof_quad("roof", (T(hu0, hv1), EAVE + 0.05), (T(hu0, hv0), EAVE + 0.05),
                (T(ridge_u, rv0), RIDGE), (T(ridge_u, rv1), RIDGE))          # rear slope of hip
    g.triangle("roof", P(T(hu1, hv0), EAVE + .05), P(T(hu0, hv0), EAVE + .05), P(T(ridge_u, rv0), RIDGE))
    g.triangle("roof", P(T(hu0, hv1), EAVE + .05), P(T(hu1, hv1), EAVE + .05), P(T(ridge_u, rv1), RIDGE))
    box_uv("roof", U0, 9.2, V0, V1, EAVE - 0.32, EAVE - 0.18)     # flat rear roof, below hip eave
    box_uv("wall", U0, 9.2, V0, V0 + 0.28, EAVE - 0.18, EAVE + 0.12)  # flat-roof parapets
    box_uv("wall", U0, 9.2, V1 - 0.28, V1, EAVE - 0.18, EAVE + 0.12)
    box_uv("wall", U0, U0 + 0.28, V0, V1, EAVE - 0.18, EAVE + 0.12)
    # tall brick chimney at rear (photo p.1), SW-of-centre
    box_uv("wall", 0.4, 1.7, -0.6, 0.7, EAVE, 9.25)
    box_uv("trim", 0.3, 1.8, -0.7, 0.8, 9.25, 9.4)
    # brick quoins at all corners (alternating trim blocks, front + side faces)
    def quoins(seg, t):
        for i in range(7):
            h0 = 0.9 + i * 0.62
            B.rect(seg[0], seg[1], t, 0.62 if i % 2 else 0.42, h0, h0 + 0.5,
                   mat="wall", trim=False, mullions=0)
    quoins(f, 0.022); quoins(f, 0.978)
    quoins(faces["sw"], 0.02); quoins(faces["sw"], 0.98)
    quoins(faces["ne"], 0.02); quoins(faces["ne"], 0.98)
    # front 5 bays: 12/12 windows with keystones, central door + broken pediment
    def win(seg, t, w=1.15, h0=1.55, h1=4.05):
        B.rect(seg[0], seg[1], t, w, h0, h1, mullions=2)
        B.rect(seg[0], seg[1], t, 0.26, h1 + 0.02, h1 + 0.34,
               mat="trim", trim=False, mullions=0)                # concrete keystone
        B.rect(seg[0], seg[1], t, w + 0.3, h0 - 0.16, h0 - 0.02,
               mat="trim", trim=False, mullions=0)                # concrete sill
    vc = (V0 + V1) / 2
    for v in (vc - 6.2, vc - 3.1, vc + 3.1, vc + 6.2):
        win(f, (v - V0) / (V1 - V0))
        B.rect(f[0], f[1], (v - V0) / (V1 - V0), 0.95, 0.28, 0.78, mullions=1)  # basement win
    B.poly(f[0], f[1], 0.5, 1.75, [(-.5,0.82),(.5,0.82),(.5,4.0),(-.5,4.0)], "trim", 0.055)
    B.rect(f[0], f[1], 0.5, 1.5, 0.85, 3.45, mat="accent", trim=False, mullions=1)
    B.rect(f[0], f[1], 0.5, 1.5, 3.52, 3.95, mat="accent", trim=False, mullions=2)
    B.steps(f[0], f[1], 0.5, w=2.6, top=0.85, n=4)
    # entablature + broken pediment over door (protruding trim, gap at centre)
    box_uv("trim", U1, U1 + 0.42, vc - 1.55, vc + 1.55, 3.95, 4.42)   # frieze/architrave
    for sgn in (-1, 1):
        v_in, v_out = vc + sgn * 0.28, vc + sgn * 1.72
        # sloped pediment cheek: triangle prism approximated by sloped quad + face
        a1, a2 = T(U1 + 0.45, v_out), T(U1 + 0.45, v_in)
        g.triangle("trim", P(a1, 4.42), P(a2, 4.42), P(a2, 4.98))
        B.roof_quad("trim", (T(U1 + 0.45, v_out), 4.42), (T(U1 + 0.45, v_in), 4.98),
                    (T(U1 - 0.1, v_in), 4.98), (T(U1 - 0.1, v_out), 4.42))
    box_uv("accent", U1 + 0.05, U1 + 0.3, vc - 0.22, vc + 0.22, 4.42, 4.78)  # broken-pediment urn block
    # downspouts with box heads at front corners
    for v in (V0 + 0.55, V1 - 0.55):
        box_uv("accent", U1 + 0.08, U1 + 0.26, v - 0.09, v + 0.09, 0.4, EAVE - 0.2)
        box_uv("accent", U1 + 0.02, U1 + 0.34, v - 0.18, v + 0.18, EAVE - 0.75, EAVE - 0.25)
    # SW side 6 bays (photo p.1) + NE side 6 bays (inferred mirror)
    for name in ("sw", "ne"):
        seg = faces[name]
        for i, u in enumerate((2.2, 5.6, 9.0, 12.4, 15.8, 18.9)):
            t = (U1 - u) / (U1 - U0) if name == "sw" else (u - U0) / (U1 - U0)
            win(seg, t)
            B.rect(seg[0], seg[1], t, 0.9, 0.28, 0.78, mullions=1)
    # rear: loading door + windows (original rear, Sanborn via text)
    r = faces["rear"]
    B.door(r[0], r[1], 0.5, w=2.2, h0=0.85, h1=3.6, double=True, transom=False)
    box_uv("trim", U0 - 1.6, U0, vc - 1.8, vc + 1.8, 0, 0.85)     # loading platform
    for v in (vc - 5.5, vc + 5.5):
        win(r, (v - V0) / (V1 - V0))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office", GERS, B,
        [0.52, 0.30, 0.22, 1], [0.34, 0.32, 0.30, 1], [0.16, 0.20, 0.24, 1],
        EAVE, 9.4,
        "Manual bespoke from nomination description+Photos pp.1,3 viewed. "
        "One-story American-bond brick, 5-bay front (SE) with broken-pediment "
        "entablature, 12/12 windows with concrete keystones, quoins, belt "
        "course, dentil fascia; hip roof over front (eave 5.4m ridge 8.05m), "
        "flat rear roof, tall rear chimney 9.4m. FOOTPRINT MAJOR FLAG: ML "
        "polygon is a stepped merged blob 41x30m; model is the 20.8x17.9m "
        "evidence rectangle rooted on front/NE edges. No generator, no photo "
        "textures.", texture="brick")
