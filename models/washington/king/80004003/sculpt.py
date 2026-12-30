#!/usr/bin/env python3
"""U.S. Courthouse (80004003), Seattle — individual manual sculpt.
Evidence read/seen: S7/photo: Federal courthouse monumental stone block vertical window strips; Photo p1 viewed 8-story white block.
Footprint: Overture 2026-12-16.0 GERS 38147837-63cd-4a21-945b-40bcbca0a913, plan 66.8x32.7 m, fill 0.95, azimuth 147.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 32 m, total 36 m. 8 stories; Overture h43.4/floors3 eave 32 total 36.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'38147837-63cd-4a21-945b-40bcbca0a913','version':3,
  'outline':[[-122.3310097,47.6070302],[-122.33104,47.6070633],[-122.3309782,47.607089],[-122.3313843,47.6075322],[-122.3314461,47.6075065],[-122.3314783,47.6075417],[-122.3317334,47.6074354],[-122.3317012,47.6074002],[-122.3317531,47.6073786],[-122.331594,47.607205],[-122.3315515,47.6071586],[-122.3315123,47.6071159],[-122.331347,47.6069354],[-122.3312951,47.606957],[-122.3312648,47.606924],[-122.3310097,47.6070302]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '80004003', '38147837-63cd-4a21-945b-40bcbca0a913', 'U.S. Courthouse'
WALL, ROOF, ACCENT = (0.88, 0.85, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 32, 36

def build():
    f = Frame(GERS, 147.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-33.4, 33.41, -12.86, 19.82, 32)  # main mass 66.8x32.7 m
    f.flat_roof(-33.4, 33.41, -12.86, 19.82, 32.12)
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.04, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.12, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.19, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.27, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.35, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.42, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.5, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.58, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.65, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.73, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.81, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.88, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-33.4, -12.86], [33.41, -12.86], 0.96, 2.2, 0.1, 3.7)  # ground arch front
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.04, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.12, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.19, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.27, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.35, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.42, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.5, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.58, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.65, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.73, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.81, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.88, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([-33.4, -12.86], [33.41, -12.86], 0.96, 1.2, 28.95, 31.45, mullions=1)  # front floor 8
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([33.41, -12.86], [33.41, 19.82], 0.08, 1.2, 28.95, 31.45, mullions=1)  # side floor 8
    f.rect([33.41, -12.86], [33.41, 19.82], 0.25, 1.2, 28.95, 31.45, mullions=1)  # side floor 8
    f.rect([33.41, -12.86], [33.41, 19.82], 0.42, 1.2, 28.95, 31.45, mullions=1)  # side floor 8
    f.rect([33.41, -12.86], [33.41, 19.82], 0.58, 1.2, 28.95, 31.45, mullions=1)  # side floor 8
    f.rect([33.41, -12.86], [33.41, 19.82], 0.75, 1.2, 28.95, 31.45, mullions=1)  # side floor 8
    f.rect([33.41, -12.86], [33.41, 19.82], 0.92, 1.2, 28.95, 31.45, mullions=1)  # side floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.04, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.12, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.21, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.29, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.38, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.46, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.54, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.62, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.71, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.79, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.88, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([33.41, 19.82], [-33.4, 19.82], 0.96, 1.2, 28.95, 31.45, mullions=1)  # back floor 8
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.08, 1.2, 28.95, 31.45, mullions=1)  # other floor 8
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.25, 1.2, 28.95, 31.45, mullions=1)  # other floor 8
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.42, 1.2, 28.95, 31.45, mullions=1)  # other floor 8
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.58, 1.2, 28.95, 31.45, mullions=1)  # other floor 8
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.75, 1.2, 28.95, 31.45, mullions=1)  # other floor 8
    f.rect([-33.4, 19.82], [-33.4, -12.86], 0.92, 1.2, 28.95, 31.45, mullions=1)  # other floor 8
    f.door([-33.4, -12.86], [33.41, -12.86], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-33.4, -12.86], [33.41, -12.86], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-33.4, 33.41, -12.86, 19.82, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-33.58, 33.59, -13.04, 20, 32, mat="trim", h0=31.2)  # cornice band
    f.box("wall", -33.4, 33.41, -12.86, -12.56, 32, 36)  # parapet front
    f.box("wall", -33.4, 33.41, 19.52, 19.82, 32, 36)  # parapet back
    f.box("wall", -33.4, -33.1, -12.86, 19.82, 32, 36)  # parapet side
    f.box("wall", 33.11, 33.41, -12.86, 19.82, 32, 36)  # parapet side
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
             "heightNote": '8 stories; Overture h43.4/floors3 eave 32 total 36.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": '—'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
