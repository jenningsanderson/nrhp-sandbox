#!/usr/bin/env python3
"""Colman Building (72001272), Seattle — individual manual sculpt.
Evidence read/seen: S7 OCR poor: concrete+brick office building; Photo p1 viewed: 6-7 story brick commercial block, arched upper windows, storefront base, cornice, long street facade.
Footprint: Overture 2026-12-16.0 GERS 014910f4-f56a-4b68-aae2-e15ca2f34fb0, plan 75.6x39.6 m, fill 0.75, azimuth 152.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 24 m, total 26 m. Photo 7 stories; Overture h35.5/floors6 high, eave 24 total 26.
Gaps: OCR poor; bay count from photo."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'014910f4-f56a-4b68-aae2-e15ca2f34fb0','version':4,
  'outline':[[-122.3354266,47.6036069],[-122.3354386,47.6036022],[-122.3355366,47.6037096],[-122.3355326,47.6037112],[-122.3356666,47.6038595],[-122.3356796,47.6038542],[-122.3360726,47.603692],[-122.3360496,47.6036673],[-122.3360376,47.6036723],[-122.3359346,47.6035589],[-122.3357326,47.6036426],[-122.3356776,47.6035827],[-122.3358806,47.6034987],[-122.3357196,47.6033214],[-122.3355126,47.6034071],[-122.3354546,47.6033434],[-122.3356606,47.603258],[-122.3355586,47.6031454],[-122.3355726,47.6031398],[-122.335558,47.6031245],[-122.3351606,47.6032908],[-122.3352766,47.6034321],[-122.3352816,47.6034299],[-122.3353776,47.6035354],[-122.3353666,47.6035401],[-122.3354266,47.6036069]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '72001272', '014910f4-f56a-4b68-aae2-e15ca2f34fb0', 'Colman Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 24, 26

def build():
    f = Frame(GERS, 152.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-31.65, 33.79, -18.53, 15.79, 24)  # main mass 65.4x34.3 m
    f.flat_roof(-31.65, 33.79, -18.53, 15.79, 24.12)
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 1.1, 4.38, 6.31, mullions=1)  # front floor 2
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 1.1, 7.81, 9.74, mullions=1)  # front floor 3
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 1.1, 11.24, 13.16, mullions=1)  # front floor 4
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 1.1, 14.66, 16.59, mullions=1)  # front floor 5
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 1.1, 18.09, 20.02, mullions=1)  # front floor 6
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.04, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.12, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.21, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.29, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.38, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.46, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.54, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.62, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.71, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.79, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.88, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([-31.65, -18.53], [33.79, -18.53], 0.96, 1.1, 21.52, 23.45, mullions=1)  # front floor 7
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 1.1, 4.38, 6.31, mullions=1)  # side floor 2
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 1.1, 7.81, 9.74, mullions=1)  # side floor 3
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 1.1, 11.24, 13.16, mullions=1)  # side floor 4
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 1.1, 14.66, 16.59, mullions=1)  # side floor 5
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 1.1, 18.09, 20.02, mullions=1)  # side floor 6
    f.rect([33.79, -18.53], [33.79, 15.79], 0.1, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([33.79, -18.53], [33.79, 15.79], 0.3, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([33.79, -18.53], [33.79, 15.79], 0.5, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([33.79, -18.53], [33.79, 15.79], 0.7, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([33.79, -18.53], [33.79, 15.79], 0.9, 1.1, 21.52, 23.45, mullions=1)  # side floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 4.38, 6.31, mullions=1)  # back floor 2
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 7.81, 9.74, mullions=1)  # back floor 3
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 11.24, 13.16, mullions=1)  # back floor 4
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 14.66, 16.59, mullions=1)  # back floor 5
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 18.09, 20.02, mullions=1)  # back floor 6
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.05, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.14, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.23, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.32, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.41, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.5, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.59, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.68, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.77, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.86, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([33.79, 15.79], [-31.65, 15.79], 0.95, 1.1, 21.52, 23.45, mullions=1)  # back floor 7
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 4.38, 6.31, mullions=1)  # other floor 2
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 7.81, 9.74, mullions=1)  # other floor 3
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 11.24, 13.16, mullions=1)  # other floor 4
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 14.66, 16.59, mullions=1)  # other floor 5
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 18.09, 20.02, mullions=1)  # other floor 6
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.1, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.3, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.5, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.7, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.rect([-31.65, 15.79], [-31.65, -18.53], 0.9, 1.1, 21.52, 23.45, mullions=1)  # other floor 7
    f.door([-31.65, -18.53], [33.79, -18.53], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-31.65, -18.53], [33.79, -18.53], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-31.65, 33.79, -18.53, 15.79, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-31.83, 33.97, -18.71, 15.97, 24, mat="trim", h0=23.4)  # cornice band
    f.box("wall", -31.65, 33.79, -18.53, -18.23, 24, 26)  # parapet front
    f.box("wall", -31.65, 33.79, 15.49, 15.79, 24, 26)  # parapet back
    f.box("wall", -31.65, -31.35, -18.53, 15.79, 24, 26)  # parapet side
    f.box("wall", 33.49, 33.79, -18.53, 15.79, 24, 26)  # parapet side
    f.walls_rect(-31.75, 33.89, -18.63, 15.89, 4.38, mat="trim", h0=4.2)  # belt course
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
             "heightNote": 'Photo 7 stories; Overture h35.5/floors6 high, eave 24 total 26.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'OCR poor; bay count from photo.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
