#!/usr/bin/env python3
"""MANUAL bespoke: Pass Creek School (81000341), 1901, near Belgrade.
Read inventory text + Photos p.1 (caption p.2: 'from the south east').
Evidence: 'simple, rectangular frame structure with a band of windows on the
east side'; 'An enclosed vestibule has been added onto the gable ended form';
teacherage 'directly to the west' (separate building in photo left, NOT
modeled). Photo p.1 (SE view): white clapboard, dark shingle gable roofs;
lower, narrower enclosed vestibule projecting south with its own gable,
center door flanked by multi-pane windows, blank sign board in gable (photo
lettering not reproduced); main block behind/north, taller, ridge N-S, band
of 5 tall multi-pane windows on east side; small brick chimney at west slope
near vestibule junction; low foundation.
FOOTPRINT FLAG: ML polygon is an L: east block 7.3x12.7m (x-3..4.4,
y-6.9..5.9) plus unexplained NW bump x-6.5..-3, y2.6..5.9. East block
merges vestibule+main at full width (photo shows vestibule narrower/inset);
NW bump has no nomination/photo evidence (possibly teacherage/shed merge)
and is left empty. Model: main x[-3.0,4.35] y[-2.8,5.85], vestibule
x[-1.6,2.6] y[-6.9,-2.8]. Heights by photo proportion vs door: main eave
3.4 ridge 5.2, vestibule eave 2.7 ridge 4.0 (Overture ML height 2.70 /
manifest total 4.53 treated as low estimate, flagged in review).
Principal facade = south vestibule gable (sign/door, road/Springhill frontage
per legal description north boundary ROW... photo SE approach). East band
is the landmark elevation.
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
import footprints
FOOTPRINTS=[
 {'gersId':'66b4cbd1-685d-4cf7-988d-236c846ef7ef','version':4,
  'outline':[[-111.098293,45.9771831],[-111.0981992,45.9771815],[-111.0981951,45.977296],[-111.0983358,45.9772984],[-111.0983368,45.9772686],[-111.09829,45.9772678],[-111.098293,45.9771831]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "81000341", "66b4cbd1-685d-4cf7-988d-236c846ef7ef"
EAVE, RIDGE = 3.4, 5.2

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main block walls (x east, y north) ---
    mx0, mx1, my0, my1 = -3.0, 4.35, -2.8, 5.85
    vx0, vx1, vy0 = -1.6, 2.6, -6.9
    faces = {
        "east": ([mx1, my0], [mx1, my1]),
        "north": ([mx1, my1], [mx0, my1]),
        "west": ([mx0, my1], [mx0, my0]),
        "south_main": ([mx0, my0], [mx1, my0]),
    }
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)       # low foundation
        B.strip(seg[0], seg[1], EAVE - 0.18, EAVE, "trim", 0.07)  # eave trim
    B.gable(mx0, mx1, my0, my1, EAVE, RIDGE, axis="y", mat="roof", over=0.32,
            gable_mat="wall")
    # --- enclosed vestibule, south projection, narrower/lower ---
    vfaces = {
        "front": ([vx0, vy0], [vx1, vy0]),
        "east": ([vx1, vy0], [vx1, my0]),
        "west": ([vx0, my0], [vx0, vy0]),
    }
    for seg in vfaces.values():
        B.wall(seg[0], seg[1], 2.7, "wall")
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)
    B.gable(vx0, vx1, vy0, my0 + 0.4, 2.7, 4.0, axis="y", mat="roof",
            over=0.28, gable_mat="wall")
    f = vfaces["front"]
    B.door(f[0], f[1], 0.5, w=1.0, h0=0.18, h1=2.25, transom=False)
    B.steps(f[0], f[1], 0.5, w=1.6, top=0.18, n=1)
    for t in (0.18, 0.82):  # flanking multi-pane windows (photo)
        B.rect(f[0], f[1], t, 0.85, 1.05, 2.05, mullions=2)
    # blank sign board in front gable (no lettering)
    B.poly(f[0], f[1], 0.5, 2.35, [(-.5, 2.9), (.5, 2.9), (.5, 3.5), (-.5, 3.5)], "accent", 0.06)
    B.poly(f[0], f[1], 0.5, 2.2, [(-.5, 2.95), (.5, 2.95), (.5, 3.45), (-.5, 3.45)], "trim", 0.08)
    # vestibule side windows
    B.rect(vfaces["east"][0], vfaces["east"][1], 0.45, 0.8, 1.05, 2.0, mullions=1)
    B.rect(vfaces["west"][0], vfaces["west"][1], 0.45, 0.8, 1.05, 2.0, mullions=1)
    # --- east band of 5 tall windows: the landmark elevation ---
    e = faces["east"]
    for i in range(5):
        B.rect(e[0], e[1], 0.16 + i * 0.17, 0.95, 0.95, 2.75, mullions=2)
    # west side: fewer windows (inferred, unseen in photo; teacherage side)
    w = faces["west"]
    for t in (0.3, 0.55, 0.8):
        B.rect(w[0], w[1], t, 0.9, 1.0, 2.6, mullions=1)
    # north gable end: pair of windows + small attic vent
    n = faces["north"]
    for t in (0.35, 0.65):
        B.rect(n[0], n[1], t, 0.9, 1.0, 2.6, mullions=1)
    B.rect(n[0], n[1], 0.5, 0.55, 3.85, 4.35, mullions=0)
    # south main wall either side of vestibule: one window each (inferred)
    s = faces["south_main"]
    B.rect(s[0], s[1], 0.12, 0.85, 1.0, 2.5, mullions=1)
    B.rect(s[0], s[1], 0.9, 0.85, 1.0, 2.5, mullions=1)
    # brick chimney, west slope near south end (photo)
    B.chimney(-1.7, -1.6, 3.6, 5.55, w=0.55, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Pass Creek School", GERS, B,
                [0.98, 0.97, 0.93, 1], [0.30, 0.28, 0.27, 1],
                [0.35, 0.30, 0.28, 1], EAVE, 5.55,
                "Manual bespoke from inventory text + Photos p.1 viewed (SE view). "
                "White frame one-room school, main gable block eave 3.4m ridge 5.2m, "
                "narrower enclosed south vestibule with blank sign board, band of 5 "
                "tall east windows, chimney 5.55m. Teacherage west not modeled. "
                "ML footprint NW bump unexplained/left empty; vestibule inset vs "
                "full-width ML merge (flagged). No generator, no photo textures.",
                texture="clapboard")
