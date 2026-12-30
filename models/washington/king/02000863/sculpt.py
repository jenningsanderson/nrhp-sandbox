#!/usr/bin/env python3
"""Rector Hotel (02000863), Seattle — individual manual sculpt.
Evidence read/seen: S7: Beaux-Arts brick/terra-cotta hotel; Photo p1 viewed 7-story dark brick block storefront base regular bays.
Footprint: Overture 2026-12-16.0 GERS fd3cb450-ae1c-4a3a-857c-108a3a5350cc, plan 37.6x11.3 m, fill 0.99, azimuth 147.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 24 m, total 27.6 m. 7 stories; Overture h27.6/floors7 eave 24 total 27.6.
Gaps: Ornament simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'fd3cb450-ae1c-4a3a-857c-108a3a5350cc','version':1,
  'outline':[[-122.3318795,47.6030668],[-122.3321464,47.6033534],[-122.3322739,47.6032999],[-122.3320079,47.6030141],[-122.3318795,47.6030668]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '02000863', 'fd3cb450-ae1c-4a3a-857c-108a3a5350cc', 'Rector Hotel'
WALL, ROOF, ACCENT = (0.46, 0.32, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 24, 27.6

def build():
    f = Frame(GERS, 147.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.78, 18.84, -5.66, 5.66, 24)  # main mass 37.6x11.3 m
    f.flat_roof(-18.78, 18.84, -5.66, 5.66, 24.12)
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 2.26, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.04, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.12, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.21, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.29, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.38, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.46, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.54, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.62, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.71, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.79, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.88, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-18.78, -5.66], [18.84, -5.66], 0.96, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([18.84, -5.66], [18.84, 5.66], 0.12, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([18.84, -5.66], [18.84, 5.66], 0.38, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([18.84, -5.66], [18.84, 5.66], 0.62, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([18.84, -5.66], [18.84, 5.66], 0.88, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.05, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.14, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.23, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.32, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.41, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.5, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.59, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.68, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.77, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.86, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([18.84, 5.66], [-18.78, 5.66], 0.95, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.12, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.38, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.62, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-18.78, 5.66], [-18.78, -5.66], 0.88, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.door([-18.78, -5.66], [18.84, -5.66], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.78, -5.66], [18.84, -5.66], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.78, 18.84, -5.66, 5.66, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-18.96, 19.02, -5.84, 5.84, 24, mat="trim", h0=23.3)  # cornice band
    f.box("wall", -18.78, 18.84, -5.66, -5.36, 24, 27.6)  # parapet front
    f.box("wall", -18.78, 18.84, 5.36, 5.66, 24, 27.6)  # parapet back
    f.box("wall", -18.78, -18.48, -5.66, 5.66, 24, 27.6)  # parapet side
    f.box("wall", 18.54, 18.84, -5.66, 5.66, 24, 27.6)  # parapet side
    f.walls_rect(-18.88, 18.94, -5.76, 5.76, 4.68, mat="trim", h0=4.5)  # belt course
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
             "heightNote": '7 stories; Overture h27.6/floors7 eave 24 total 27.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Ornament simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
