#!/usr/bin/env python3
"""MANUAL bespoke model: Thomas H. Burke House, Hardin (91000368).

Read Section 7 (.cache-nrhp-text/91000368.txt) + viewed Photos PDF
pp.1,3,5,7 (NE front entry east, rear west, south, garage) and
captions. NOT the generic generator; no photo textures.
Evidence: 1.5-story Craftsman, wood frame on concrete foundation,
clapboard siding, side-gable wood-shingle roof with ornate verge
boards, brackets and exposed rafters, wood-shingle upper gable ends,
large gabled dormer centred on front (east) with shingle siding,
multi-light sash each side and four single-light sash front,
full-width front porch under main roof, river-cobble porch base with
dark mortar, north end of porch glazed 3/1 and 4/1, rest screened,
porch entry offset north highlighted by own small perpendicular
gable, polygonal first-floor bay at west end of south side with own
gable, central brick chimney corbelled Craftsman top. Contributing
garage at back of lot is a separate building, not in footprint,
omitted.
FOOTPRINT MISMATCH (flagged): ML footprint west strip
(x-6.49..-4.47, y-6.9..2.85) is not described in text/photos
(sculpted as low rear ell) and omits south bay/porch projection;
bay sculpted proud of south face per evidence. Heights from 1.5
stories + steep roof photo proportion; Overture ML superseded.
Plan coords x=east, y=north, footprint centroid origin.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'bc1395f3-e5ff-4823-8685-15eb7281528f','version':4,
  'outline':[[-107.6109139,45.7345528],[-107.6109408,45.7345525],[-107.6109386,45.7344645],[-107.6107804,45.7344664],[-107.6107835,45.7345944],[-107.6109149,45.7345928],[-107.6109139,45.7345528]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "91000368", "bc1395f3-e5ff-4823-8685-15eb7281528f"
X0, X1, Y0, Y1 = -4.47, 5.85, -6.8, 7.36
EAVE, RIDGE = 3.4, 7.75

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0]+b[0])/2, (a[1]+b[1])/2]
            if (mid[0]-self.ref[0])*n[0] + (mid[1]-self.ref[1])*n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); C = [(X0+X1)/2, (Y0+Y1)/2]; B.ref = C
    faces = {"S": ([X0, Y0], [X1, Y0]), "N": ([X0, Y1], [X1, Y1]),
             "E": ([X1, Y0], [X1, Y1]), "W": ([X0, Y0], [X0, Y1])}
    for a, b in faces.values():
        B.wall(a, b, EAVE, "wall", 0.0, 0.0)
        B.strip(a, b, 0.0, 0.5, "roof", 0.06)  # concrete foundation
    # side-gable roof, ridge N-S, wide bracketed eaves, shingle gable ends
    B.gable(X0, X1, Y0, Y1, EAVE, RIDGE, axis="y", over=0.55, gable_mat="trim")
    for face in ("E", "W"):  # brackets / exposed rafter tails under eaves
        a, b = faces[face]
        for i in range(9):
            y = Y0 + 0.9 + i*1.55
            B.poly(a, b, (y-Y0)/(Y1-Y0), 0.14, [(-.5, 2.85), (.5, 2.85), (.5, 3.42), (-.5, 3.42)], "accent", 0.3)
    B.chimney(0.69, 0.5, 6.9, 8.45, w=0.72, mat="roof")  # central, corbelled top
    # low rear ell on footprint west strip (flagged, see docstring)
    B.ref = [-5.48, -2.0]
    for a, b in [([-6.49, -6.91], [-6.49, 2.85]), ([-6.49, 2.85], [X0, 2.85]),
                 ([-6.49, -6.91], [X0, -6.91])]:
        B.wall(a, b, 2.95, "wall", 0.0, 0.0)
    B.roof_quad("roof", ([-6.75, -7.1], 2.95), ([-6.75, 3.05], 2.95),
                ([X0+0.1, 3.05], 3.65), ([X0+0.1, -7.1], 3.65))  # shed roof
    for y in (-4.8, -1.6, 1.4):
        B.rect([-6.49, -6.91], [-6.49, 2.85], (y+6.91)/9.76, 0.85, 1.25, 2.45, mat="accent", mullions=0)
    B.ref = C
    # full-width east porch under main roof: cobble base, posts,
    # glazed north end, screened remainder, entry offset north
    PX = 5.92
    B.box("roof", PX-0.32, PX, Y0+0.15, Y1-0.15, 0.0, 0.92)      # cobble base E
    B.box("roof", 3.9, PX, Y1-0.45, Y1-0.15, 0.0, 0.92)          # return N
    B.box("roof", 3.9, PX, Y0+0.15, Y0+0.45, 0.0, 0.92)          # return S
    for y in (-6.3, -4.1, -1.9, 0.3, 2.5, 4.7, 6.85):
        B.column(PX-0.16, y, 0.92, EAVE, r=0.13, mat="accent", square=True)
    a, b = [PX, Y0], [PX, Y1]
    for y in (3.6, 5.15, 6.55):  # glazed north end, mullioned
        B.rect(a, b, (y-Y0)/(Y1-Y0), 1.35, 1.05, 3.15, mat="accent", mullions=2)
    for y in (-5.2, -3.0, -0.8, 1.4):  # screened remainder
        B.poly(a, b, (y-Y0)/(Y1-Y0), 1.95, [(-.5, 1.0), (.5, 1.0), (.5, 3.2), (-.5, 3.2)], "trim", 0.05)
        B.poly(a, b, (y-Y0)/(Y1-Y0), 1.95, [(-.5, 2.02), (.5, 2.02), (.5, 2.14), (-.5, 2.14)], "accent", 0.08)
    # entry offset north: door in porch back wall + small perpendicular gable
    B.ref = [2.0, 4.8]
    B.door([3.9, 3.6], [3.9, 6.0], 0.5, w=1.05, h0=0.92, h1=3.05, transom=False)
    B.ref = C
    B.gable(3.85, 6.35, 3.95, 5.65, 3.5, 4.65, axis="x", over=0.22, gable_mat="trim")
    B.steps(a, b, (4.8-Y0)/(Y1-Y0), w=1.7, top=0.92, n=3)
    # large central east dormer: shingle siding, 4 front sash, side sash
    B.box("trim", 2.15, 4.9, -2.45, 2.45, 3.3, 5.55)
    B.gable(2.15, 4.9, -2.45, 2.45, 5.55, 6.95, axis="x", over=0.28, gable_mat="trim")
    B.ref = [3.4, 0]
    for y in (-1.8, -0.6, 0.6, 1.8):
        B.rect([4.9, -2.45], [4.9, 2.45], (y+2.45)/4.9, 0.78, 3.95, 5.35, mat="accent", mullions=0)
    for y in (-2.45, 2.45):
        B.rect([2.15, y], [4.9, y], 0.55, 1.5, 4.1, 5.3, mat="accent", mullions=2)
    B.ref = C
    # polygonal bay, west end of south side, own gable
    BAY = [([-4.15, Y0], [-3.55, -7.85]), ([-3.55, -7.85], [-1.95, -7.85]),
           ([-1.95, -7.85], [-1.35, Y0])]
    B.ref = [-2.75, -7.1]
    for a2, b2 in BAY:
        B.wall(a2, b2, 3.15, "wall", 0.0, 0.0)
        B.rect(a2, b2, 0.5, 0.85, 1.15, 2.7, mat="accent", mullions=0)
    B.gable(-4.15, -1.35, -7.95, Y0+0.15, 3.15, 4.55, axis="y", over=0.22, gable_mat="trim")
    B.ref = C
    # remaining windows: gable ends, west, east back wall
    def win(face, coord, h0, h1, w=0.88):
        a, b = faces[face]
        lo = a[0] if face in "SN" else a[1]; hi = b[0] if face in "SN" else b[1]
        B.rect(a, b, (coord-lo)/(hi-lo), w, h0, h1, mat="accent", mullions=0)
    for x in (-0.8, 2.2):
        win("N", x, 4.2, 5.5); win("S", x, 4.2, 5.5)
    for x in (-1.6, 2.9):
        win("N", x, 1.25, 2.75)
    win("S", 2.9, 1.25, 2.75); win("S", 0.4, 1.25, 2.75)
    for y in (4.9, 6.2):
        win("W", y, 1.25, 2.75)
    for y in (-4.6, -2.2, 0.2):
        win("E", y, 1.25, 2.75)  # porch back wall, screened section
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Burke, Thomas H., House", GERS, build(),
                [0.88, 0.86, 0.80, 1],    # white clapboard (photo)
                [0.34, 0.30, 0.26, 1],    # wood-shingle roof / cobble base
                [0.20, 0.24, 0.21, 1],    # dark sash / posts / chimney
                EAVE, 8.45,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7; "
                "FOOTPRINT MISMATCH: ML west strip undescribed in evidence "
                "(sculpted low rear ell), south bay sculpted proud; eave 3.4m/"
                "ridge 7.75m/chimney 8.45m from 1.5 stories + photo proportion; "
                "contributing garage separate, omitted.",
                texture="clapboard")
