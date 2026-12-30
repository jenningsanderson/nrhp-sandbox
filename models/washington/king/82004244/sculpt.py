#!/usr/bin/env python3
"""National Building (82004244), Seattle — individual manual sculpt.
Evidence read/seen: S7: 6-story brick, 9 piers/pilasters, horizontal window bands upper 5 stories, brick spandrels, loading dock; Photo p1 viewed corner block.
Footprint: Overture 2026-12-16.0 GERS 708cb49d-7e35-45f8-b294-5a11013a1259, plan 77.3x40.6 m, fill 0.73, azimuth 156.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 24 m, total 26 m. 6 stories; Overture h28.2/floors6 eave 24 total 26.
Gaps: Fire escapes omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'708cb49d-7e35-45f8-b294-5a11013a1259','version':1,
  'outline':[[-122.337319,47.604351],[-122.3369689,47.6044975],[-122.3374553,47.6050371],[-122.3374376,47.6050444],[-122.337463,47.6050723],[-122.3378349,47.6049187],[-122.337319,47.604351]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004244', '708cb49d-7e35-45f8-b294-5a11013a1259', 'National Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 24, 26

def build():
    f = Frame(GERS, 156.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-21.37, 44.65, -21.58, 13.08, 24)  # main mass 66.0x34.7 m
    f.flat_roof(-21.37, 44.65, -21.58, 13.08, 24.12)
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.17, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.28, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.39, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.61, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.72, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.83, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.06, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.17, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.28, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.39, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.5, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.61, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.72, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.83, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.94, 2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.06, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.17, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.28, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.39, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.5, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.61, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.72, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.83, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.94, 2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.06, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.17, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.28, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.39, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.5, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.61, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.72, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.83, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.94, 2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.06, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.17, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.28, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.39, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.5, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.61, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.72, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.83, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.94, 2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.06, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.17, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.28, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.39, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.5, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.61, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.72, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.83, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-21.37, -21.58], [44.65, -21.58], 0.94, 2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([44.65, -21.58], [44.65, 13.08], 0.08, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([44.65, -21.58], [44.65, 13.08], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([44.65, -21.58], [44.65, 13.08], 0.42, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([44.65, -21.58], [44.65, 13.08], 0.58, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([44.65, -21.58], [44.65, 13.08], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([44.65, -21.58], [44.65, 13.08], 0.92, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([44.65, -21.58], [44.65, 13.08], 0.08, 2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([44.65, -21.58], [44.65, 13.08], 0.25, 2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([44.65, -21.58], [44.65, 13.08], 0.42, 2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([44.65, -21.58], [44.65, 13.08], 0.58, 2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([44.65, -21.58], [44.65, 13.08], 0.75, 2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([44.65, -21.58], [44.65, 13.08], 0.92, 2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([44.65, -21.58], [44.65, 13.08], 0.08, 2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([44.65, -21.58], [44.65, 13.08], 0.25, 2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([44.65, -21.58], [44.65, 13.08], 0.42, 2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([44.65, -21.58], [44.65, 13.08], 0.58, 2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([44.65, -21.58], [44.65, 13.08], 0.75, 2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([44.65, -21.58], [44.65, 13.08], 0.92, 2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([44.65, -21.58], [44.65, 13.08], 0.08, 2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([44.65, -21.58], [44.65, 13.08], 0.25, 2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([44.65, -21.58], [44.65, 13.08], 0.42, 2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([44.65, -21.58], [44.65, 13.08], 0.58, 2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([44.65, -21.58], [44.65, 13.08], 0.75, 2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([44.65, -21.58], [44.65, 13.08], 0.92, 2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([44.65, -21.58], [44.65, 13.08], 0.08, 2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([44.65, -21.58], [44.65, 13.08], 0.25, 2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([44.65, -21.58], [44.65, 13.08], 0.42, 2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([44.65, -21.58], [44.65, 13.08], 0.58, 2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([44.65, -21.58], [44.65, 13.08], 0.75, 2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([44.65, -21.58], [44.65, 13.08], 0.92, 2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([44.65, -21.58], [44.65, 13.08], 0.08, 2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([44.65, -21.58], [44.65, 13.08], 0.25, 2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([44.65, -21.58], [44.65, 13.08], 0.42, 2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([44.65, -21.58], [44.65, 13.08], 0.58, 2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([44.65, -21.58], [44.65, 13.08], 0.75, 2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([44.65, -21.58], [44.65, 13.08], 0.92, 2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.06, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.19, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.31, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.44, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.56, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.69, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.81, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.94, 2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.06, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.19, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.31, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.44, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.56, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.69, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.81, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.94, 2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.06, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.19, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.31, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.44, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.56, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.69, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.81, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.94, 2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.06, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.19, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.31, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.44, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.56, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.69, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.81, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.94, 2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.06, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.19, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.31, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.44, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.56, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.69, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.81, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.94, 2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.06, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.19, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.31, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.44, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.56, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.69, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.81, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([44.65, 13.08], [-21.37, 13.08], 0.94, 2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.08, 2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.25, 2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.42, 2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.58, 2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.75, 2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.92, 2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.08, 2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.25, 2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.42, 2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.58, 2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.75, 2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.92, 2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.08, 2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.25, 2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.42, 2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.58, 2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.75, 2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.92, 2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.08, 2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.25, 2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.42, 2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.58, 2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.75, 2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.92, 2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.08, 2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.25, 2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.42, 2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.58, 2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.75, 2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.92, 2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.08, 2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.25, 2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.42, 2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.58, 2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.75, 2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-21.37, 13.08], [-21.37, -21.58], 0.92, 2, 20.95, 23.45, mullions=1)  # other floor 6
    f.door([-21.37, -21.58], [44.65, -21.58], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-21.37, -21.58], [44.65, -21.58], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-21.37, 44.65, -21.58, 13.08, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-21.55, 44.83, -21.76, 13.26, 24, mat="trim", h0=23.4)  # cornice band
    f.box("wall", -21.37, 44.65, -21.58, -21.28, 24, 26)  # parapet front
    f.box("wall", -21.37, 44.65, 12.78, 13.08, 24, 26)  # parapet back
    f.box("wall", -21.37, -21.07, -21.58, 13.08, 24, 26)  # parapet side
    f.box("wall", 44.35, 44.65, -21.58, 13.08, 24, 26)  # parapet side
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
             "heightNote": '6 stories; Overture h28.2/floors6 eave 24 total 26.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Fire escapes omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
