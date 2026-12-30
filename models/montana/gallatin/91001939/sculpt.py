#!/usr/bin/env python3
"""MANUAL bespoke: Green, Jesse R., Homestead (91001939), main residence only.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8). Complex = 11 buildings +
4 structures; only the matched main residence is modeled, outbuildings flagged.
Evidence: 1914-15 one-story frame house, 1916 east wing/attic, horizontal
clapboard, simple cornerboards, 1-over-1 double-hung windows w/ simple
cornices, wood-shingle gable roof, central stovepipe, brick chimney (addition),
north front porch hipped roof on turned wooden columns, wooden deck, raised
steps, two paneled doors w/ upper windows onto porch, east elevation centered
window 1st+2nd stories, west single window offset south, south rear window
offset east, shingled shed-roof back porch on square 2x4 column, cellar door.
Photos: p.5 north elevation cross-gable (shingled gable) over east doors +
hipped porch; p.7 SW elevation shingled gable + attic window + wide window,
stovepipe + brick chimney; p.3 NE overview east windows + porch.
FOOTPRINT FLAG: Overture ML polygon is a 7.8x7.4m axis-aligned square -
too small/square for the ~11m-wide cross-gabled house + porches in photos,
and may be only part of (or another building in) the 15-resource complex.
Sculpted evidence form ~11x7m + porches, north front, depth matching polygon.
Heights: eave 3.2m (Overture ML 3.3), ridge 6.3m (placeholder total 6.27).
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
 {'gersId':'b7d3a2d3-e5ac-403f-b1a8-2027430cf30b','version':4,
  'outline':[[-111.369562,45.985225],[-111.369462,45.985225],[-111.369462,45.985292],[-111.369562,45.985292],[-111.369562,45.985225]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91001939", "b7d3a2d3-e5ac-403f-b1a8-2027430cf30b"
EAVE, RIDGE = 3.2, 6.3

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block x[-5.5,5.5] y[-3.5,3.5], north = +y front
    faces = {"north": ([-5.5,3.5],[5.5,3.5]), "east": ([5.5,3.5],[5.5,-3.5]),
             "south": ([5.5,-3.5],[-5.5,-3.5]), "west": ([-5.5,-3.5],[-5.5,3.5])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.35, 0)
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.05)          # concrete foundation
        B.strip(seg[0], seg[1], EAVE-0.14, EAVE, "trim", 0.07)  # frieze
    for x in (-5.5, 5.5):  # cornerboards
        for y in (-3.5, 3.5):
            B.box("trim", x-0.09, x+0.09, y-0.09, y+0.09, 0.35, EAVE)
    # main gable roof ridge E-W, gable ends shingled (roof mat) per photos
    B.gable(-5.5, 5.5, -3.5, 3.5, EAVE, RIDGE, axis="x", mat="roof", over=0.35, gable_mat="roof")
    # north cross-gable wing: text says 1916 east addition, but photo p.5
    # north elevation shows cross-gable on the viewer's right = west end
    # when looking south; photo governs placement, conflict flagged.
    # projecting bay x[-5.0,-0.7], front wall y=4.35, ridge N-S
    cw = {"front": ([-5.0,4.35],[-0.7,4.35]), "west": ([-5.0,3.5],[-5.0,4.35]),
          "east": ([-0.7,4.35],[-0.7,3.5])}
    for seg in cw.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.35, 0)
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.05)
    B.gable(-5.0, -0.7, 2.6, 4.35, EAVE, 5.9, axis="y", mat="roof", over=0.3, gable_mat="roof")
    # brick chimney near east-center ridge + central stovepipe (west)
    B.chimney(-2.6, 0.0, 4.6, 7.0, w=0.62, mat="accent")
    g.cylinder("accent", [2.2, 5.2, 0.6], 0.09, 1.7, segments=8)
    # --- north front (photo p.5): west window, two doors, east window ---
    n = faces["north"]
    def atx(x): return (x+5.5)/11.0
    B.rect(n[0], n[1], atx(3.9), 0.95, 1.05, 2.65, mullions=0)   # 1-over-1
    B.door(n[0], n[1], atx(0.7), w=0.95, h0=0.55, h1=2.55, transom=False)
    cf = cw["front"]
    def atc(x): return (x+5.0)/4.3
    B.door(cf[0], cf[1], atc(-2.15), w=0.95, h0=0.55, h1=2.55, transom=False)
    B.rect(cf[0], cf[1], atc(-3.95), 0.95, 1.05, 2.65, mullions=0)
    # --- hipped front porch across doors (photo p.5), turned columns ---
    B.box("trim", -5.1, 2.0, 3.5, 5.55, 0.32, 0.52)               # wooden deck
    for x in (-4.9, -3.0, -0.6, 1.8):
        B.column(x, 5.35, 0.52, 2.62, r=0.075)
    B.hip(-5.1, 2.0, 3.45, 5.55, 2.72, 3.55, inset=1.05, mat="roof", over=0.22)
    B.steps([-5.1,5.55],[2.0,5.55], 0.58, w=1.5, top=0.5, n=3)
    # --- west gable: centered window 1st + 2nd (attic) stories ---
    # (text assigns this to east elevation; mirrored per photo, flagged)
    w = faces["west"]
    B.rect(w[0], w[1], 0.5, 0.95, 1.05, 2.65, mullions=0)
    B.rect(w[0], w[1], 0.5, 0.7, 4.15, 5.05, mullions=0)          # attic, in shingled gable
    # --- east gable: single wide window offset south + attic (photo p.7) ---
    e = faces["east"]
    B.rect(e[0], e[1], 0.68, 1.5, 1.25, 2.45, mullions=1)         # wide window p.7
    B.rect(e[0], e[1], 0.5, 0.7, 4.15, 5.05, mullions=0)
    # --- south rear: window offset east, shed back porch, cellar door ---
    s = faces["south"]
    B.rect(s[0], s[1], 0.30, 0.95, 1.05, 2.65, mullions=0)        # t from east end
    B.door(s[0], s[1], 0.62, w=0.9, h0=0.5, h1=2.45, transom=False)
    B.box("trim", -2.6, 0.6, -5.15, -3.5, 0.3, 0.48)              # back deck
    B.column(-2.35, -4.95, 0.48, 2.45, r=0.09, square=True)       # square 2x4 column
    B.column(0.35, -4.95, 0.48, 2.45, r=0.09, square=True)
    # shed roof slab sloping down south
    g.quad("roof", P([-2.75,-3.45],2.95), P([0.75,-3.45],2.95),
           P([0.75,-5.3],2.5), P([-2.75,-5.3],2.5), u=3, v=1)
    B.rect(s[0], s[1], 0.85, 0.9, 0.12, 1.15, mat="accent", trim=True, mullions=0)  # cellar chute door
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Green, Jesse R., Homestead", GERS, B,
        [0.82,0.78,0.68,1],[0.38,0.33,0.28,1],[0.30,0.20,0.16,1], EAVE, 7.0,
        "Manual bespoke main residence only from S7+Photos pp.1,3,5,7 viewed. Clapboard 1-story + attic cross-gable, shingle gables, hipped north porch on turned columns, two porch doors, brick chimney + stovepipe, shed back porch. Eave 3.2m (Overture ML 3.3), ridge 6.3m, chimney 7.0m total. FOOTPRINT FLAG: ML square 7.8x7.4m too small for ~11m house+porches and complex has 11 buildings+4 structures not modeled. No generator, no photo textures.",
        texture="clapboard")
