#!/usr/bin/env python3
"""U.S. Marine Hospital (79002543), Seattle — individual manual sculpt.
Evidence read/seen: S7: Modernistic Marine Hospital main hospital + six auxiliary quarters; Photo p1 aerial tall central hospital wings. Footprint provisional dist 1694m wrong, hospital centred anchor.
Footprint: Overture 2026-12-16.0 GERS b77bb692-1a07-4be2-a6d5-8e5db9efd684, plan 22.8x12.8 m, fill 0.8, azimuth 90.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 36 m, total 42 m. Main block eave 36 total 42 stepped.
Gaps: Footprint wrong fit low; auxiliaries excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b77bb692-1a07-4be2-a6d5-8e5db9efd684','version':2,
  'outline':[[-122.3150815,47.5790282],[-122.3149065,47.5790279],[-122.3149062,47.5791076],[-122.3150799,47.5791079],[-122.3150798,47.5791273],[-122.3151995,47.5791275],[-122.3151995,47.5791193],[-122.3152091,47.5791193],[-122.3152092,47.5790932],[-122.315201,47.5790932],[-122.3152012,47.5790467],[-122.3152097,47.5790467],[-122.3152098,47.5790196],[-122.3152005,47.5790196],[-122.3152005,47.5790127],[-122.3150816,47.5790124],[-122.3150815,47.5790282]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002543', 'b77bb692-1a07-4be2-a6d5-8e5db9efd684', 'U.S. Marine Hospital'
WALL, ROOF, ACCENT = (0.82, 0.74, 0.62, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 36, 42

def build():
    f = Frame(GERS, 90.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-35, 35, -14, 14, 36)  # main mass 70.0x28.0 m
    f.flat_roof(-35, 35, -14, 14, 36.12)
    f.walls_rect(-12, 12, -12, 12, 46)  # tower
    f.flat_roof(-12, 12, -12, 12, 46.12)
    f.walls_rect(-37.4, -21.4, -8, 8, 24)  # tower
    f.flat_roof(-37.4, -21.4, -8, 8, 24.12)
    f.walls_rect(21.4, 37.4, -8, 8, 24)  # tower
    f.flat_roof(21.4, 37.4, -8, 8, 24.12)
    f.arch([-35, -14], [35, -14], 0.03, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.1, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.17, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.23, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.3, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.37, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.43, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.5, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.57, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.63, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.7, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.77, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.83, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.9, 2.2, 0.1, 2.97)  # ground arch front
    f.arch([-35, -14], [35, -14], 0.97, 2.2, 0.1, 2.97)  # ground arch front
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 4.22, 6, mullions=1)  # front floor 2
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 7.5, 9.27, mullions=1)  # front floor 3
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 10.77, 12.54, mullions=1)  # front floor 4
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 14.04, 15.81, mullions=1)  # front floor 5
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 17.31, 19.09, mullions=1)  # front floor 6
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 20.59, 22.36, mullions=1)  # front floor 7
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 23.86, 25.63, mullions=1)  # front floor 8
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 27.13, 28.9, mullions=1)  # front floor 9
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 30.4, 32.18, mullions=1)  # front floor 10
    f.rect([-35, -14], [35, -14], 0.03, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.1, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.17, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.23, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.3, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.37, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.43, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.5, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.57, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.63, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.7, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.77, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.83, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.9, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([-35, -14], [35, -14], 0.97, 1.1, 33.68, 35.45, mullions=1)  # front floor 11
    f.rect([35, -14], [35, 14], 0.08, 1.1, 0.95, 2.72, mullions=1)  # side floor 1
    f.rect([35, -14], [35, 14], 0.25, 1.1, 0.95, 2.72, mullions=1)  # side floor 1
    f.rect([35, -14], [35, 14], 0.42, 1.1, 0.95, 2.72, mullions=1)  # side floor 1
    f.rect([35, -14], [35, 14], 0.58, 1.1, 0.95, 2.72, mullions=1)  # side floor 1
    f.rect([35, -14], [35, 14], 0.75, 1.1, 0.95, 2.72, mullions=1)  # side floor 1
    f.rect([35, -14], [35, 14], 0.92, 1.1, 0.95, 2.72, mullions=1)  # side floor 1
    f.rect([35, -14], [35, 14], 0.08, 1.1, 4.22, 6, mullions=1)  # side floor 2
    f.rect([35, -14], [35, 14], 0.25, 1.1, 4.22, 6, mullions=1)  # side floor 2
    f.rect([35, -14], [35, 14], 0.42, 1.1, 4.22, 6, mullions=1)  # side floor 2
    f.rect([35, -14], [35, 14], 0.58, 1.1, 4.22, 6, mullions=1)  # side floor 2
    f.rect([35, -14], [35, 14], 0.75, 1.1, 4.22, 6, mullions=1)  # side floor 2
    f.rect([35, -14], [35, 14], 0.92, 1.1, 4.22, 6, mullions=1)  # side floor 2
    f.rect([35, -14], [35, 14], 0.08, 1.1, 7.5, 9.27, mullions=1)  # side floor 3
    f.rect([35, -14], [35, 14], 0.25, 1.1, 7.5, 9.27, mullions=1)  # side floor 3
    f.rect([35, -14], [35, 14], 0.42, 1.1, 7.5, 9.27, mullions=1)  # side floor 3
    f.rect([35, -14], [35, 14], 0.58, 1.1, 7.5, 9.27, mullions=1)  # side floor 3
    f.rect([35, -14], [35, 14], 0.75, 1.1, 7.5, 9.27, mullions=1)  # side floor 3
    f.rect([35, -14], [35, 14], 0.92, 1.1, 7.5, 9.27, mullions=1)  # side floor 3
    f.rect([35, -14], [35, 14], 0.08, 1.1, 10.77, 12.54, mullions=1)  # side floor 4
    f.rect([35, -14], [35, 14], 0.25, 1.1, 10.77, 12.54, mullions=1)  # side floor 4
    f.rect([35, -14], [35, 14], 0.42, 1.1, 10.77, 12.54, mullions=1)  # side floor 4
    f.rect([35, -14], [35, 14], 0.58, 1.1, 10.77, 12.54, mullions=1)  # side floor 4
    f.rect([35, -14], [35, 14], 0.75, 1.1, 10.77, 12.54, mullions=1)  # side floor 4
    f.rect([35, -14], [35, 14], 0.92, 1.1, 10.77, 12.54, mullions=1)  # side floor 4
    f.rect([35, -14], [35, 14], 0.08, 1.1, 14.04, 15.81, mullions=1)  # side floor 5
    f.rect([35, -14], [35, 14], 0.25, 1.1, 14.04, 15.81, mullions=1)  # side floor 5
    f.rect([35, -14], [35, 14], 0.42, 1.1, 14.04, 15.81, mullions=1)  # side floor 5
    f.rect([35, -14], [35, 14], 0.58, 1.1, 14.04, 15.81, mullions=1)  # side floor 5
    f.rect([35, -14], [35, 14], 0.75, 1.1, 14.04, 15.81, mullions=1)  # side floor 5
    f.rect([35, -14], [35, 14], 0.92, 1.1, 14.04, 15.81, mullions=1)  # side floor 5
    f.rect([35, -14], [35, 14], 0.08, 1.1, 17.31, 19.09, mullions=1)  # side floor 6
    f.rect([35, -14], [35, 14], 0.25, 1.1, 17.31, 19.09, mullions=1)  # side floor 6
    f.rect([35, -14], [35, 14], 0.42, 1.1, 17.31, 19.09, mullions=1)  # side floor 6
    f.rect([35, -14], [35, 14], 0.58, 1.1, 17.31, 19.09, mullions=1)  # side floor 6
    f.rect([35, -14], [35, 14], 0.75, 1.1, 17.31, 19.09, mullions=1)  # side floor 6
    f.rect([35, -14], [35, 14], 0.92, 1.1, 17.31, 19.09, mullions=1)  # side floor 6
    f.rect([35, -14], [35, 14], 0.08, 1.1, 20.59, 22.36, mullions=1)  # side floor 7
    f.rect([35, -14], [35, 14], 0.25, 1.1, 20.59, 22.36, mullions=1)  # side floor 7
    f.rect([35, -14], [35, 14], 0.42, 1.1, 20.59, 22.36, mullions=1)  # side floor 7
    f.rect([35, -14], [35, 14], 0.58, 1.1, 20.59, 22.36, mullions=1)  # side floor 7
    f.rect([35, -14], [35, 14], 0.75, 1.1, 20.59, 22.36, mullions=1)  # side floor 7
    f.rect([35, -14], [35, 14], 0.92, 1.1, 20.59, 22.36, mullions=1)  # side floor 7
    f.rect([35, -14], [35, 14], 0.08, 1.1, 23.86, 25.63, mullions=1)  # side floor 8
    f.rect([35, -14], [35, 14], 0.25, 1.1, 23.86, 25.63, mullions=1)  # side floor 8
    f.rect([35, -14], [35, 14], 0.42, 1.1, 23.86, 25.63, mullions=1)  # side floor 8
    f.rect([35, -14], [35, 14], 0.58, 1.1, 23.86, 25.63, mullions=1)  # side floor 8
    f.rect([35, -14], [35, 14], 0.75, 1.1, 23.86, 25.63, mullions=1)  # side floor 8
    f.rect([35, -14], [35, 14], 0.92, 1.1, 23.86, 25.63, mullions=1)  # side floor 8
    f.rect([35, -14], [35, 14], 0.08, 1.1, 27.13, 28.9, mullions=1)  # side floor 9
    f.rect([35, -14], [35, 14], 0.25, 1.1, 27.13, 28.9, mullions=1)  # side floor 9
    f.rect([35, -14], [35, 14], 0.42, 1.1, 27.13, 28.9, mullions=1)  # side floor 9
    f.rect([35, -14], [35, 14], 0.58, 1.1, 27.13, 28.9, mullions=1)  # side floor 9
    f.rect([35, -14], [35, 14], 0.75, 1.1, 27.13, 28.9, mullions=1)  # side floor 9
    f.rect([35, -14], [35, 14], 0.92, 1.1, 27.13, 28.9, mullions=1)  # side floor 9
    f.rect([35, -14], [35, 14], 0.08, 1.1, 30.4, 32.18, mullions=1)  # side floor 10
    f.rect([35, -14], [35, 14], 0.25, 1.1, 30.4, 32.18, mullions=1)  # side floor 10
    f.rect([35, -14], [35, 14], 0.42, 1.1, 30.4, 32.18, mullions=1)  # side floor 10
    f.rect([35, -14], [35, 14], 0.58, 1.1, 30.4, 32.18, mullions=1)  # side floor 10
    f.rect([35, -14], [35, 14], 0.75, 1.1, 30.4, 32.18, mullions=1)  # side floor 10
    f.rect([35, -14], [35, 14], 0.92, 1.1, 30.4, 32.18, mullions=1)  # side floor 10
    f.rect([35, -14], [35, 14], 0.08, 1.1, 33.68, 35.45, mullions=1)  # side floor 11
    f.rect([35, -14], [35, 14], 0.25, 1.1, 33.68, 35.45, mullions=1)  # side floor 11
    f.rect([35, -14], [35, 14], 0.42, 1.1, 33.68, 35.45, mullions=1)  # side floor 11
    f.rect([35, -14], [35, 14], 0.58, 1.1, 33.68, 35.45, mullions=1)  # side floor 11
    f.rect([35, -14], [35, 14], 0.75, 1.1, 33.68, 35.45, mullions=1)  # side floor 11
    f.rect([35, -14], [35, 14], 0.92, 1.1, 33.68, 35.45, mullions=1)  # side floor 11
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 0.95, 2.72, mullions=1)  # back floor 1
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 4.22, 6, mullions=1)  # back floor 2
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 7.5, 9.27, mullions=1)  # back floor 3
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 10.77, 12.54, mullions=1)  # back floor 4
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 14.04, 15.81, mullions=1)  # back floor 5
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 17.31, 19.09, mullions=1)  # back floor 6
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 20.59, 22.36, mullions=1)  # back floor 7
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 23.86, 25.63, mullions=1)  # back floor 8
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 27.13, 28.9, mullions=1)  # back floor 9
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 30.4, 32.18, mullions=1)  # back floor 10
    f.rect([35, 14], [-35, 14], 0.04, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.11, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.18, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.25, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.32, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.39, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.46, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.54, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.61, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.68, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.75, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.82, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.89, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([35, 14], [-35, 14], 0.96, 1.1, 33.68, 35.45, mullions=1)  # back floor 11
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 0.95, 2.72, mullions=1)  # other floor 1
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 0.95, 2.72, mullions=1)  # other floor 1
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 0.95, 2.72, mullions=1)  # other floor 1
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 0.95, 2.72, mullions=1)  # other floor 1
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 0.95, 2.72, mullions=1)  # other floor 1
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 0.95, 2.72, mullions=1)  # other floor 1
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 4.22, 6, mullions=1)  # other floor 2
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 4.22, 6, mullions=1)  # other floor 2
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 4.22, 6, mullions=1)  # other floor 2
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 4.22, 6, mullions=1)  # other floor 2
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 4.22, 6, mullions=1)  # other floor 2
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 4.22, 6, mullions=1)  # other floor 2
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 7.5, 9.27, mullions=1)  # other floor 3
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 7.5, 9.27, mullions=1)  # other floor 3
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 7.5, 9.27, mullions=1)  # other floor 3
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 7.5, 9.27, mullions=1)  # other floor 3
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 7.5, 9.27, mullions=1)  # other floor 3
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 7.5, 9.27, mullions=1)  # other floor 3
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 10.77, 12.54, mullions=1)  # other floor 4
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 10.77, 12.54, mullions=1)  # other floor 4
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 10.77, 12.54, mullions=1)  # other floor 4
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 10.77, 12.54, mullions=1)  # other floor 4
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 10.77, 12.54, mullions=1)  # other floor 4
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 10.77, 12.54, mullions=1)  # other floor 4
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 14.04, 15.81, mullions=1)  # other floor 5
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 14.04, 15.81, mullions=1)  # other floor 5
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 14.04, 15.81, mullions=1)  # other floor 5
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 14.04, 15.81, mullions=1)  # other floor 5
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 14.04, 15.81, mullions=1)  # other floor 5
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 14.04, 15.81, mullions=1)  # other floor 5
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 17.31, 19.09, mullions=1)  # other floor 6
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 17.31, 19.09, mullions=1)  # other floor 6
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 17.31, 19.09, mullions=1)  # other floor 6
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 17.31, 19.09, mullions=1)  # other floor 6
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 17.31, 19.09, mullions=1)  # other floor 6
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 17.31, 19.09, mullions=1)  # other floor 6
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 20.59, 22.36, mullions=1)  # other floor 7
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 20.59, 22.36, mullions=1)  # other floor 7
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 20.59, 22.36, mullions=1)  # other floor 7
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 20.59, 22.36, mullions=1)  # other floor 7
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 20.59, 22.36, mullions=1)  # other floor 7
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 20.59, 22.36, mullions=1)  # other floor 7
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 23.86, 25.63, mullions=1)  # other floor 8
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 23.86, 25.63, mullions=1)  # other floor 8
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 23.86, 25.63, mullions=1)  # other floor 8
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 23.86, 25.63, mullions=1)  # other floor 8
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 23.86, 25.63, mullions=1)  # other floor 8
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 23.86, 25.63, mullions=1)  # other floor 8
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 27.13, 28.9, mullions=1)  # other floor 9
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 27.13, 28.9, mullions=1)  # other floor 9
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 27.13, 28.9, mullions=1)  # other floor 9
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 27.13, 28.9, mullions=1)  # other floor 9
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 27.13, 28.9, mullions=1)  # other floor 9
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 27.13, 28.9, mullions=1)  # other floor 9
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 30.4, 32.18, mullions=1)  # other floor 10
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 30.4, 32.18, mullions=1)  # other floor 10
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 30.4, 32.18, mullions=1)  # other floor 10
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 30.4, 32.18, mullions=1)  # other floor 10
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 30.4, 32.18, mullions=1)  # other floor 10
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 30.4, 32.18, mullions=1)  # other floor 10
    f.rect([-35, 14], [-35, -14], 0.08, 1.1, 33.68, 35.45, mullions=1)  # other floor 11
    f.rect([-35, 14], [-35, -14], 0.25, 1.1, 33.68, 35.45, mullions=1)  # other floor 11
    f.rect([-35, 14], [-35, -14], 0.42, 1.1, 33.68, 35.45, mullions=1)  # other floor 11
    f.rect([-35, 14], [-35, -14], 0.58, 1.1, 33.68, 35.45, mullions=1)  # other floor 11
    f.rect([-35, 14], [-35, -14], 0.75, 1.1, 33.68, 35.45, mullions=1)  # other floor 11
    f.rect([-35, 14], [-35, -14], 0.92, 1.1, 33.68, 35.45, mullions=1)  # other floor 11
    f.door([-35, -14], [35, -14], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-35, -14], [35, -14], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-35, 35, -14, 14, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -35, 35, -14, -13.7, 36, 42)  # parapet front
    f.box("wall", -35, 35, 13.7, 14, 36, 42)  # parapet back
    f.box("wall", -35, -34.7, -14, 14, 36, 42)  # parapet side
    f.box("wall", 34.7, 35, -14, 14, 36, 42)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stone')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Main block eave 36 total 42 stepped.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint wrong fit low; auxiliaries excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
