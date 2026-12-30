#!/usr/bin/env python3
"""Moore Theatre and Hotel (74001958), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1907 7-story reinforced concrete ceramic glazed brick theatre+hotel, tan terra-cotta trim; Photo p1 viewed long hotel block, theatre entry.
Footprint: Overture 2026-12-16.0 GERS 26fe897e-9537-4f5c-8b8a-0533dab97400, plan 66.2x35.5 m, fill 0.86, azimuth 133.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 26 m, total 29.9 m. 7 stories; Overture h29.9/floors6 eave 26 total 29.9.
Gaps: Theatre interior/marquee simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'26fe897e-9537-4f5c-8b8a-0533dab97400','version':1,
  'outline':[[-122.3415311,47.6117649],[-122.340876,47.6113776],[-122.3407712,47.6114585],[-122.3405853,47.6116015],[-122.3407036,47.6116714],[-122.3409033,47.6115177],[-122.3409513,47.6115461],[-122.340752,47.6116995],[-122.3408813,47.6117759],[-122.3408834,47.6117743],[-122.341243,47.6119867],[-122.3415311,47.6117649]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '74001958', '26fe897e-9537-4f5c-8b8a-0533dab97400', 'Moore Theatre and Hotel'
WALL, ROOF, ACCENT = (0.86, 0.79, 0.67, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 26, 29.9

def build():
    f = Frame(GERS, 133.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-40.79, 20.62, -21.27, 11.68, 26)  # main mass 61.4x33.0 m
    f.flat_roof(-40.79, 20.62, -21.27, 11.68, 26.12)
    f.box("roof", -34.5, -22.5, -24.27, -21.27, 5.5, 5.75)  # canopy/marquee
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.04, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.11, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.18, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.25, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.32, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.39, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.46, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.54, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.61, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.68, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.75, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.82, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.89, 2.2, 0.1, 3.41)  # ground arch front
    f.arch([-40.79, -21.27], [20.62, -21.27], 0.96, 2.2, 0.1, 3.41)  # ground arch front
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.04, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.11, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.18, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.25, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.32, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.39, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.46, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.54, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.61, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.68, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.75, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.82, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.89, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.96, 1.1, 4.66, 6.88, mullions=1)  # front floor 2
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.04, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.11, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.18, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.25, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.32, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.39, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.46, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.54, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.61, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.68, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.75, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.82, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.89, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.96, 1.1, 8.38, 10.59, mullions=1)  # front floor 3
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.04, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.11, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.18, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.25, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.32, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.39, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.46, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.54, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.61, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.68, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.75, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.82, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.89, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.96, 1.1, 12.09, 14.31, mullions=1)  # front floor 4
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.04, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.11, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.18, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.25, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.32, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.39, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.46, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.54, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.61, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.68, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.75, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.82, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.89, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.96, 1.1, 15.81, 18.02, mullions=1)  # front floor 5
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.04, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.11, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.18, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.25, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.32, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.39, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.46, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.54, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.61, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.68, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.75, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.82, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.89, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.96, 1.1, 19.52, 21.74, mullions=1)  # front floor 6
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.04, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.11, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.18, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.25, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.32, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.39, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.46, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.54, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.61, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.68, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.75, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.82, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.89, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([-40.79, -21.27], [20.62, -21.27], 0.96, 1.1, 23.24, 25.45, mullions=1)  # front floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 0.95, 3.16, mullions=1)  # side floor 1
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 4.66, 6.88, mullions=1)  # side floor 2
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 8.38, 10.59, mullions=1)  # side floor 3
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 12.09, 14.31, mullions=1)  # side floor 4
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 15.81, 18.02, mullions=1)  # side floor 5
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 19.52, 21.74, mullions=1)  # side floor 6
    f.rect([20.62, -21.27], [20.62, 11.68], 0.07, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.21, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.36, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.5, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.64, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.79, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, -21.27], [20.62, 11.68], 0.93, 1.1, 23.24, 25.45, mullions=1)  # side floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 0.95, 3.16, mullions=1)  # back floor 1
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 4.66, 6.88, mullions=1)  # back floor 2
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 8.38, 10.59, mullions=1)  # back floor 3
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 12.09, 14.31, mullions=1)  # back floor 4
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 15.81, 18.02, mullions=1)  # back floor 5
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 19.52, 21.74, mullions=1)  # back floor 6
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.04, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.12, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.19, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.27, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.35, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.42, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.5, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.58, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.65, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.73, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.81, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.88, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([20.62, 11.68], [-40.79, 11.68], 0.96, 1.1, 23.24, 25.45, mullions=1)  # back floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 0.95, 3.16, mullions=1)  # other floor 1
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 4.66, 6.88, mullions=1)  # other floor 2
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 8.38, 10.59, mullions=1)  # other floor 3
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 12.09, 14.31, mullions=1)  # other floor 4
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 15.81, 18.02, mullions=1)  # other floor 5
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 19.52, 21.74, mullions=1)  # other floor 6
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.07, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.21, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.36, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.5, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.64, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.79, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.rect([-40.79, 11.68], [-40.79, -21.27], 0.93, 1.1, 23.24, 25.45, mullions=1)  # other floor 7
    f.door([-40.79, -21.27], [20.62, -21.27], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-40.79, -21.27], [20.62, -21.27], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-40.79, 20.62, -21.27, 11.68, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-40.97, 20.8, -21.45, 11.86, 26, mat="trim", h0=25.3)  # cornice band
    f.box("wall", -40.79, 20.62, -21.27, -20.97, 26, 29.9)  # parapet front
    f.box("wall", -40.79, 20.62, 11.38, 11.68, 26, 29.9)  # parapet back
    f.box("wall", -40.79, -40.49, -21.27, 11.68, 26, 29.9)  # parapet side
    f.box("wall", 20.32, 20.62, -21.27, 11.68, 26, 29.9)  # parapet side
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
             "heightNote": '7 stories; Overture h29.9/floors6 eave 26 total 29.9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Theatre interior/marquee simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
