#!/usr/bin/env python3
"""MANUAL bespoke: Carnegie Public Library, Havre (86001934), 1914.
Read S7+continuation + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10).
Evidence: one story buff brick raised half story, rectangular Classical Revival,
40x60ft, main floor 12-15ft high raised ~6ft, 12 concrete steps to central
west entrance, pediment w/ slightly raking cornice, frieze raised letters
CARNEGIE PUBLIC LIBRARY, circular frieze motifs, 3 rows darker corbeled brick
below frieze on 3 sides, slightly projecting cornice, crenelated parapet w/
corbeled coping; front lower paired 4/1 windows, main four paired 8/1 windows
w/ 14-light transoms, wide concrete beltcourse encircling; south end 2 sets
4/1 basement, north similar + basement entrance NE; rear east stucco, plain,
6 basement + 8 upper 4/1 w/ arched lintels, basement entrance; exterior brick
chimney through eave (photos: two stacks, low hip roof behind parapet).
FOOTPRINT: OSM rectangle 18.6m front x 13.6m deep vs text 60x40ft
(18.3x12.2m) - fits, depth ~1.4m generous (flagged minor). West front = long
edge. Heights: parapet 7.15m, pediment 7.65m, hip ridge 7.95m, chimneys
8.45m from text 6ft raise + 12-15ft main floor + frieze/parapet and photo
proportion; Overture area-default 5.0m rejected (flagged).
Local: u N->S along west front, v inward E. Origin = front centre.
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
 {'gersId':'0a32b89c-7fc6-4ee5-b9d3-37693ae06357','version':1,
  'outline':[[-109.677092,48.549247],[-109.677275,48.549263],[-109.677308,48.549096],[-109.677125,48.54908],[-109.677092,48.549247]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86001934", "0a32b89c-7fc6-4ee5-b9d3-37693ae06357"
EU = (-0.134, -0.991); EV = (0.991, -0.134); ORIGIN = (-6.75, 0.9)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, D, PARAPET, TOTAL = 9.3, 13.6, 7.15, 8.45
YAW = math.atan2(-EU[1], EU[0])
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, D / 2))
    faces = {"front": S(-U, 0, U, 0), "south": S(U, 0, U, D),
             "rear": S(U, D, -U, D), "north": S(-U, D, -U, 0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], 6.55, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.06)             # concrete foundation
        B.strip(seg[0], seg[1], 1.78, 2.02, "trim", 0.12)          # wide beltcourse
        if name != "rear":
            for i in range(3):                                     # corbeled brick rows
                B.strip(seg[0], seg[1], 5.95 + i * 0.13, 6.06 + i * 0.13, "accent", 0.05 + i * 0.03)
        B.strip(seg[0], seg[1], 6.35, 6.62, "wall", 0.14)          # cornice
        B.strip(seg[0], seg[1], 6.62, PARAPET, "wall", 0.02)       # parapet
        B.strip(seg[0], seg[1], PARAPET - 0.12, PARAPET, "accent", 0.08)  # corbeled coping
    # crenellations (merlons) front + sides
    for name in ("front", "south", "north"):
        seg = faces[name]; L = 2 * U if name == "front" else D
        n = int(L / 1.55)
        for i in range(n):
            t = (i + 0.5) / n
            B.rect(seg[0], seg[1], t, 1.0, PARAPET, PARAPET + 0.18, mat="wall", trim=False, mullions=0)
    f = faces["front"]
    def at(u): return (u + U) / (2 * U)
    # paired window groups front: main 8/1 + transom, basement 4/1
    for gc in (-6.9, -3.45, 3.45, 6.9):
        for du in (-0.58, 0.58):
            B.rect(f[0], f[1], at(gc + du), 1.0, 2.75, 5.55, mullions=1)
            B.rect(f[0], f[1], at(gc + du), 1.0, 5.62, 5.92, mat="accent", trim=False, mullions=3)
            B.rect(f[0], f[1], at(gc + du), 1.0, 0.55, 1.68, mullions=1)
    # circular frieze motifs: corners + between window groups
    for u in (-8.55, -5.15, -1.7, 1.7, 5.15, 8.55):
        B.disc(f[0], f[1], at(u), 0.42, 6.18, mat="trim", ring=False, seg=12)
    for name in ("south", "north"):
        seg = faces[name]
        for v in (2.2, D - 2.2):
            B.disc(seg[0], seg[1], v / D if name == "south" else 1 - v / D,
                   0.42, 6.18, mat="trim", seg=12)
    # central entrance: door + infilled sidelight/transom, pediment, frieze panel
    B.door(f[0], f[1], 0.5, w=1.5, h0=1.83, h1=4.35, double=True, transom=True)
    B.rect(f[0], f[1], 0.5, 3.6, 6.02, 6.34, mat="trim", trim=False, mullions=0)  # lettered frieze
    a, bb, apex = T(-3.1, -0.18), T(3.1, -0.18), T(0, -0.18)
    g.triangle("wall", P(a, 6.62), P(bb, 6.62), P(apex, 7.65))
    a2, b2, ap2 = T(-3.1, 0.55), T(3.1, 0.55), T(0, 0.55)
    g.triangle("wall", P(b2, 6.62), P(a2, 6.62), P(ap2, 7.65))
    B.roof_quad("roof", (a, 6.66), (apex, 7.69), (ap2, 7.69), (a2, 6.66))
    B.roof_quad("roof", (apex, 7.69), (bb, 6.66), (b2, 6.66), (ap2, 7.69))
    B.steps(f[0], f[1], 0.5, w=2.6, top=1.83, n=7)                 # 12 concrete steps (grouped)
    for sgn in (-1, 1):                                            # stair cheek walls
        c = T(sgn * 1.45, -1.15)
        g.box("trim", [c[0], 0.85, -c[1]], [0.28, 1.7, 2.5], yaw=YAW)
    # side ends: upper windows + basement paired sets (photos pp.3,7)
    for name in ("south", "north"):
        seg = faces[name]
        for v in (3.4, 6.8, 10.2):
            t = v / D if name == "south" else 1 - v / D
            B.rect(seg[0], seg[1], t, 1.05, 3.7, 5.5, mullions=1)
        for gc in (3.9, 9.7):
            for dv in (-0.58, 0.58):
                v = gc + dv
                t = v / D if name == "south" else 1 - v / D
                B.rect(seg[0], seg[1], t, 1.0, 0.55, 1.68, mullions=1)
    # north basement entrance near NE corner (text)
    seg = faces["north"]; B.door(seg[0], seg[1], 1 - 11.6 / D, w=1.0, h0=0.1, h1=1.75, transom=False)
    # rear east: stucco overlay, 8 upper arched-lintel, 6 basement, door
    r = faces["rear"]
    B.strip(r[0], r[1], 0.35, 6.35, "trim", 0.035)
    for i in range(8):
        u = -7.9 + i * 2.26
        B.arch(r[0], r[1], (U - u) / (2 * U), 1.0, 3.55, 5.55)
    for i in range(6):
        u = -7.5 + i * 3.0
        if abs(u) < 1.6: continue
        B.rect(r[0], r[1], (U - u) / (2 * U), 1.05, 0.55, 1.68, mullions=1)
    B.door(r[0], r[1], 0.5, w=1.05, h0=0.1, h1=1.8, transom=False)
    # low hip roof behind parapet + two brick chimneys (photos pp.5,7,9)
    e = [T(-U + 0.45, 0.45), T(U - 0.45, 0.45), T(U - 0.45, D - 0.45), T(-U + 0.45, D - 0.45)]
    r0, r1 = T(-3.6, D / 2), T(3.6, D / 2)
    B.roof_quad("roof", (e[0], 6.7), (e[1], 6.7), (r1, 7.95), (r0, 7.95))
    B.roof_quad("roof", (e[2], 6.7), (e[3], 6.7), (r0, 7.95), (r1, 7.95))
    g.triangle("roof", P(e[1], 6.7), P(e[2], 6.7), P(r1, 7.95))
    g.triangle("roof", P(e[3], 6.7), P(e[0], 6.7), P(r0, 7.95))
    for u in (-5.6, 5.6):
        c = T(u, D - 2.4)
        g.box("wall", [c[0], 7.55, -c[1]], [0.85, 1.8, 0.85], yaw=YAW)
        g.box("trim", [c[0], TOTAL - 0.07, -c[1]], [1.0, 0.14, 1.0], yaw=YAW)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Carnegie Public Library", GERS, B,
      [0.76, 0.64, 0.44, 1], [0.38, 0.36, 0.34, 1], [0.42, 0.30, 0.20, 1], PARAPET, TOTAL,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Buff brick 60ft west front, raised half-story, paired windows, beltcourse, pediment+lettered frieze, crenelated parapet 7.15m, low hip ridge 7.95m, chimneys 8.45m (text 6ft+12-15ft; Overture default 5m rejected). Footprint 18.6x13.6m vs text 18.3x12.2m minor depth excess. No generator, no photo textures.",
      texture="brick")
