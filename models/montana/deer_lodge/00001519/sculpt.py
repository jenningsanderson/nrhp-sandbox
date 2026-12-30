#!/usr/bin/env python3
"""MANUAL bespoke: Sheehan Boardinghouse (00001519), Anaconda, c.1904.
Read S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10; photo1 view NW,
photo2 rear view SE, photos3-5 garage - detached, not in GERS footprint,
not modeled, flagged).
Evidence: 2-story flat-roofed pressed-brick Western Commercial, concrete
foundation, detailed corbeled brick cornice + double-header belt course
defining parapet, two end-wall chimneys, flat/segmental relieving arches,
south (front) original hip-roofed porch across lower level (rectangular
wood columns, asphalt hip roof, lap-siding solid balustrade), main entrance
east side lower with 1-light transom, 5/1 cottage window west lower, four
1/1 windows evenly across second story front, east/west elevations seven
1/1 windows each (4 first, 3 second), north rear shed enclosed porch lower
+ centered second-story door with small shed-roofed balcony.
Photo p.1: porch open/glazed, large west window, door east; adjacent
gabled house at right is NOT subject. Rear balcony white railing (pp.3,7).
FOOTPRINT FLAG (MAJOR): Microsoft ML polygon merges boardinghouse with
adjacent house to east (and porch); model is brick block 9.6m wide along
west/south footprint edges, east portion left empty.
Heights: parapet 7.45, chimney 8.3 by photo proportion; Overture ML
6.46m low for 2 tall stories + cornice (flagged).
Local: u east along front, v north; origin SW corner of ML polygon.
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
 {'gersId':'63f71021-06de-47fb-b2b7-80e035173e72','version':4,
  'outline':[[-112.948371,46.127738],[-112.948412,46.127601],[-112.948226,46.127575],[-112.948194,46.127683],[-112.948247,46.127691],[-112.948244,46.1277],[-112.948286,46.127707],[-112.948281,46.127725],[-112.948371,46.127738]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "00001519", "63f71021-06de-47fb-b2b7-80e035173e72"
W, V0, V1, PARAPET = 9.6, 1.9, 15.3, 7.45

def build():
    pts, b = footprint(GERS)
    sw = pts[1]
    eu = [pts[2][0]-sw[0], pts[2][1]-sw[1]]; L = math.hypot(*eu); EU = (eu[0]/L, eu[1]/L)
    ev = [pts[0][0]-sw[0], pts[0][1]-sw[1]]; L = math.hypot(*ev); EV = (ev[0]/L, ev[1]/L)
    def T(u, v): return [sw[0]+u*EU[0]+v*EV[0], sw[1]+u*EU[1]+v*EV[1]]
    B = Builder(pts); B.c = T(W/2, (V0+V1)/2); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def face(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    faces = {"front": face(0, V0, W, V0), "east": face(W, V0, W, V1),
             "rear": face(W, V1, 0, V1), "west": face(0, V1, 0, V0)}
    for a, bb in faces.values():
        B.wall(a, bb, PARAPET-0.45, "wall")
        B.strip(a, bb, 0, 0.55, "trim", 0.05)              # concrete foundation
        B.strip(a, bb, 6.55, 6.72, "wall", 0.10)           # double-header belt course
        B.strip(a, bb, PARAPET-0.45, PARAPET-0.18, "wall", 0.16)  # corbelled cornice
        B.strip(a, bb, PARAPET-0.18, PARAPET, "wall", 0.08)       # parapet cap
    # corbel dentil row, front + sides
    for name in ("front", "east", "west"):
        a, bb = faces[name]; L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = int(L/0.45)
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.2, PARAPET-0.42, PARAPET-0.2, mat="wall", trim=False, mullions=0)
    # flat roof slab behind parapet
    g.quad("roof", P(T(0.25, V0+0.25), 7.12), P(T(W-0.25, V0+0.25), 7.12),
           P(T(W-0.25, V1-0.25), 7.12), P(T(0.25, V1-0.25), 7.12), u=5, v=7, normal=[0, 1, 0])
    def win(a, bb, t, w=0.95, h0=4.25, h1=6.35):
        B.rect(a, bb, t, w, h0, h1, mullions=0)
        B.rect(a, bb, t, w+0.3, h1+0.04, h1+0.22, mat="wall", trim=False, mullions=0)  # relieving arch band
    f = faces["front"]
    for u in (1.6, 3.9, 6.2, 8.4):       # four 1/1 across second story
        win(f[0], f[1], u/W)
    B.rect(f[0], f[1], 3.3/W, 1.7, 1.25, 2.75, mullions=2)   # 5/1 cottage window west
    B.door(f[0], f[1], 8.0/W, w=1.05, h0=0.5, h1=2.65, transom=True)  # main entrance east
    for name in ("east", "west"):        # seven windows each: 4 first, 3 second
        a, bb = faces[name]
        for v in (4.2, 7.2, 10.2, 13.2):
            t = (v-V0)/(V1-V0) if name == "east" else 1-(v-V0)/(V1-V0)
            win(a, bb, t, 0.9, 1.35, 3.0)
        for v in (5.7, 8.7, 11.7):
            t = (v-V0)/(V1-V0) if name == "east" else 1-(v-V0)/(V1-V0)
            win(a, bb, t, 0.9, 4.25, 6.35)
    # end-wall chimneys (east + west, mid-depth)
    box(0, 8.6, 0.75, 0.95, 5.5, 8.3, "wall"); box(W, 8.6, 0.75, 0.95, 5.5, 8.3, "wall")
    box(0, 8.6, 0.92, 1.12, 8.12, 8.3, "trim"); box(W, 8.6, 0.92, 1.12, 8.12, 8.3, "trim")
    # --- south hip-roofed porch across lower front
    box(W/2, V0/2, W, V0, 0, 0.45, "trim")                       # porch floor/foundation
    pf = face(0, 0.12, W, 0.12)
    B.wall(pf[0], pf[1], 1.18, "trim", 0.45, 0)                  # lap-siding solid balustrade
    for a, bb in [face(0, V0, 0, 0.12), face(W, 0.12, W, V0)]:
        B.wall(a, bb, 1.18, "trim", 0.45, 0)
    for u in (0.28, 3.25, 6.35, W-0.28):                         # rectangular wood columns
        box(u, 0.28, 0.2, 0.2, 0.45, 3.05, "trim")
    box(0.28, 1.0, 0.2, 0.2, 0.45, 3.05, "trim"); box(W-0.28, 1.0, 0.2, 0.2, 0.45, 3.05, "trim")
    # glazed porch bays between columns (photo p.1)
    B.rect(pf[0], pf[1], 1.7/W, 1.7, 1.3, 2.9, mullions=1)
    B.rect(pf[0], pf[1], 4.8/W, 2.2, 1.3, 2.9, mullions=1)
    B.door(pf[0], pf[1], 8.0/W, w=1.0, h0=0.45, h1=2.6, transom=False)
    # hip roof over porch
    def rq(a, bb, c, d): g.quad("roof", P(T(*a[:2]), a[2]), P(T(*bb[:2]), bb[2]),
                                 P(T(*c[:2]), c[2]), P(T(*d[:2]), d[2]), u=5, v=2)
    rq((-0.3, -0.25, 3.05), (W+0.3, -0.25, 3.05), (W-1.5, 1.05, 3.95), (1.5, 1.05, 3.95))
    rq((W+0.3, V0+0.15, 3.05), (-0.3, V0+0.15, 3.05), (1.5, 1.05, 3.95), (W-1.5, 1.05, 3.95))
    g.triangle("roof", P(T(W+0.3, -0.25), 3.05), P(T(W+0.3, V0+0.15), 3.05), P(T(W-1.5, 1.05), 3.95))
    g.triangle("roof", P(T(-0.3, V0+0.15), 3.05), P(T(-0.3, -0.25), 3.05), P(T(1.5, 1.05), 3.95))
    B.steps(pf[0], pf[1], 8.0/W, w=1.8, top=0.45, n=3)
    # --- north rear: shed enclosed porch lower + balcony at second-story door
    for a, bb in [face(1.0, V1+1.55, 8.6, V1+1.55), face(8.6, V1+1.55, 8.6, V1), face(1.0, V1, 1.0, V1+1.55)]:
        B.wall(a, bb, 2.75, "trim")
    rq((0.85, V1+1.75, 2.75), (8.75, V1+1.75, 2.75), (8.75, V1-0.1, 3.35), (0.85, V1-0.1, 3.35))
    rp = face(1.0, V1+1.55, 8.6, V1+1.55)
    for u in (2.6, 4.8, 7.0):
        B.rect(rp[0], rp[1], (u-1.0)/7.6, 1.25, 1.15, 2.45, mullions=1)
    r = faces["rear"]
    B.door(r[0], r[1], 1-4.8/W, w=1.0, h0=3.65, h1=5.85, transom=False)
    for u in (1.9, 7.7):
        win(r[0], r[1], 1-u/W, 0.9, 4.25, 6.35)
    box(4.8, V1+0.75, 2.5, 1.5, 3.5, 3.65, "trim")               # balcony platform
    for i in range(9):                                            # white railing (pp.3,7)
        box(3.7+i*0.275, V1+1.42, 0.06, 0.06, 3.65, 4.55, "trim")
    box(4.8, V1+1.42, 2.5, 0.08, 4.48, 4.58, "trim")
    box(3.62, V1+0.75, 0.12, 0.12, 0, 3.5, "trim"); box(5.98, V1+0.75, 0.12, 0.12, 0, 3.5, "trim")
    rq((3.75, V1+1.45, 6.05), (5.85, V1+1.45, 6.05), (5.85, V1-0.05, 6.45), (3.75, V1-0.05, 6.45))  # balcony shed hood
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Sheehan Boardinghouse", GERS, B,
      [0.56, 0.35, 0.27, 1], [0.30, 0.28, 0.27, 1], [0.15, 0.18, 0.20, 1],
      PARAPET, 8.3,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Pressed-brick 2-story "
      "flat roof, corbeled cornice/belt course, end-wall chimneys, hip-roofed south "
      "porch with columns and solid balustrade, 4 upper front windows, 7 windows "
      "each side, rear shed porch + railed balcony. Parapet 7.45/chimney 8.3 by "
      "photo proportion (ML height 6.46 low, flagged). ML footprint merges adjacent "
      "house east - model is 9.6m brick block only (major mismatch flagged); "
      "detached garage not in footprint, not modeled. No generator, no photo textures.",
      texture="brick")
