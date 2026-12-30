#!/usr/bin/env python3
"""Windham Apartments (06000669), Seattle — individual manual sculpt.
Evidence read/seen: S7: 7-story concrete-frame Classical Revival brick cast stone; Photo p1 viewed brick apartment block cornice. Provisional dist 186m name matches.
Footprint: Overture 2026-12-16.0 GERS 653e5085-d2d4-45e9-8013-7f6f9fa48bf0, plan 36.3x20.7 m, fill 0.66, azimuth 30.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 23 m, total 24.9 m. 7 stories; Overture h24.9/floors7 eave 23 total 24.9.
Gaps: Provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'653e5085-d2d4-45e9-8013-7f6f9fa48bf0','version':1,
  'outline':[[-122.3423164,47.6151822],[-122.3424294,47.6150953],[-122.3422825,47.6150084],[-122.3419872,47.6152353],[-122.3421741,47.6153459],[-122.3421806,47.6153409],[-122.3422597,47.6152802],[-122.3421874,47.6152374],[-122.3422842,47.6151631],[-122.3423164,47.6151822]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '06000669', '653e5085-d2d4-45e9-8013-7f6f9fa48bf0', 'Windham Apartments'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 23, 24.9

def build():
    f = Frame(GERS, 30.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-17.65, 11.82, -12.55, 4.29, 23)  # main mass 29.5x16.8 m
    f.flat_roof(-17.65, 11.82, -12.55, 4.29, 23.12)
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.05, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.15, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.25, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.35, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.45, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.55, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.65, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.75, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.85, 1.77, 0.1, 2.99)  # ground arch front
    f.arch([-17.65, -12.55], [11.82, -12.55], 0.95, 1.77, 0.1, 2.99)  # ground arch front
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.05, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.15, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.25, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.35, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.45, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.55, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.65, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.75, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.85, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.95, 1.1, 4.24, 6.02, mullions=1)  # front floor 2
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.05, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.15, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.25, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.35, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.45, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.55, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.65, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.75, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.85, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.95, 1.1, 7.52, 9.31, mullions=1)  # front floor 3
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.05, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.15, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.25, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.35, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.45, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.55, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.65, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.75, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.85, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.95, 1.1, 10.81, 12.59, mullions=1)  # front floor 4
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.05, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.15, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.25, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.35, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.45, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.55, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.65, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.75, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.85, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.95, 1.1, 14.09, 15.88, mullions=1)  # front floor 5
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.05, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.15, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.25, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.35, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.45, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.55, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.65, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.75, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.85, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.95, 1.1, 17.38, 19.16, mullions=1)  # front floor 6
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.05, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.15, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.25, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.35, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.45, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.55, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.65, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.75, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.85, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([-17.65, -12.55], [11.82, -12.55], 0.95, 1.1, 20.66, 22.45, mullions=1)  # front floor 7
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 0.95, 2.74, mullions=1)  # side floor 1
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 0.95, 2.74, mullions=1)  # side floor 1
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 0.95, 2.74, mullions=1)  # side floor 1
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 0.95, 2.74, mullions=1)  # side floor 1
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 0.95, 2.74, mullions=1)  # side floor 1
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 0.95, 2.74, mullions=1)  # side floor 1
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 4.24, 6.02, mullions=1)  # side floor 2
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 4.24, 6.02, mullions=1)  # side floor 2
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 4.24, 6.02, mullions=1)  # side floor 2
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 4.24, 6.02, mullions=1)  # side floor 2
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 4.24, 6.02, mullions=1)  # side floor 2
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 4.24, 6.02, mullions=1)  # side floor 2
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 7.52, 9.31, mullions=1)  # side floor 3
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 7.52, 9.31, mullions=1)  # side floor 3
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 7.52, 9.31, mullions=1)  # side floor 3
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 7.52, 9.31, mullions=1)  # side floor 3
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 7.52, 9.31, mullions=1)  # side floor 3
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 7.52, 9.31, mullions=1)  # side floor 3
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 10.81, 12.59, mullions=1)  # side floor 4
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 10.81, 12.59, mullions=1)  # side floor 4
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 10.81, 12.59, mullions=1)  # side floor 4
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 10.81, 12.59, mullions=1)  # side floor 4
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 10.81, 12.59, mullions=1)  # side floor 4
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 10.81, 12.59, mullions=1)  # side floor 4
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 14.09, 15.88, mullions=1)  # side floor 5
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 14.09, 15.88, mullions=1)  # side floor 5
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 14.09, 15.88, mullions=1)  # side floor 5
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 14.09, 15.88, mullions=1)  # side floor 5
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 14.09, 15.88, mullions=1)  # side floor 5
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 14.09, 15.88, mullions=1)  # side floor 5
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 17.38, 19.16, mullions=1)  # side floor 6
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 17.38, 19.16, mullions=1)  # side floor 6
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 17.38, 19.16, mullions=1)  # side floor 6
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 17.38, 19.16, mullions=1)  # side floor 6
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 17.38, 19.16, mullions=1)  # side floor 6
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 17.38, 19.16, mullions=1)  # side floor 6
    f.rect([11.82, -12.55], [11.82, 4.29], 0.08, 1.1, 20.66, 22.45, mullions=1)  # side floor 7
    f.rect([11.82, -12.55], [11.82, 4.29], 0.25, 1.1, 20.66, 22.45, mullions=1)  # side floor 7
    f.rect([11.82, -12.55], [11.82, 4.29], 0.42, 1.1, 20.66, 22.45, mullions=1)  # side floor 7
    f.rect([11.82, -12.55], [11.82, 4.29], 0.58, 1.1, 20.66, 22.45, mullions=1)  # side floor 7
    f.rect([11.82, -12.55], [11.82, 4.29], 0.75, 1.1, 20.66, 22.45, mullions=1)  # side floor 7
    f.rect([11.82, -12.55], [11.82, 4.29], 0.92, 1.1, 20.66, 22.45, mullions=1)  # side floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 0.95, 2.74, mullions=1)  # back floor 1
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 4.24, 6.02, mullions=1)  # back floor 2
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 7.52, 9.31, mullions=1)  # back floor 3
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 10.81, 12.59, mullions=1)  # back floor 4
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 14.09, 15.88, mullions=1)  # back floor 5
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 17.38, 19.16, mullions=1)  # back floor 6
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.06, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.17, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.28, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.39, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.5, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.61, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.72, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.83, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([11.82, 4.29], [-17.65, 4.29], 0.94, 1.1, 20.66, 22.45, mullions=1)  # back floor 7
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 0.95, 2.74, mullions=1)  # other floor 1
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 0.95, 2.74, mullions=1)  # other floor 1
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 0.95, 2.74, mullions=1)  # other floor 1
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 0.95, 2.74, mullions=1)  # other floor 1
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 0.95, 2.74, mullions=1)  # other floor 1
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 0.95, 2.74, mullions=1)  # other floor 1
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 4.24, 6.02, mullions=1)  # other floor 2
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 4.24, 6.02, mullions=1)  # other floor 2
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 4.24, 6.02, mullions=1)  # other floor 2
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 4.24, 6.02, mullions=1)  # other floor 2
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 4.24, 6.02, mullions=1)  # other floor 2
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 4.24, 6.02, mullions=1)  # other floor 2
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 7.52, 9.31, mullions=1)  # other floor 3
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 7.52, 9.31, mullions=1)  # other floor 3
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 7.52, 9.31, mullions=1)  # other floor 3
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 7.52, 9.31, mullions=1)  # other floor 3
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 7.52, 9.31, mullions=1)  # other floor 3
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 7.52, 9.31, mullions=1)  # other floor 3
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 10.81, 12.59, mullions=1)  # other floor 4
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 10.81, 12.59, mullions=1)  # other floor 4
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 10.81, 12.59, mullions=1)  # other floor 4
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 10.81, 12.59, mullions=1)  # other floor 4
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 10.81, 12.59, mullions=1)  # other floor 4
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 10.81, 12.59, mullions=1)  # other floor 4
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 14.09, 15.88, mullions=1)  # other floor 5
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 14.09, 15.88, mullions=1)  # other floor 5
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 14.09, 15.88, mullions=1)  # other floor 5
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 14.09, 15.88, mullions=1)  # other floor 5
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 14.09, 15.88, mullions=1)  # other floor 5
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 14.09, 15.88, mullions=1)  # other floor 5
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 17.38, 19.16, mullions=1)  # other floor 6
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 17.38, 19.16, mullions=1)  # other floor 6
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 17.38, 19.16, mullions=1)  # other floor 6
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 17.38, 19.16, mullions=1)  # other floor 6
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 17.38, 19.16, mullions=1)  # other floor 6
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 17.38, 19.16, mullions=1)  # other floor 6
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.08, 1.1, 20.66, 22.45, mullions=1)  # other floor 7
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.25, 1.1, 20.66, 22.45, mullions=1)  # other floor 7
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.42, 1.1, 20.66, 22.45, mullions=1)  # other floor 7
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.58, 1.1, 20.66, 22.45, mullions=1)  # other floor 7
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.75, 1.1, 20.66, 22.45, mullions=1)  # other floor 7
    f.rect([-17.65, 4.29], [-17.65, -12.55], 0.92, 1.1, 20.66, 22.45, mullions=1)  # other floor 7
    f.door([-17.65, -12.55], [11.82, -12.55], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17.65, -12.55], [11.82, -12.55], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17.65, 11.82, -12.55, 4.29, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-17.83, 12, -12.73, 4.47, 23, mat="trim", h0=22.3)  # cornice band
    f.box("wall", -17.65, 11.82, -12.55, -12.25, 23, 24.9)  # parapet front
    f.box("wall", -17.65, 11.82, 3.99, 4.29, 23, 24.9)  # parapet back
    f.box("wall", -17.65, -17.35, -12.55, 4.29, 23, 24.9)  # parapet side
    f.box("wall", 11.52, 11.82, -12.55, 4.29, 23, 24.9)  # parapet side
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
             "heightNote": '7 stories; Overture h24.9/floors7 eave 23 total 24.9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
