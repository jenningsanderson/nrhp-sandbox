#!/usr/bin/env python3
"""MANUAL bespoke: Kruse, Billy, Cabin, Polebridge vicinity (100007131), 1925.
NPS Text+Photos PDFs both returned the 1965-byte not-digitized placeholder
PNG (fetched sequentially 2026-12-17); sculpted from Whitefish Pilot summary
of the nomination (single-pen, locally available timber, small log addition,
well-crafted square notching, entry on an eave wall, original 16x18ft,
hand-peeled larch logs stacked 13 high on gable ends, 8-ft main ceilings,
stair to second floor, well-chinked walls, steep gables - Historic Montana)
and the Historic Montana photo viewed: dark horizontal logs with protruding
square-notched corners, dark board gable triangle with attic window,
offset ground window in gable end, steep dark corrugated-metal gable roof,
stovepipe through slope, eave-side door beside a screened lean-to addition
(board lower wall, screen upper, shed metal roof continuing the slope).
FOOTPRINT FLAG (MAJOR): ML polygon 21.9x17.6m is ~12x the cabin area;
model is evidence form 5.49x4.88m + lean-to centered on footprint centroid,
ridge along ML long axis (109deg, orientation inferred, flagged).
Heights: eave 2.9m (8ft ceiling + plate), ridge 5.5m steep pitch by photo;
Overture ML 3.08m is eave-ish only, rejected as total.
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
 {'gersId':'b0ed7afa-fa8c-4f70-b2b7-f19bee9ace50','version':4,
  'outline':[[-114.455135,48.943686],[-114.454908,48.943738],[-114.455007,48.943925],[-114.455234,48.943873],[-114.455135,48.943686]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100007131", "b0ed7afa-fa8c-4f70-b2b7-f19bee9ace50"
A = math.radians(109)
EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V, EAVE, RIDGE = 2.74, 2.44, 2.9, 5.5   # u along ridge (18ft), v across (16ft)

def build():
    pts, b = footprint(GERS)
    B = Builder([T(-U, -V), T(U, -V), T(U, V), T(-U, V)]); g = B.g
    faces = {"eaveS": S(-U, -V, U, -V), "gableE": S(U, -V, U, V),
             "eaveN": S(U, V, -U, V), "gableW": S(-U, V, -U, -V)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.15, 0)
        B.strip(seg[0], seg[1], 0, 0.18, "trim", 0.05)       # stone/log sill base
        # horizontal log courses (13 to eave), alternating relief
        for i in range(12):
            h0 = 0.18 + i*0.227
            B.strip(seg[0], seg[1], h0, h0+0.13, "roof", 0.055 if i % 2 else 0.085)
    # square-notched corner log ends, alternating direction per course
    for cu, cv in [(-U, -V), (U, -V), (U, V), (-U, V)]:
        for i in range(12):
            h = 0.29 + i*0.227
            du, dv = (0.34, 0.20) if i % 2 else (0.20, 0.34)
            c = T(cu, cv)
            g.box("wall", [c[0], h, -c[1]], [du, 0.17, dv], yaw=-A)
    # steep gable roof, overhangs; dark board gable triangles
    o = 0.38
    for sgn in (1, -1):
        B.roof_quad("roof", (T(-U-o, sgn*(V+o)), EAVE), (T(U+o, sgn*(V+o)), EAVE),
                    (T(U+o, 0), RIDGE), (T(-U-o, 0), RIDGE))
    for u in (-U, U):
        g.triangle("roof", P(T(u, -V), EAVE), P(T(u, V), EAVE), P(T(u, 0), RIDGE))
    # gable-end windows (photo): attic + offset ground, west gable; east plainer
    gw, ge = faces["gableW"], faces["gableE"]
    B.rect(gw[0], gw[1], 0.42, 0.85, 1.05, 2.15, mat="accent", mullions=1)
    B.rect(ge[0], ge[1], 0.5, 0.8, 1.1, 2.1, mat="accent", mullions=1)
    # attic windows in gable triangles (flat polys on gable plane)
    for seg, t in [(gw, 0.5), (ge, 0.5)]:
        B.poly(seg[0], seg[1], t, 0.95, [(-.5, 3.7), (.5, 3.7), (.5, 4.7), (-.5, 4.7)],
               "trim", 0.06)
        B.poly(seg[0], seg[1], t, 0.62, [(-.5, 3.8), (.5, 3.8), (.5, 4.6), (-.5, 4.6)],
               "accent", 0.09)
    # eave-side entry (photo, north eave near west gable) + screened lean-to
    en = faces["eaveN"]  # u U -> -U
    B.door(en[0], en[1], (U-(-1.95))/(2*U), w=0.92, h0=0.18, h1=2.25, transom=False)
    # lean-to addition along north eave, u[-1.25,U], v[V,V+1.95]
    add = {"outer": S(U, V+1.95, -1.25, V+1.95), "endE": S(U, V, U, V+1.95),
           "endW": S(-1.25, V+1.95, -1.25, V)}
    for seg in add.values():
        B.wall(seg[0], seg[1], 1.05, "wall", 0.1, 0)          # board lower wall
        B.strip(seg[0], seg[1], 1.05, 2.2, "accent", 0.02)    # screen upper
        B.strip(seg[0], seg[1], 2.2, 2.32, "wall", 0.05)
    B.roof_quad("roof", (T(-1.45, V-0.1), 3.35), (T(U+0.25, V-0.1), 3.35),
                (T(U+0.25, V+2.2), 2.32), (T(-1.45, V+2.2), 2.32))  # shed metal roof
    for u in (-1.25, 0.7, U):
        c = T(u, V+1.95); B.column(c[0], c[1], 0.1, 2.3, r=0.09, mat="wall", square=True)
    for u in (-0.4, 0.7, 1.8):  # screen mullions on lean-to outer face
        B.poly(add["outer"][0], add["outer"][1], (U-u)/(U+1.25), 0.09,
               [(-.5, 1.05), (.5, 1.05), (.5, 2.2), (-.5, 2.2)], "wall", 0.06)
    B.poly(en[0], en[1], (U-(-1.95))/(2*U), 0.8,
           [(-.5, 0.25), (.5, 0.25), (.5, 2.2), (-.5, 2.2)], "wall", 0.10)  # red-brown door
    # south eave windows (inferred, unseen)
    es = faces["eaveS"]
    for u in (-1.5, 1.2):
        B.rect(es[0], es[1], (u+U)/(2*U), 0.85, 1.1, 2.1, mat="accent", mullions=1)
    # stovepipe through north slope near ridge (photo)
    c = T(0.55, 0.85)
    g.cylinder("accent", [c[0], 4.55, -c[1]], 0.11, 1.15, segments=10)
    g.cylinder("trim", [c[0], 5.68, -c[1]], 0.17, 0.10, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Kruse, Billy, Cabin", GERS, B,
      [0.36, 0.26, 0.18, 1], [0.23, 0.22, 0.21, 1], [0.28, 0.30, 0.31, 1],
      EAVE, RIDGE,
      "Manual bespoke. NPS text/photos PDFs not digitized (placeholder); from nomination summary (16x18ft single-pen, square-notched hand-peeled larch logs, eave-wall entry, small log addition) + Historic Montana photo. Steep corrugated-metal gable, board gables, attic windows, screened lean-to addition, stovepipe. Eave 2.9/ridge 5.5m; ML footprint 21.9x17.6m ~12x cabin area - evidence form centered on centroid, ridge along ML axis (major mismatch flagged). No generator, no photo textures.",
      texture="clapboard")
