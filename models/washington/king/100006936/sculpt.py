#!/usr/bin/env python3
"""Hotel Sorrento (100006936), Seattle — individual manual sculpt.
Evidence read/seen: Nomination Text+Photos NOT DIGITIZED. Overture footprint named Hotel Sorrento h32.6/floors7; hotel massing from footprint only, labelled not-digitized low confidence.
Footprint: Overture 2026-12-16.0 GERS 781037e0-4713-4df7-a844-bc3c23dc0428, plan 48.4x38.1 m, fill 0.48, azimuth 176.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 30 m, total 32.6 m. Overture h32.6 eave 30 total 32.6.
Gaps: NOT DIGITIZED; form inferred."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'781037e0-4713-4df7-a844-bc3c23dc0428','version':3,
  'outline':[[-122.326739,47.6090128],[-122.3266703,47.6090412],[-122.3266616,47.6090317],[-122.3266039,47.6090551],[-122.3266245,47.6090756],[-122.3265965,47.6090871],[-122.3266872,47.6091843],[-122.326974,47.6090658],[-122.32701,47.6090716],[-122.327076,47.6090432],[-122.3270971,47.6089908],[-122.3268604,47.608739],[-122.3267091,47.6088017],[-122.326721,47.6088148],[-122.3266854,47.6088291],[-122.3267212,47.6088663],[-122.3267377,47.6088594],[-122.3267794,47.6089061],[-122.3267611,47.6089135],[-122.3267961,47.6089489],[-122.3267904,47.6089651],[-122.3267847,47.6089813],[-122.3267308,47.6090033],[-122.326739,47.6090128]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100006936', '781037e0-4713-4df7-a844-bc3c23dc0428', 'Hotel Sorrento'
WALL, ROOF, ACCENT = (0.74, 0.62, 0.47, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 30, 32.6

def build():
    f = Frame(GERS, 176.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-15.94, 17.57, -18.16, 8.26, 30)  # main mass 33.5x26.4 m
    f.flat_roof(-15.94, 17.57, -18.16, 8.26, 30.12)
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.06, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.17, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.28, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.39, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.61, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.72, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.83, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.94, -18.16], [17.57, -18.16], 0.94, 2.2, 0.1, 3.8)  # ground arch front
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.06, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.17, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.28, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.39, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.5, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.61, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.72, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.83, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.94, 1.1, 5.24, 8.02, mullions=1)  # front floor 2
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.06, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.17, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.28, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.39, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.5, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.61, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.72, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.83, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.94, 1.1, 9.52, 12.31, mullions=1)  # front floor 3
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.06, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.17, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.28, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.39, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.5, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.61, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.72, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.83, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.94, 1.1, 13.81, 16.59, mullions=1)  # front floor 4
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.06, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.17, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.28, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.39, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.5, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.61, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.72, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.83, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.94, 1.1, 18.09, 20.88, mullions=1)  # front floor 5
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.06, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.17, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.28, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.39, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.5, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.61, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.72, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.83, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.94, 1.1, 22.38, 25.16, mullions=1)  # front floor 6
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.06, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.17, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.28, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.39, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.5, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.61, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.72, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.83, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([-15.94, -18.16], [17.57, -18.16], 0.94, 1.1, 26.66, 29.45, mullions=1)  # front floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 0.95, 3.74, mullions=1)  # side floor 1
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 5.24, 8.02, mullions=1)  # side floor 2
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 9.52, 12.31, mullions=1)  # side floor 3
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 13.81, 16.59, mullions=1)  # side floor 4
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 18.09, 20.88, mullions=1)  # side floor 5
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 22.38, 25.16, mullions=1)  # side floor 6
    f.rect([17.57, -18.16], [17.57, 8.26], 0.07, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.21, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.36, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.5, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.64, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.79, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, -18.16], [17.57, 8.26], 0.93, 1.1, 26.66, 29.45, mullions=1)  # side floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 0.95, 3.74, mullions=1)  # back floor 1
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 5.24, 8.02, mullions=1)  # back floor 2
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 9.52, 12.31, mullions=1)  # back floor 3
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 13.81, 16.59, mullions=1)  # back floor 4
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 18.09, 20.88, mullions=1)  # back floor 5
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 22.38, 25.16, mullions=1)  # back floor 6
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.06, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.19, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.31, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.44, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.56, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.69, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.81, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([17.57, 8.26], [-15.94, 8.26], 0.94, 1.1, 26.66, 29.45, mullions=1)  # back floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 0.95, 3.74, mullions=1)  # other floor 1
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 5.24, 8.02, mullions=1)  # other floor 2
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 9.52, 12.31, mullions=1)  # other floor 3
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 13.81, 16.59, mullions=1)  # other floor 4
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 18.09, 20.88, mullions=1)  # other floor 5
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 22.38, 25.16, mullions=1)  # other floor 6
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.07, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.21, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.36, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.5, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.64, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.79, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.rect([-15.94, 8.26], [-15.94, -18.16], 0.93, 1.1, 26.66, 29.45, mullions=1)  # other floor 7
    f.door([-15.94, -18.16], [17.57, -18.16], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-15.94, -18.16], [17.57, -18.16], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-15.94, 17.57, -18.16, 8.26, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-16.12, 17.75, -18.34, 8.44, 30, mat="trim", h0=29.4)  # cornice band
    f.box("wall", -15.94, 17.57, -18.16, -17.86, 30, 32.6)  # parapet front
    f.box("wall", -15.94, 17.57, 7.96, 8.26, 30, 32.6)  # parapet back
    f.box("wall", -15.94, -15.64, -18.16, 8.26, 30, 32.6)  # parapet side
    f.box("wall", 17.27, 17.57, -18.16, 8.26, 30, 32.6)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Overture h32.6 eave 30 total 32.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'NOT DIGITIZED; form inferred.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
