#!/usr/bin/env python3
"""MANUAL bespoke model: Colburn House (87001813), Bozeman.

Sculpted from inventory PHYSICAL DESCRIPTION (.cache-nrhp-text/
87001813.txt) and Photos PDF p.1 viewed (front, caption p.2:
"607 West Lamme, looking N" => front faces south), NOT the generic
generator. No photo textures.
Evidence: detached 1.5-story brick-veneer frame house, T-shaped plan,
open flat-roofed full-width front porch (paired square columns added
c.1900s, balustrade infilled with beveled siding; former balcony
above removed except corner posts), symmetrical facade, central door
flanked by tripart windows (center cottage window, fixed leaded
transom, narrow 1/1 sashes), central cross-gable with double
round-headed glass door, gable roof (axis parallel to street) brown
asphalt shingles, two front gable dormers cut through eave line,
matching dormers on rear extension, fish-scale shingles in gable
ends, two brick chimneys (interior + exterior east wall).
FOOTPRINT MISMATCH FLAGGED: Overture/OSM rectangle 11.8x17.8m is a
plain rectangle; text says T-plan. Model sculpts the T inside the
footprint (full-width front block + narrower rear stem), so rear
footprint corners are empty. Text "rear, south extension" conflicts
with photo caption looking north; rear stem modeled north.
Heights: 1st floor to 4.1m eave, main ridge 7.5m (Overture 7.7m).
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
from manual_common import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'f01eda73-b841-4328-a6e8-156c75dae69e','version':1,
  'outline':[[-111.0455008,45.6814053],[-111.045349,45.6814065],[-111.0453518,45.6815672],[-111.0455035,45.6815659],[-111.0455008,45.6814053]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001813", "f01eda73-b841-4328-a6e8-156c75dae69e"
EAVE, RIDGE = 4.1, 7.5
# plan: x east, y north. Front (south) y=-8.9 porch, front block
# y -6.9..0.6, rear stem x -3.7..3.7, y 0.6..8.9. Width x -5.95..5.95.
X0, X1 = -5.95, 5.95
FY0, FY1 = -6.9, 0.6       # front block south/north walls
PY = -8.9                  # porch front
SX0, SX1, SY1 = -3.7, 3.7, 8.9

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def quad(mat, a, b, c, d):
        g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=4, v=2)
    def walls(rect, h=EAVE):
        x0, x1, y0, y1 = rect
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h, "wall", 0.0, 0.0, ref=[(x0 + x1) / 2, (y0 + y1) / 2])
            B.strip(a, b, 0.0, 0.65, "roof", 0.04, ref=[(x0 + x1) / 2, (y0 + y1) / 2])  # brick foundation band
    walls((X0, X1, FY0, FY1))
    walls((SX0, SX1, FY1 - 0.1, SY1))
    # main roof: side gable ridge E-W over front block
    ry = (FY0 + FY1) / 2
    quad("roof", ([X0 - .35, FY0 - .35], EAVE), ([X1 + .35, FY0 - .35], EAVE),
         ([X1 + .35, ry], RIDGE), ([X0 - .35, ry], RIDGE))
    quad("roof", ([X1 + .35, FY1 + .35], EAVE), ([X0 - .35, FY1 + .35], EAVE),
         ([X0 - .35, ry], RIDGE), ([X1 + .35, ry], RIDGE))
    for x in (X0, X1):  # fish-scale gable ends (roof mat = shingle)
        g.triangle("roof", P([x, FY0], EAVE), P([x, FY1], EAVE), P([x, ry], RIDGE))
    # rear stem roof: ridge N-S
    quad("roof", ([SX1 + .3, FY1], EAVE), ([SX1 + .3, SY1 + .3], EAVE),
         ([0, SY1 + .3], 6.9), ([0, FY1], 6.9))
    quad("roof", ([SX0 - .3, SY1 + .3], EAVE), ([SX0 - .3, FY1], EAVE),
         ([0, FY1], 6.9), ([0, SY1 + .3], 6.9))
    g.triangle("roof", P([SX0, SY1], EAVE), P([SX1, SY1], EAVE), P([0, SY1], 6.9))

    # central cross-gable on front (fish-scale), projecting to porch roof
    cg0, cg1, cgy = -1.65, 1.65, -7.05
    quad("roof", ([cg1, cgy], 4.55), ([cg1, ry], 4.55), ([0, ry], 7.15), ([0, cgy], 7.15))
    quad("roof", ([cg0, ry], 4.55), ([cg0, cgy], 4.55), ([0, cgy], 7.15), ([0, ry], 7.15))
    g.triangle("wall", P([cg0, cgy], 4.55), P([cg1, cgy], 4.55), P([0, cgy], 7.15))
    B.wall([cg0, cgy], [cg1, cgy], 4.55, "wall", 3.55, 0.0, ref=[0, 0])
    # double round-headed glass door in cross-gable (former balcony access)
    B.arch([cg0, cgy], [cg1, cgy], 0.5, 0.95, 4.0, 5.85, ref=[0, 0], mullion=True)
    # surviving balcony corner posts against facade
    for x in (-1.7, 1.7):
        g.box("trim", [x, 4.05, 7.15], [0.22, 1.15, 0.22])

    def gable_dormer(a, b, t, width=1.5, h0=3.55, h1=5.35, peak=6.05, depth=2.2):
        n, L = B.outward(a, b)
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        fx, fy = cx + n[0] * 0.12, cy + n[1] * 0.12
        fa = [fx - d[0] * width / 2, fy - d[1] * width / 2]
        fb = [fx + d[0] * width / 2, fy + d[1] * width / 2]
        ref = [cx - n[0] * 5, cy - n[1] * 5]
        B.wall(fa, fb, h1, "wall", h0, 0.0, ref=ref)
        g.triangle("wall", P(fa, h1), P(fb, h1), P([fx, fy], peak))
        for s in (-1, 1):
            p = [fx + d[0] * s * width / 2, fy + d[1] * s * width / 2]
            q = [p[0] - n[0] * depth, p[1] - n[1] * depth]
            quad("wall", (p, h0), (q, h0 + 0.5), (q, peak - 0.25), (p, h1))
            quad("roof", (p, h1), ([fx, fy], peak),
                 ([fx - n[0] * depth, fy - n[1] * depth], peak - 0.25),
                 (q, peak - 0.55))
        B.window(fa, fb, 0.5, 0.85, h0 + 0.35, h1 - 0.15, ref=ref, mullions=1)

    front = ([X0, FY0], [X1, FY0])
    gable_dormer(front[0], front[1], 0.185)
    gable_dormer(front[0], front[1], 0.815)
    # matching dormers on rear stem east/west slopes (inferred placement)
    gable_dormer([SX1, 2.2], [SX1, 7.6], 0.5)
    gable_dormer([SX0, 7.6], [SX0, 2.2], 0.5)

    # ---- front porch: flat roof, paired square columns, solid balustrade
    g.box("roof", [0, 3.72, -(PY + FY0) / 2], [X1 - X0 + 0.5, 0.22, FY0 - PY + 0.45])
    g.box("trim", [0, 3.5, -(PY - 0.05)], [X1 - X0 + 0.5, 0.24, 0.18])  # porch frieze
    g.box("trim", [0, 0.62, -(PY + FY0) / 2], [X1 - X0, 0.16, FY0 - PY])  # porch floor
    for x in (-5.55, -3.35, -1.15, 1.15, 3.35, 5.55):
        for dx in (-0.17, 0.17):  # paired square columns
            g.box("trim", [x + dx, (0.7 + 3.5) / 2, -(PY + 0.28)], [0.2, 3.5 - 0.7, 0.2])
    # solid balustrade infill (beveled siding) between column groups
    for x0, x1 in [(-5.55, -1.15), (1.15, 5.55)]:
        g.box("wall", [(x0 + x1) / 2, 1.15, -(PY + 0.28)], [x1 - x0, 0.95, 0.12])
        g.box("trim", [(x0 + x1) / 2, 1.68, -(PY + 0.28)], [x1 - x0, 0.12, 0.2])
    B.steps([X0, PY], [X1, PY], 0.5, w=2.0, top=0.62, nsteps=3, ref=[0, 0])

    # central door + tripart windows flanking
    B.door(front[0], front[1], 0.5, w=1.05, h0=0.7, h1=2.95, transom_h=0.35, ref=[0, 0])
    for t in (0.205, 0.795):
        B.window(front[0], front[1], t, 1.35, 1.15, 2.75, ref=[0, 0])          # cottage window
        B.window(front[0], front[1], t, 1.35, 2.82, 3.22, ref=[0, 0])          # leaded transom
        n, L = B.outward(front[0], front[1], ref=[0, 0])
        for s in (-1, 1):                                                       # narrow sashes
            B.window(front[0], front[1], t + s * 1.05 / L, 0.55, 1.15, 3.22, ref=[0, 0])
    # side windows front block + rear stem; rear door/windows
    for a, b, ts in [([X1, FY0], [X1, FY1], [0.3, 0.72]),
                     ([X0, FY1], [X0, FY0], [0.3, 0.72]),
                     ([SX1, FY1], [SX1, SY1], [0.18, 0.82]),
                     ([SX0, SY1], [SX0, FY1], [0.18, 0.82])]:
        for t in ts:
            B.window(a, b, t, 0.95, 1.25, 2.95, ref=[0, 2])
    B.door([SX1, SY1], [SX0, SY1], 0.32, w=1.0, h0=0.35, h1=2.5, ref=[0, 2])
    B.window([SX1, SY1], [SX0, SY1], 0.72, 0.95, 1.25, 2.95, ref=[0, 2])
    B.window([SX1, SY1], [SX0, SY1], 0.5, 0.8, 4.6, 5.7, ref=[0, 2])  # gable window
    B.steps([SX1, SY1], [SX0, SY1], 0.32, w=1.6, top=0.35, nsteps=2, ref=[0, 2])
    # chimneys: interior near ridge + exterior east wall
    g.box("wall", [2.6, 6.4, -ry], [0.75, 3.4, 0.75])
    g.box("trim", [2.6, 8.15, -ry], [0.95, 0.18, 0.95])
    g.box("wall", [X1 + 0.32, 3.6, -(-1.2)], [0.65, 7.2, 0.95])
    g.box("trim", [X1 + 0.32, 7.28, 1.2], [0.85, 0.18, 1.15])
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "Colburn House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.52, 0.33, 0.26, 1],   # brick veneer
             "roofColor": [0.36, 0.27, 0.20, 1],   # brown asphalt shingles
             "accentColor": [0.18, 0.22, 0.26, 1],
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from inventory physical description + Photos PDF p.1 (looking north, front south); 1.5-story brick, eave 4.1m, ridge 7.5m (Overture 7.7m). T-plan sculpted inside rectangular footprint - mismatch flagged. No generic generator, no photo textures."}
    print(write_model(model, B))

if __name__ == "__main__":
    main()
