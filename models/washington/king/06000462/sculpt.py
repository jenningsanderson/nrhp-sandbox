#!/usr/bin/env python3
"""Panama Hotel (06000462), Seattle — individual manual sculpt.
Evidence read/seen: S7: masonry/wood red brick veneer stucco hotel, lot-covering brick hotel type; Photo p1 viewed 5-story brick corner block, storefront, fire escapes.
Footprint: Overture 2026-12-16.0 GERS 2572ce5c-1920-497b-8273-0bead72dd3b1, plan 36.0x18.7 m, fill 0.98, azimuth 89.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 18 m, total 20.3 m. 5 stories; Overture h20.3/floors5 eave 18 total 20.3.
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
 {'gersId':'2572ce5c-1920-497b-8273-0bead72dd3b1','version':1,
  'outline':[[-122.3257483,47.5999427],[-122.3262254,47.5999437],[-122.3262261,47.5997774],[-122.3261231,47.5997772],[-122.3258736,47.5997767],[-122.325749,47.5997765],[-122.3257483,47.5999427]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '06000462', '2572ce5c-1920-497b-8273-0bead72dd3b1', 'Panama Hotel'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 18, 20.3

def build():
    f = Frame(GERS, 89.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-17.7, 18.3, -6.3, 12.43, 18)  # main mass 36.0x18.7 m
    f.flat_roof(-17.7, 18.3, -6.3, 12.43, 18.12)
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.05, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.14, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.23, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.32, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.41, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.5, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.59, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.68, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.77, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.86, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.95, 2.36, 0.35, 3.2, mullions=2)  # storefront front
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.05, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.14, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.23, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.32, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.41, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.5, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.59, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.68, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.77, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.86, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.95, 1.1, 4.55, 6.65, mullions=1)  # front floor 2
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.05, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.14, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.23, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.32, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.41, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.5, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.59, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.68, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.77, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.86, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.95, 1.1, 8.15, 10.25, mullions=1)  # front floor 3
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.05, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.14, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.23, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.32, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.41, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.5, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.59, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.68, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.77, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.86, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.95, 1.1, 11.75, 13.85, mullions=1)  # front floor 4
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.05, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.14, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.23, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.32, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.41, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.5, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.59, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.68, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.77, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.86, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([-17.7, -6.3], [18.3, -6.3], 0.95, 1.1, 15.35, 17.45, mullions=1)  # front floor 5
    f.rect([18.3, -6.3], [18.3, 12.43], 0.08, 2.6, 0.35, 3.2, mullions=2)  # storefront side
    f.rect([18.3, -6.3], [18.3, 12.43], 0.25, 2.6, 0.35, 3.2, mullions=2)  # storefront side
    f.rect([18.3, -6.3], [18.3, 12.43], 0.42, 2.6, 0.35, 3.2, mullions=2)  # storefront side
    f.rect([18.3, -6.3], [18.3, 12.43], 0.58, 2.6, 0.35, 3.2, mullions=2)  # storefront side
    f.rect([18.3, -6.3], [18.3, 12.43], 0.75, 2.6, 0.35, 3.2, mullions=2)  # storefront side
    f.rect([18.3, -6.3], [18.3, 12.43], 0.92, 2.6, 0.35, 3.2, mullions=2)  # storefront side
    f.rect([18.3, -6.3], [18.3, 12.43], 0.08, 1.1, 4.55, 6.65, mullions=1)  # side floor 2
    f.rect([18.3, -6.3], [18.3, 12.43], 0.25, 1.1, 4.55, 6.65, mullions=1)  # side floor 2
    f.rect([18.3, -6.3], [18.3, 12.43], 0.42, 1.1, 4.55, 6.65, mullions=1)  # side floor 2
    f.rect([18.3, -6.3], [18.3, 12.43], 0.58, 1.1, 4.55, 6.65, mullions=1)  # side floor 2
    f.rect([18.3, -6.3], [18.3, 12.43], 0.75, 1.1, 4.55, 6.65, mullions=1)  # side floor 2
    f.rect([18.3, -6.3], [18.3, 12.43], 0.92, 1.1, 4.55, 6.65, mullions=1)  # side floor 2
    f.rect([18.3, -6.3], [18.3, 12.43], 0.08, 1.1, 8.15, 10.25, mullions=1)  # side floor 3
    f.rect([18.3, -6.3], [18.3, 12.43], 0.25, 1.1, 8.15, 10.25, mullions=1)  # side floor 3
    f.rect([18.3, -6.3], [18.3, 12.43], 0.42, 1.1, 8.15, 10.25, mullions=1)  # side floor 3
    f.rect([18.3, -6.3], [18.3, 12.43], 0.58, 1.1, 8.15, 10.25, mullions=1)  # side floor 3
    f.rect([18.3, -6.3], [18.3, 12.43], 0.75, 1.1, 8.15, 10.25, mullions=1)  # side floor 3
    f.rect([18.3, -6.3], [18.3, 12.43], 0.92, 1.1, 8.15, 10.25, mullions=1)  # side floor 3
    f.rect([18.3, -6.3], [18.3, 12.43], 0.08, 1.1, 11.75, 13.85, mullions=1)  # side floor 4
    f.rect([18.3, -6.3], [18.3, 12.43], 0.25, 1.1, 11.75, 13.85, mullions=1)  # side floor 4
    f.rect([18.3, -6.3], [18.3, 12.43], 0.42, 1.1, 11.75, 13.85, mullions=1)  # side floor 4
    f.rect([18.3, -6.3], [18.3, 12.43], 0.58, 1.1, 11.75, 13.85, mullions=1)  # side floor 4
    f.rect([18.3, -6.3], [18.3, 12.43], 0.75, 1.1, 11.75, 13.85, mullions=1)  # side floor 4
    f.rect([18.3, -6.3], [18.3, 12.43], 0.92, 1.1, 11.75, 13.85, mullions=1)  # side floor 4
    f.rect([18.3, -6.3], [18.3, 12.43], 0.08, 1.1, 15.35, 17.45, mullions=1)  # side floor 5
    f.rect([18.3, -6.3], [18.3, 12.43], 0.25, 1.1, 15.35, 17.45, mullions=1)  # side floor 5
    f.rect([18.3, -6.3], [18.3, 12.43], 0.42, 1.1, 15.35, 17.45, mullions=1)  # side floor 5
    f.rect([18.3, -6.3], [18.3, 12.43], 0.58, 1.1, 15.35, 17.45, mullions=1)  # side floor 5
    f.rect([18.3, -6.3], [18.3, 12.43], 0.75, 1.1, 15.35, 17.45, mullions=1)  # side floor 5
    f.rect([18.3, -6.3], [18.3, 12.43], 0.92, 1.1, 15.35, 17.45, mullions=1)  # side floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.05, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.15, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.25, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.35, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.45, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.55, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.65, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.75, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.85, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.95, 1.1, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.05, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.15, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.25, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.35, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.45, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.55, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.65, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.75, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.85, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.95, 1.1, 4.55, 6.65, mullions=1)  # back floor 2
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.05, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.15, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.25, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.35, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.45, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.55, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.65, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.75, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.85, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.95, 1.1, 8.15, 10.25, mullions=1)  # back floor 3
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.05, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.15, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.25, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.35, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.45, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.55, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.65, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.75, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.85, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.95, 1.1, 11.75, 13.85, mullions=1)  # back floor 4
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.05, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.15, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.25, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.35, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.45, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.55, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.65, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.75, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.85, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([18.3, 12.43], [-17.7, 12.43], 0.95, 1.1, 15.35, 17.45, mullions=1)  # back floor 5
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.08, 1.1, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.25, 1.1, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.42, 1.1, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.58, 1.1, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.75, 1.1, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.92, 1.1, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.08, 1.1, 4.55, 6.65, mullions=1)  # other floor 2
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.25, 1.1, 4.55, 6.65, mullions=1)  # other floor 2
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.42, 1.1, 4.55, 6.65, mullions=1)  # other floor 2
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.58, 1.1, 4.55, 6.65, mullions=1)  # other floor 2
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.75, 1.1, 4.55, 6.65, mullions=1)  # other floor 2
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.92, 1.1, 4.55, 6.65, mullions=1)  # other floor 2
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.08, 1.1, 8.15, 10.25, mullions=1)  # other floor 3
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.25, 1.1, 8.15, 10.25, mullions=1)  # other floor 3
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.42, 1.1, 8.15, 10.25, mullions=1)  # other floor 3
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.58, 1.1, 8.15, 10.25, mullions=1)  # other floor 3
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.75, 1.1, 8.15, 10.25, mullions=1)  # other floor 3
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.92, 1.1, 8.15, 10.25, mullions=1)  # other floor 3
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.08, 1.1, 11.75, 13.85, mullions=1)  # other floor 4
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.25, 1.1, 11.75, 13.85, mullions=1)  # other floor 4
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.42, 1.1, 11.75, 13.85, mullions=1)  # other floor 4
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.58, 1.1, 11.75, 13.85, mullions=1)  # other floor 4
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.75, 1.1, 11.75, 13.85, mullions=1)  # other floor 4
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.92, 1.1, 11.75, 13.85, mullions=1)  # other floor 4
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.08, 1.1, 15.35, 17.45, mullions=1)  # other floor 5
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.25, 1.1, 15.35, 17.45, mullions=1)  # other floor 5
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.42, 1.1, 15.35, 17.45, mullions=1)  # other floor 5
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.58, 1.1, 15.35, 17.45, mullions=1)  # other floor 5
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.75, 1.1, 15.35, 17.45, mullions=1)  # other floor 5
    f.rect([-17.7, 12.43], [-17.7, -6.3], 0.92, 1.1, 15.35, 17.45, mullions=1)  # other floor 5
    f.door([-17.7, -6.3], [18.3, -6.3], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17.7, -6.3], [18.3, -6.3], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17.7, 18.3, -6.3, 12.43, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-17.88, 18.48, -6.48, 12.61, 18, mat="trim", h0=17.4)  # cornice band
    f.box("wall", -17.7, 18.3, -6.3, -6, 18, 20.3)  # parapet front
    f.box("wall", -17.7, 18.3, 12.13, 12.43, 18, 20.3)  # parapet back
    f.box("wall", -17.7, -17.4, -6.3, 12.43, 18, 20.3)  # parapet side
    f.box("wall", 18, 18.3, -6.3, 12.43, 18, 20.3)  # parapet side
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
             "heightNote": '5 stories; Overture h20.3/floors5 eave 18 total 20.3.'}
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
