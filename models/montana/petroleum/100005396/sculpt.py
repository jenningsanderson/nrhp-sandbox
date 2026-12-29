#!/usr/bin/env python3
"""MANUAL bespoke: Howard Lepper Memorial Hall (100005396), Flatwillow.
NPS Text/Photos PDFs returned 1965-byte PNG placeholder (not digitized,
2020 listing) - labeled gap. Evidence: Historic Montana sign text
(1921 hall, burned 1926, rebuilt bigger, finished 1929, Craftsman,
exterior stucco, stage centered on wide side, tin ceiling) + nomination
facade photo (viewed: long stucco facade, low hip metal roof with wide
eaves, projecting center entry vestibule with hip cap + double doors +
'FLATWILLOW HALL' sign, 3 tall multi-pane windows each side of entry,
white water-table band, exposed basement with small windows, steps) +
dusk photo (same, windows lit, 6-over-6-ish sash).
Principal facade WEST (long side, entry bump in footprint west center,
road in front photo). Footprint OSM 11.3 x 22.9m + west entry bump
4.0 x 5.0m matches photo proportions - used as-is. Eave 5.0 (manifest
area-default, consistent with tall hall windows+basement), hip ridge 7.7.
Match confidence low/provisional in manifest - identity flagged, though
footprint entry bump + proportions corroborate.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "100005396", "4db8229f-9d76-478f-96b8-64fa986d5645"
EAVE, RIDGE = 5.0, 7.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main hall: x -5.2..6.1 (E-W depth), y -11.3..11.6 (N-S length)
    X0, X1, Y0, Y1 = -5.2, 6.1, -11.3, 11.6
    faces = {"W": ([X0, Y1], [X0, Y0]), "E": ([X1, Y0], [X1, Y1]),
             "N": ([X1, Y1], [X0, Y1]), "S": ([X0, Y0], [X1, Y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.95, "roof", 0.04)       # basement
        B.strip(seg[0], seg[1], 0.95, 1.18, "trim", 0.08)    # white water table
        B.strip(seg[0], seg[1], 4.72, EAVE, "trim", 0.09)    # eave band
    # low hip metal roof, wide eaves (photo)
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, 4.4, over=0.65)
    # entry vestibule west center (footprint bump x -9.2..-5.2, y -2.2..2.8)
    VX0, VY0, VY1 = -9.2, -2.2, 2.8
    for seg in [([VX0, VY1], [VX0, VY0]), ([VX0, VY0], [X0, VY0]),
                ([X0, VY1], [VX0, VY1])]:
        B.wall(seg[0], seg[1], 3.85, "wall")
        B.strip(seg[0], seg[1], 0, 0.95, "roof", 0.04)
        B.strip(seg[0], seg[1], 0.95, 1.18, "trim", 0.08)
    B.hip(VX0, X0 + 0.6, VY0, VY1, 3.85, 4.62, 1.15, over=0.55)
    vseg = ([VX0, VY1], [VX0, VY0])
    B.rect(vseg[0], vseg[1], 0.5, 1.55, 0.95, 3.15, mat="trim", mullions=1)
    B.rect(vseg[0], vseg[1], 0.5, 1.9, 3.28, 3.62, mat="accent", trim=False, mullions=0)  # sign board
    B.steps(vseg[0], vseg[1], 0.5, w=2.3, top=0.95, n=4)
    # west facade: 3 tall windows each side of entry + basement windows
    W = faces["W"]
    def atw(y): return (Y1 - y) / (Y1 - Y0)
    for y in (-9.3, -6.6, -4.0, 4.6, 7.3, 9.9):
        B.rect(W[0], W[1], atw(y), 1.15, 2.05, 4.15, mullions=1)
        B.rect(W[0], W[1], atw(y), 0.95, 0.22, 0.82, mullions=1)
    # east facade (stage side, unseen): regular tall windows, rear door
    E = faces["E"]
    def ate(y): return (y - Y0) / (Y1 - Y0)
    for y in (-8.6, -5.2, -1.8, 1.8, 5.2, 8.6):
        B.rect(E[0], E[1], ate(y), 1.15, 2.05, 4.15, mullions=1)
    B.door(E[0], E[1], ate(0), w=1.15, h0=0.95, h1=3.1, transom=False)
    # short ends: paired windows + small gable-hip vent disc
    for name in ("N", "S"):
        seg = faces[name]
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 1.1, 2.05, 4.15, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 0.9, 0.22, 0.82, mullions=1)
    # no chimney visible in facade photos - none modeled
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Howard Lepper Memorial Hall", GERS, B,
        [0.78, 0.76, 0.71, 1], [0.62, 0.65, 0.66, 1], [0.35, 0.38, 0.40, 1],
        EAVE, RIDGE,
        "Manual bespoke. NPS PDFs not digitized (placeholder); Historic Montana sign text + nomination facade/dusk photos viewed. Stucco hall on OSM footprint, low hip metal roof, west entry vestibule with hip cap/double doors/sign board, 3 tall windows each side, white water table, basement windows. Eave 5.0/ridge 7.7. Provisional match flagged. No generator, no photo textures.",
        texture="stucco")
