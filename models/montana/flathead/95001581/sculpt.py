#!/usr/bin/env python3
"""MANUAL bespoke: West Entrance Station (95001581), Glacier NP, 1941.
Read S7 (incl. continuation description) + Photos pp.1,3,5 exterior
(captions 2,4,6; interiors pp.7,9,11 viewed, not modeled).
Evidence: single-story, central original checking room faced coursed native
stone, two 1963 board-and-batten checking rooms at either extreme under the
original roof ~5ft behind south posts, log-frame gable roof extending 16ft
to either side sheltering vehicle bays, pairs of 13in log posts, wood
shingles, central stone chimney, exposed purlin/rafter ends, large
single-light window S+N of central room with 'West Entrance' sign above,
pair of 3-light casements + doors in side elevations, end-room 1-light
windows mirroring central, dark-brown stained wood.
Photo p.3 (facing N): long low hipped-end shingle roof, stone centre with
sign board, open vehicle bays, end booths, oval planting island (landscape,
not modeled). Footprint 14.3x5.6m long axis WNW-ESE fits roof extent well.
Eave 3.2m (manifest overture-floors), ridge 4.5m, chimney 5.05m.
Local: u along station (ESE), v north.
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
 {'gersId':'cf0ac32a-bfb8-47f8-9294-265bcb86f37d','version':2,
  'outline':[[-113.9875463,48.5064184],[-113.9877316,48.5064563],[-113.987738,48.5064425],[-113.9877607,48.5063938],[-113.9875754,48.5063559],[-113.9875547,48.5064004],[-113.9875463,48.5064184]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95001581", "cf0ac32a-bfb8-47f8-9294-265bcb86f37d"
EU = (0.985, 0.170); EV = (-0.170, 0.985); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0.0, 0.0)
    def W(seg, h, mat="wall", h0=0.0, off=0.0):
        B.wall(T(seg[0], seg[1]), T(seg[2], seg[3]), h, mat, h0, off)
    def R(seg, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def D(seg, t, w=0.95, h0=0.12, h1=2.25):
        B.door(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w=w, h0=h0, h1=h1, transom=False)
    def BOX(u0, u1, v0, v1, h0, h1, mat="wall"):
        cc = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [cc[0], (h0+h1)/2, -cc[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def QUAD(p, mat="roof"):
        B.roof_quad(mat, (T(p[0][0], p[0][1]), p[0][2]), (T(p[1][0], p[1][1]), p[1][2]),
                    (T(p[2][0], p[2][1]), p[2][2]), (T(p[3][0], p[3][1]), p[3][2]))
    def TRI(p, mat="roof"):
        g.triangle(mat, P(T(p[0][0], p[0][1]), p[0][2]), P(T(p[1][0], p[1][1]), p[1][2]),
                   P(T(p[2][0], p[2][1]), p[2][2]))

    EAVE, RIDGE = 3.2, 4.5
    # central stone checking room
    C = {"S": (-2.2, -2.0, 2.2, -2.0), "N": (2.2, 2.0, -2.2, 2.0),
         "E": (2.2, -2.0, 2.2, 2.0), "W": (-2.2, 2.0, -2.2, -2.0)}
    for seg in C.values():
        W(seg, 3.0); W(seg, 0.4, "trim", 0, 0.06)          # stone-face foundation
    for key in ("S", "N"):
        R(C[key], 0.5, 2.3, 1.05, 2.45, mull=0)            # large single-light window
        R(C[key], 0.5, 2.7, 2.58, 2.92, mat="trim", trim=False)
        R(C[key], 0.5, 2.45, 2.64, 2.86, mat="accent", trim=False)  # sign board, no lettering
        R(C[key], 0.5, 2.5, 0.92, 1.02, mat="trim", trim=False)    # stone sill/lintel line
    for key in ("E", "W"):
        D(C[key], 0.5)                                     # side entry doors
        for t in (0.18, 0.82):
            R(C[key], t, 0.85, 1.25, 2.35, mull=1)         # 3-light casement pair
    # 1963 end checking rooms, board-and-batten (dark accent), set back south
    for sgn in (-1, 1):
        u0, u1 = (5.1, 7.55) if sgn > 0 else (-7.55, -5.1)
        room = {"S": (u0, -1.05, u1, -1.05), "N": (u1, 1.95, u0, 1.95),
                "E": (u1, -1.05, u1, 1.95), "W": (u0, 1.95, u0, -1.05)}
        for seg in room.values():
            W(seg, 2.95, "accent"); W(seg, 0.35, "trim", 0, 0.04)
        R(room["S"], 0.5, 1.7, 1.1, 2.4, mull=1)
        R(room["N"], 0.5, 1.7, 1.1, 2.4, mull=1)
        outer = room["E"] if sgn > 0 else room["W"]
        R(outer, 0.45, 1.5, 1.15, 2.35, mull=2)            # sliding + fixed side windows
        inner = room["W"] if sgn > 0 else room["E"]
        D(inner, 0.5, w=0.9, h1=2.2)
        # board-and-batten verticals on south face
        for i in range(7):
            R(room["S"], (i+0.5)/7, 0.09, 0.35, 2.95, mat="wall", trim=False)
    # pairs of 13-inch log posts carrying roof over vehicle bays
    for u in (-4.85, -2.55, 2.55, 4.85):
        for v in (-2.35, 2.35):
            cc = T(u, v); B.column(cc[0], cc[1], 0, EAVE, r=0.165, mat="accent")
            BOX(u-0.28, u+0.28, v-0.28, v+0.28, 0, 0.3, "trim")   # stone pier foot
    # log beams under eaves, south + north
    BOX(-7.9, 7.9, -2.5, -2.2, EAVE-0.28, EAVE, "accent")
    BOX(-7.9, 7.9, 2.2, 2.5, EAVE-0.28, EAVE, "accent")
    # broad shingle roof, hipped ends (photo p.3), ridge along u
    QUAD([(-8.35, -3.05, EAVE), (8.35, -3.05, EAVE), (6.7, 0, RIDGE), (-6.7, 0, RIDGE)])
    QUAD([(8.35, 3.05, EAVE), (-8.35, 3.05, EAVE), (-6.7, 0, RIDGE), (6.7, 0, RIDGE)])
    TRI([(8.35, -3.05, EAVE), (8.35, 3.05, EAVE), (6.7, 0, RIDGE)])
    TRI([(-8.35, 3.05, EAVE), (-8.35, -3.05, EAVE), (-6.7, 0, RIDGE)])
    # exposed purlin/rafter ends under south + north eaves
    for i in range(21):
        u = -7.8 + i * 0.78
        for v in (-2.85, 2.85):
            BOX(u-0.06, u+0.06, v-0.3, v+0.3, EAVE-0.2, EAVE-0.06, "accent")
    # central stone-faced chimney
    BOX(-0.42, 0.42, -0.42, 0.42, RIDGE-0.7, 5.05, "wall")
    BOX(-0.52, 0.52, -0.52, 0.52, 4.88, 5.05, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "West Entrance Station", GERS, B,
        [0.62, 0.55, 0.47, 1], [0.38, 0.33, 0.28, 1], [0.23, 0.16, 0.11, 1], 3.2, 5.05,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Central coursed-stone checking room, "
        "1963 board-and-batten end rooms set back south, open vehicle bays on pairs of 13in log "
        "posts, broad hipped-end wood-shingle roof, exposed purlin ends, stone chimney, sign "
        "boards without lettering. Eave 3.2m ridge 4.5m chimney 5.05m. Footprint 14.3x5.6m fits "
        "roof extent. Oval planting/flagpole landscape excluded. No generator, no photo textures.",
        texture="stone")
