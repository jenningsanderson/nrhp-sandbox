#!/usr/bin/env python3
"""Northern Bank and Trust Building (03000165), Seattle — individual manual sculpt.
Evidence read/seen: S7: 11-story steel-frame brick/terra-cotta/glass bank, granite/travertine base, stucco 11th residences; Photo p1 viewed small historic tower. Match provisional low.
Footprint: Overture 2026-12-16.0 GERS e2165e07-2704-435c-8d42-029872373e5d, plan 46.7x49.3 m, fill 0.53, azimuth 6.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 40 m, total 43 m. 11 stories; Overture h22.2/floors6 low eave 40 total 43.
Gaps: Provisional match; ornament simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'e2165e07-2704-435c-8d42-029872373e5d','version':1,
  'outline':[[-122.3356425,47.6105083],[-122.3360145,47.6103551],[-122.3357803,47.6100968],[-122.3354765,47.6102219],[-122.3353675,47.6102663],[-122.3355744,47.6104973],[-122.3355892,47.6105052],[-122.3356073,47.6105088],[-122.3356234,47.6105098],[-122.3356425,47.6105083]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '03000165', 'e2165e07-2704-435c-8d42-029872373e5d', 'Northern Bank and Trust Building'
WALL, ROOF, ACCENT = (0.74, 0.62, 0.47, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 40, 43

def build():
    f = Frame(GERS, 6.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-26.58, 7.39, -14.33, 21.58, 40)  # main mass 34.0x35.9 m
    f.flat_roof(-26.58, 7.39, -14.33, 21.58, 40.12)
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.06, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.19, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.31, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.44, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.56, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.69, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.81, 2.2, 0.1, 3.34)  # ground arch front
    f.arch([-26.58, -14.33], [7.39, -14.33], 0.94, 2.2, 0.1, 3.34)  # ground arch front
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 4.59, 6.72, mullions=1)  # front floor 2
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 8.22, 10.36, mullions=1)  # front floor 3
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 11.86, 14, mullions=1)  # front floor 4
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 15.5, 17.63, mullions=1)  # front floor 5
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 19.13, 21.27, mullions=1)  # front floor 6
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 22.77, 24.9, mullions=1)  # front floor 7
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 26.4, 28.54, mullions=1)  # front floor 8
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 30.04, 32.18, mullions=1)  # front floor 9
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 33.68, 35.81, mullions=1)  # front floor 10
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.06, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.19, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.31, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.44, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.56, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.69, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.81, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([-26.58, -14.33], [7.39, -14.33], 0.94, 1.1, 37.31, 39.45, mullions=1)  # front floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 0.95, 3.09, mullions=1)  # side floor 1
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 4.59, 6.72, mullions=1)  # side floor 2
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 8.22, 10.36, mullions=1)  # side floor 3
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 11.86, 14, mullions=1)  # side floor 4
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 15.5, 17.63, mullions=1)  # side floor 5
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 19.13, 21.27, mullions=1)  # side floor 6
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 22.77, 24.9, mullions=1)  # side floor 7
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 26.4, 28.54, mullions=1)  # side floor 8
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 30.04, 32.18, mullions=1)  # side floor 9
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 33.68, 35.81, mullions=1)  # side floor 10
    f.rect([7.39, -14.33], [7.39, 21.58], 0.06, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.19, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.31, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.44, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.56, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.69, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.81, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, -14.33], [7.39, 21.58], 0.94, 1.1, 37.31, 39.45, mullions=1)  # side floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 0.95, 3.09, mullions=1)  # back floor 1
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 4.59, 6.72, mullions=1)  # back floor 2
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 8.22, 10.36, mullions=1)  # back floor 3
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 11.86, 14, mullions=1)  # back floor 4
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 15.5, 17.63, mullions=1)  # back floor 5
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 19.13, 21.27, mullions=1)  # back floor 6
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 22.77, 24.9, mullions=1)  # back floor 7
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 26.4, 28.54, mullions=1)  # back floor 8
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 30.04, 32.18, mullions=1)  # back floor 9
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 33.68, 35.81, mullions=1)  # back floor 10
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.07, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.21, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.36, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.5, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.64, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.79, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([7.39, 21.58], [-26.58, 21.58], 0.93, 1.1, 37.31, 39.45, mullions=1)  # back floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 0.95, 3.09, mullions=1)  # other floor 1
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 4.59, 6.72, mullions=1)  # other floor 2
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 8.22, 10.36, mullions=1)  # other floor 3
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 11.86, 14, mullions=1)  # other floor 4
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 15.5, 17.63, mullions=1)  # other floor 5
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 19.13, 21.27, mullions=1)  # other floor 6
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 22.77, 24.9, mullions=1)  # other floor 7
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 26.4, 28.54, mullions=1)  # other floor 8
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 30.04, 32.18, mullions=1)  # other floor 9
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 33.68, 35.81, mullions=1)  # other floor 10
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.06, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.19, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.31, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.44, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.56, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.69, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.81, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.rect([-26.58, 21.58], [-26.58, -14.33], 0.94, 1.1, 37.31, 39.45, mullions=1)  # other floor 11
    f.door([-26.58, -14.33], [7.39, -14.33], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-26.58, -14.33], [7.39, -14.33], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-26.58, 7.39, -14.33, 21.58, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-26.76, 7.57, -14.51, 21.76, 40, mat="trim", h0=39.2)  # cornice band
    f.box("wall", -26.58, 7.39, -14.33, -14.03, 40, 43)  # parapet front
    f.box("wall", -26.58, 7.39, 21.28, 21.58, 40, 43)  # parapet back
    f.box("wall", -26.58, -26.28, -14.33, 21.58, 40, 43)  # parapet side
    f.box("wall", 7.09, 7.39, -14.33, 21.58, 40, 43)  # parapet side
    f.walls_rect(-26.68, 7.49, -14.43, 21.68, 5.18, mat="trim", h0=5)  # belt course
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
             "heightNote": '11 stories; Overture h22.2/floors6 low eave 40 total 43.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match; ornament simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
