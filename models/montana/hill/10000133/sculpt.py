#!/usr/bin/env python3
"""MANUAL bespoke: Kiwanis Meeting Hall, Beaver Creek Park, Havre (10000133), 1933.
Read nomination Section 7 text in full; Photos PDF is the NPS placeholder
(1 p., 'NRHP_PDF_Placeholder_Blurb'), so TEXT-ONLY, labeled.
Evidence: 24'4" wide x 38'4" long E-W single-story hall facing west to
Beaver Creek + 14'2" square kitchen extension at east end (boundary
152x124ft extending 50ft each elevation confirms ~52x24ft overall);
6:12 gable roof, wood shakes; walls halved lodgepole logs staggered
VERTICALLY inside/out; fenestration 3 paired 9-light S, 3 paired 4-light N,
2 paired 6-light E (kitchen awning), 2 paired 9-light W; centered 6-light
west door, 5-panel kitchen south door; yellow paint on all window/door/
fascia trim; concrete pier footings; shed-roof porch full length of west
elevation on 4 single posts with halved-log slab veneer, low half-wall of
split rough-hewn logs, stoop (plywood ramp in 2009 not modeled).
FOOTPRINT FLAG (MAJOR): ML polygon 21.7x15.8m long-axis N-S vs text
16.0x7.4m E-W - roughly double width and rotated; model is evidence form
centered on footprint centroid, E-W as nominated. Heights: eave 3.4m
single story + 6:12 pitch => ridge 5.26m; Overture ML 6.52/9.72 rejected.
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
 {'gersId':'5c7cd8f6-14d1-4350-ba03-cb0c90b123c5','version':4,
  'outline':[[-109.6645497,48.2938242],[-109.6645631,48.2936283],[-109.6643502,48.2936219],[-109.6643369,48.2938178],[-109.6645497,48.2938242]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "10000133", "5c7cd8f6-14d1-4350-ba03-cb0c90b123c5"
# x east, y north. Main hall x[-8,3.68] y+-3.71; kitchen x[3.68,8] y+-2.16
EAVE, RIDGE = 3.4, 5.26

def build():
    pts, b = footprint(GERS)
    B = Builder([[-9.8, -3.71], [8, -3.71], [8, 3.71], [-9.8, 3.71]]); g = B.g
    faces = {"south": ([-8, -3.71], [3.68, -3.71]), "north": ([3.68, 3.71], [-8, 3.71]),
             "west": ([-8, 3.71], [-8, -3.71]),
             "ks": ([3.68, -2.16], [8, -2.16]), "kn": ([8, 2.16], [3.68, 2.16]),
             "ke": ([8, -2.16], [8, 2.16]),
             "stepS": ([3.68, -3.71], [3.68, -2.16]), "stepN": ([3.68, 2.16], [3.68, 3.71])}
    heights = {"ks": 3.2, "kn": 3.2, "ke": 3.2}
    for name, seg in faces.items():
        h = heights.get(name, EAVE)
        B.wall(seg[0], seg[1], h, "wall", 0.35, 0)
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.03)          # concrete pier band
        B.strip(seg[0], seg[1], h-0.16, h, "accent", 0.10)      # yellow fascia
        # vertical halved-log slabs
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        n = int(L/0.30)
        for i in range(n):
            B.poly(seg[0], seg[1], (i+0.5)/n, 0.13,
                   [(-.5, 0.35), (.5, 0.35), (.5, h-0.16), (-.5, h-0.16)],
                   "roof", 0.045 if i % 2 else 0.075)
    # concrete piers
    for x in (-7.6, -3.5, 0.5, 3.4, 7.6):
        for y in (-3.5, 3.5) if x < 4 else (-1.95, 1.95):
            g.box("trim", [x, 0.18, -y], [0.45, 0.36, 0.45])
    # roofs: main 6:12 gable ridge E-W; kitchen lower gable; gable triangles
    B.gable(-8, 3.68, -3.71, 3.71, EAVE, RIDGE, axis="x", over=0.45, gable_mat="wall")
    B.gable(3.68, 8, -2.16, 2.16, 3.2, 4.28, axis="x", over=0.35, gable_mat="wall")
    def pair(seg, t, h0, h1, w=0.62):
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        for dt in (-0.36/L, 0.36/L):
            B.rect(seg[0], seg[1], t+dt, w, h0, h1, mat="accent", mullions=1)
    s, n_, w_, ke, ks = faces["south"], faces["north"], faces["west"], faces["ke"], faces["ks"]
    for x in (-5.6, -2.16, 1.28): pair(s, (x+8)/11.68, 1.15, 2.75)   # 3 paired 9-light S
    for x in (-5.6, -2.16, 1.28): pair(n_, (3.68-x)/11.68, 1.55, 2.65)  # 3 paired 4-light N
    for y in (-1.95, 1.95): pair(w_, (3.71-y)/7.42, 1.15, 2.75)      # 2 paired 9-light W
    for y in (-1.05, 1.05): pair(ke, (y+2.16)/4.32, 1.5, 2.6)        # kitchen E awning pairs
    B.door(w_[0], w_[1], 0.5, w=1.05, h0=0.35, h1=2.5, transom=False)  # centered W door
    B.door(ks[0], ks[1], 0.55, w=0.95, h0=0.35, h1=2.45, transom=False)  # kitchen S door
    # west shed porch: 4 posts, low split-log half-wall, shed roof
    for y in (-3.35, -1.12, 1.12, 3.35):
        B.column(-9.55, y, 0.35, 2.75, r=0.17, mat="wall", square=True)
    g.box("wall", [-9.62, 0.62, 0], [0.22, 0.55, 7.0])           # half-wall front
    for y in (-3.55, 3.55):
        g.box("wall", [-8.85, 0.62, -y], [1.7, 0.55, 0.22])      # half-wall sides
    B.roof_quad("roof", ([-8.0, -3.95], 3.25), ([-8.0, 3.95], 3.25),
                ([-9.95, 3.95], 2.72), ([-9.95, -3.95], 2.72))  # shed porch roof
    B.steps(w_[0], w_[1], 0.5, w=1.6, top=0.35, n=2)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Kiwanis Meeting Hall", GERS, B,
      [0.42, 0.30, 0.20, 1], [0.40, 0.33, 0.27, 1], [0.66, 0.60, 0.42, 1],
      EAVE, RIDGE,
      "Manual bespoke TEXT-ONLY (Photos PDF is NPS placeholder). From Section 7: 24'4x38'4 E-W hall + 14'2 sq kitchen east, 6:12 shake gable, vertical halved-log walls, exact paired-window counts per elevation, yellow trim, concrete piers, west shed porch on 4 posts with split-log half-wall. Eave 3.4/ridge 5.26m (Overture ML 6.52/9.72 rejected); ML footprint 21.7x15.8 N-S vs text 16x7.4 E-W - evidence form centered on centroid (major mismatch flagged). No generator, no photo textures.",
      texture="clapboard")
