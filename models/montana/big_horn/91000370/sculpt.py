#!/usr/bin/env python3
"""MANUAL bespoke model: Ebeling, William, House (91000370), Hardin.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3 viewed
(front facing east p.1 = camera west of house, so front is the WEST
elevation; rear facing west p.3; cache-first), NOT the generic
generator. No photo textures.
Evidence: 1914 one-story Craftsman residence, simple rectangular
dwelling sided with rusticated cast-stone concrete blocks, end-gable
roof asphalt shingles (wood originally), wide gabled porch centred on
front elevation supported by smooth square-section concrete-block
columns with simple flared capitals contrasting ashlar-faced porch
base, gable ends of house and porch clapboard with knee-braced
brackets, ornamental exposed rafters at eaves, centrally located brick
chimney with corbelled top, 1/1 double-hung windows, small three-light
sash in porch gable end, north half of porch glazed / south half
screened, small rear addition hardboard siding. Photo p.1: porch spans
most of front width under its own lower gable, large glazed/screened
panels either side of centre door, main gable rises behind, block side
walls; p.3 rear: steep roof, rear gable clapboard, low shed-roof rear
addition, block walls.
Footprint: ML rectangle 12.71 (E-W) x 10.23m (N-S) used as-is, split
porch x[-6.4,-3.85] / main x[-3.85,4.55] / rear addition x[4.55,6.4]
(interpretation). Heights: ML height 4.27m; eave 3.35, ridge 7.45 by
photo pitch over 10.23m width (generic total 7.92 incl. chimney).
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
Front = west (-x).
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'d4aa69b6-5e9f-4a3a-a6bf-499705f62242','version':4,
  'outline':[[-107.6092773,45.7355233],[-107.6094409,45.7355212],[-107.6094384,45.7354287],[-107.6092749,45.7354308],[-107.6092773,45.7355233]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "91000370", "d4aa69b6-5e9f-4a3a-a6bf-499705f62242"
EAVE, RIDGE = 3.35, 7.45
Y0, Y1 = -5.12, 5.12

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def box_walls(x0, x1, y0, y1, h0, h1, mat="wall"):
        ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref
    def gable_roof(x0, x1, y0, y1, eave, top, over=0.55, gmat="trim"):
        # ridge E-W; gable triangles clapboard (trim tone vs block walls)
        ry = (y0 + y1) / 2
        g.quad("roof", P([x0 - over, y0 - over], eave), P([x1 + over, y0 - over], eave),
               P([x1 + over, ry], top), P([x0 - over, ry], top), u=5, v=2)
        g.quad("roof", P([x1 + over, y1 + over], eave), P([x0 - over, y1 + over], eave),
               P([x0 - over, ry], top), P([x1 + over, ry], top), u=5, v=2)
        for x in (x0, x1):
            g.triangle(gmat, P([x, y0], eave), P([x, y1], eave), P([x, ry], top))
        # bargeboards along gable slopes (trim strips)
        for x in (x0 - over + 0.06, x1 + over - 0.06):
            for s in (-1, 1):
                g.quad("trim", P([x, ry], top - 0.02), P([x, s * (abs(y0) + over)], eave - 0.05),
                       P([x, s * (abs(y0) + over)], eave - 0.30), P([x, ry], top - 0.30), u=3, v=1)
    def knee_brace(x, y, s):
        # diagonal bracket under gable eave corner: thin rotated quad strip
        g.quad("trim", P([x, y], 2.72), P([x, y - s * 0.62], 3.38),
               P([x, y - s * 0.62], 3.24), P([x, y], 2.58), u=1, v=1)

    # ================= main block: rusticated cast-stone blocks =================
    MX0, MX1 = -3.85, 4.55
    box_walls(MX0, MX1, Y0, Y1, 0, 0.45, "roof")                 # concrete foundation
    refM = box_walls(MX0, MX1, Y0, Y1, 0.45, EAVE)
    gable_roof(MX0, MX1, Y0, Y1, EAVE, RIDGE)
    # exposed rafter tails along north/south eaves
    for s in (-1, 1):
        for i in range(11):
            x = MX0 + 0.35 + i * 0.80
            g.box("trim", [x, EAVE - 0.14, -s * (abs(Y0) + 0.26)], [0.10, 0.13, 0.52])
    knee_brace(MX0 - 0.42, Y1 + 0.30, 1); knee_brace(MX0 - 0.42, Y0 - 0.30, -1)
    knee_brace(MX1 + 0.42, Y1 + 0.30, 1); knee_brace(MX1 + 0.42, Y0 - 0.30, -1)
    # central brick chimney, corbelled top (roof mat = dark brick tone)
    g.box("roof", [0.35, RIDGE - 0.25, 0], [0.72, 2.1, 0.72])
    g.box("roof", [0.35, RIDGE + 0.72, 0], [0.92, 0.22, 0.92])
    g.box("trim", [0.35, RIDGE + 0.90, 0], [0.80, 0.14, 0.80])
    # side windows 1/1 (counts inference; photo shows block side walls)
    for s, a, b in ((1, [MX0, Y1], [MX1, Y1]), (-1, [MX1, Y0], [MX0, Y0])):
        for t in (0.24, 0.52, 0.80):
            B.window(a, b, t, 0.95, 1.15, 2.75, ref=refM)
    # rear (east) wall window + small gable vent window (photo p.3)
    B.window([MX1, Y0], [MX1, Y1], 0.32, 0.95, 1.15, 2.75, ref=refM)
    B.window([MX1, Y0], [MX1, Y1], 0.5, 0.85, 4.7, 5.6, mullions=2, ref=refM)
    # front wall behind porch: door + flanking windows (seen through glazing)
    B.door([MX0, Y1], [MX0, Y0], 0.46, w=1.0, h0=0.5, h1=2.65, ref=refM)
    for t in (0.20, 0.74):
        B.window([MX0, Y1], [MX0, Y0], t, 1.15, 1.1, 2.7, ref=refM)

    # ================= wide gabled front porch (west) =================
    PX0, PX1, PY0, PY1 = -6.40, MX0, -4.05, 4.05
    box_walls(PX0, PX1, PY0, PY1, 0, 0.85, "wall")               # ashlar porch base
    refP = [(PX0 + PX1) / 2, 0]
    # glazed (north) / screened (south) front panels + centre door
    front = ([PX0, PY1], [PX0, PY0])                             # t: 0=N, 1=S
    B.window(front[0], front[1], 0.215, 2.95, 0.95, 2.72, mullions=2, ref=refP)
    B.window(front[0], front[1], 0.785, 2.95, 0.95, 2.72, mullions=2, ref=refP)
    B.door(front[0], front[1], 0.5, w=0.95, h0=0.45, h1=2.62, ref=refP)
    B.steps(front[0], front[1], 0.5, w=1.5, top=0.45, nsteps=2, ref=refP)
    # side glazed panels
    B.window([PX0, PY1], [PX1, PY1], 0.5, 1.9, 0.95, 2.72, mullions=1, ref=refP)
    B.window([PX1, PY0], [PX0, PY0], 0.5, 1.9, 0.95, 2.72, mullions=1, ref=refP)
    # smooth square concrete-block columns, flared capitals (corners + door)
    for (cx, cy) in [(PX0 - 0.04, PY1 - 0.18), (PX0 - 0.04, PY0 + 0.18),
                     (PX0 - 0.04, 0.62), (PX0 - 0.04, -0.62)]:
        g.box("trim", [cx, (0.85 + 2.95) / 2, -cy], [0.34, 2.10, 0.34])
        g.box("trim", [cx, 2.86, -cy], [0.52, 0.20, 0.52])       # flared capital
        g.box("trim", [cx, 0.95, -cy], [0.46, 0.18, 0.46])
    # porch gable roof, clapboard gable, three-light sash, knee braces
    gable_roof(PX0, PX1 + 0.7, PY0, PY1, 3.02, 5.55, over=0.45)
    B.window(front[0], front[1], 0.5, 1.05, 3.85, 4.45, mullions=2, ref=refP)
    knee_brace(PX0 - 0.32, PY1 + 0.22, 1); knee_brace(PX0 - 0.32, PY0 - 0.22, -1)
    for s in (-1, 1):  # porch exposed rafters
        for i in range(4):
            g.box("trim", [PX0 + 0.3 + i * 0.75, 2.90, -s * (abs(PY0) + 0.28)],
                  [0.11, 0.14, 0.6])

    # ================= small rear addition (hardboard, shed roof) =================
    AX0, AX1, AY0, AY1 = MX1, 6.40, -3.6, 2.2
    refA = box_walls(AX0, AX1, AY0, AY1, 0, 2.55, "trim")        # hardboard tone
    g.quad("roof", P([AX0 - 0.25, AY0 - 0.3], 3.15), P([AX1 + 0.35, AY0 - 0.3], 2.62),
           P([AX1 + 0.35, AY1 + 0.3], 2.62), P([AX0 - 0.25, AY1 + 0.3], 3.15), u=3, v=1)
    B.window([AX1, AY0], [AX1, AY1], 0.5, 0.9, 1.1, 2.25, ref=refA)
    B.door([AX0, AY0], [AX1, AY0], 0.55, w=0.9, h0=0.2, h1=2.25, ref=refA)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("ashlar")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Ebeling, William, House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.66, 0.62, 0.56, 1],    # rusticated cast stone (tone inference)
             "roofColor": [0.32, 0.29, 0.27, 1],    # asphalt shingles
             "accentColor": [0.16, 0.20, 0.24, 1],
             "eaveHeightM": EAVE, "totalHeightM": RIDGE + 0.97,
             "heightNote": "Manual model from nomination S7+photos pp.1,3; ML footprint 12.71x10.23m split porch/main/rear addition; eave 3.35/ridge 7.45m by photo pitch (ML height 4.27m)."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
