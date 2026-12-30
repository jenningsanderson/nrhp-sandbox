#!/usr/bin/env python3
"""MANUAL bespoke: Northern Pacific Railroad Depot--Fromberg (92001776), 1899.
Read Section 7 + Photos PDF pp.1,3 (captions 2,4).
Evidence: NP fourth-class combination station, rectangular plan, 2-ft
concrete foundation, side-gable roof, clapboard over board-and-batten,
wide eave overhangs w/ decorative-cut rafter+purlin tails, corbeled brick
chimney near ridge, square bay projects from north end of WEST wall (two
8-light casements front, 4-light fixed sides), 4/4 window just south of
bay, paneled door near center of west wall flanked by 6/6 windows, other
6/6 at north end of east wall + north wall, large freight opening south
end of west wall (now overhead garage doors), original freight opening
east wall w/ slab doors. Photos: dark-painted clapboard, light asphalt
roof, raised wooden platform full west side w/ posts+chain rail, huge
gable overhangs, chimney north-of-center.
Footprint (Overture/Microsoft ML): 20.7 x 7.65 m rotated rectangle, long
axis NNW-SSE; west face = platform/track side. ML height 3.16 m is below
photo wall+eave; eave 3.9 m, ridge 6.4 m by photo proportion (manifest
total 7.02 close to ridge+chimney). Flagged height note, footprint fits.
Local: u north(+)/south(-) along long axis, v east(+)/west(-).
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
 {'gersId':'eb72ad93-ac22-4a30-931e-8f7756137f48','version':4,
  'outline':[[-108.9063267,45.3921145],[-108.906419,45.3919388],[-108.9063269,45.3919149],[-108.9062346,45.3920906],[-108.9063267,45.3921145]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001776", "eb72ad93-ac22-4a30-931e-8f7756137f48"
EU = (0.347, 0.938)    # north along long axis
EV = (0.938, -0.347)   # east across
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V = 10.35, 3.82
FOUND, EAVE, RIDGE = 0.6, 3.9, 6.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    # walls + concrete foundation
    faces = {"west": S(-U, -V, U, -V), "north": S(U, -V, U, V),
             "east": S(U, V, -U, V), "south": S(-U, V, -U, -V)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, FOUND, "trim", 0.07)
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.05)  # frieze board
    # side-gable roof, wide eaves (0.95 sides, 1.15 gables), ridge along u
    ov_s, ov_g = 0.95, 1.15
    for vv in (-V-ov_s, V+ov_s):
        B.roof_quad("roof", (T(-U-ov_g, vv), EAVE-0.18), (T(U+ov_g, vv), EAVE-0.18),
                    (T(U+ov_g, 0), RIDGE), (T(-U-ov_g, 0), RIDGE))
    for uu in (-U, U):  # gable triangles (clapboard) inset from roof edge
        g.triangle("wall", P(T(uu, -V), EAVE), P(T(uu, V), EAVE), P(T(uu, 0), RIDGE-0.15))
    box("roof", 0, 0, 2*(U+ov_g), 0.3, RIDGE-0.1, RIDGE+0.06)
    # decorative rafter tails under side eaves
    for s in (-1, 1):
        for i in range(26):
            u = -U + (i+0.5)*(2*U/26)
            box("trim", u, s*(V+0.42), 0.11, 0.95, EAVE-0.42, EAVE-0.24)
    # square projecting bay, north end of west wall
    bu0, bu1, bv = U-3.6, U-0.9, -V-0.95
    for seg in [S(bu0, bv, bu1, bv), S(bu1, bv, bu1, -V), S(bu0, -V, bu0, bv)]:
        B.wall(seg[0], seg[1], 3.35, "wall")
        B.strip(seg[0], seg[1], 0, FOUND, "trim", 0.06)
    # bay hip cap
    a, bb, c, d = T(bu0-0.25, bv-0.25), T(bu1+0.25, bv-0.25), T(bu1+0.25, -V+0.2), T(bu0-0.25, -V+0.2)
    g.quad("roof", P(a, 3.5), P(bb, 3.5), P(c, 3.95), P(d, 3.95), u=2, v=1)
    seg = S(bu0, bv, bu1, bv)
    for t in (0.28, 0.72):  # two 8-light casements
        B.rect(seg[0], seg[1], t, 0.85, 1.35, 2.95, mullions=1, trim=False)
    for seg in (S(bu1, bv, bu1, -V), S(bu0, -V, bu0, bv)):  # 4-light fixed sides
        B.rect(seg[0], seg[1], 0.5, 0.6, 1.6, 2.8, mullions=1, trim=False)
    # west wall openings, south -> north (t along -U..U)
    w = faces["west"]
    def tw(u): return (u+U)/(2*U)
    B.rect(w[0], w[1], tw(-8.2), 3.3, FOUND, 3.35, mat="accent", mullions=3, trim=False)  # freight overhead doors
    for hh in (1.5, 2.4):
        B.rect(w[0], w[1], tw(-8.2), 3.3, hh, hh+0.07, mat="trim", trim=False, mullions=0)
    B.rect(w[0], w[1], tw(-3.4), 0.95, 1.35, 3.0, mullions=0, trim=False)   # 6/6 south of door
    B.door(w[0], w[1], tw(-0.6), w=1.05, h0=FOUND, h1=2.95, transom=False)
    B.rect(w[0], w[1], tw(2.2), 0.95, 1.35, 3.0, mullions=0, trim=False)    # 6/6 north of door
    B.rect(w[0], w[1], tw(5.2), 0.9, 1.5, 2.95, mullions=0, trim=False)     # 4/4 south of bay
    # east wall: slab freight doors south-center, 6/6 north (photo p.3)
    e = faces["east"]
    def te(u): return (U-u)/(2*U)
    B.rect(e[0], e[1], te(-4.6), 2.6, FOUND, 3.2, mat="accent", mullions=1, trim=False)
    B.rect(e[0], e[1], te(-1.2), 0.8, 1.6, 2.85, mullions=0, trim=False)
    B.rect(e[0], e[1], te(1.6), 0.8, 1.6, 2.85, mullions=0, trim=False)
    B.rect(e[0], e[1], te(5.4), 0.95, 1.35, 3.0, mullions=0, trim=False)
    B.rect(e[0], e[1], te(8.6), 0.95, 1.35, 3.0, mullions=0, trim=False)
    # gable-end windows
    n = faces["north"]; B.rect(n[0], n[1], 0.5, 0.9, 1.5, 3.0, mullions=0, trim=False)
    B.rect(n[0], n[1], 0.5, 0.65, 4.5, 5.5, mullions=0, trim=False)
    s_ = faces["south"]; B.rect(s_[0], s_[1], 0.5, 0.8, 1.7, 2.9, mullions=0, trim=False)
    # corbeled brick chimney near ridge, north of center
    box("wall", 4.6, 0, 0.85, 0.85, RIDGE-1.2, RIDGE+0.95)
    box("trim", 4.6, 0, 1.05, 1.05, RIDGE+0.72, RIDGE+0.95)
    box("wall", 4.6, 0, 0.95, 0.95, RIDGE+0.35, RIDGE+0.55)
    # raised wooden platform, full west side, posts + chain rail (photo p.1)
    box("wall", 0, -V-1.25, 2*U-0.6, 2.5, 0, 0.55)
    for i in range(13):
        u = -U+0.6 + i*(2*U-1.2)/12
        c = T(u, -V-2.35); B.column(c[0], c[1], 0.55, 1.65, r=0.07, mat="wall", square=True)
    box("wall", 0, -V-2.35, 2*U-1.2, 0.06, 1.58, 1.66)   # top chain/rail line
    box("wall", 0, -V-2.35, 2*U-1.2, 0.04, 1.12, 1.18)   # sagging chain approx
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Northern Pacific Railroad Depot--Fromberg", GERS, B,
        [0.34, 0.24, 0.19, 1], [0.47, 0.44, 0.41, 1], [0.16, 0.20, 0.24, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3 viewed. NP 4th-class combination "
        "station: dark clapboard, side-gable wide-eave roof w/ rafter tails "
        "(eave 3.9m, ridge 6.4m by photo proportion; ML height 3.16m rejected), "
        "square bay north end of west wall, freight openings both sides, "
        "corbeled chimney, concrete foundation, west platform w/ chain rail. "
        "Footprint 20.7x7.65m ML used as-is. No generator, no photo textures.",
        texture="clapboard")
