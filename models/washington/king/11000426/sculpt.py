#!/usr/bin/env python3
"""New Richmond Hotel (11000426), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1911 9-story Classical Revival hotel concrete/terra cotta, enriched entablature, terra-cotta quoins/lintels; Photos not digitized — text-only. Footprint named Prefontaine Building.
Footprint: Overture 2026-12-16.0 GERS db420256-df40-45f5-9853-c235a708633b, plan 55.9x34.5 m, fill 0.45, azimuth 145.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 30 m, total 32 m. 9 stories; Overture h28.5/floors6 eave 30 total 32.
Gaps: Text-only; footprint may include adjacent."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'db420256-df40-45f5-9853-c235a708633b','version':3,
  'outline':[[-122.3291915,47.6012296],[-122.3291395,47.6012299],[-122.3291362,47.6015463],[-122.3291355,47.601617],[-122.3291491,47.6016171],[-122.3296195,47.6016195],[-122.3296185,47.6015421],[-122.3294225,47.6014602],[-122.3293845,47.6014343],[-122.3291915,47.6012296]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '11000426', 'db420256-df40-45f5-9853-c235a708633b', 'New Richmond Hotel'
WALL, ROOF, ACCENT = (0.86, 0.79, 0.67, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 30, 32

def build():
    f = Frame(GERS, 145.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.91, 20.6, -9.23, 13.92, 30)  # main mass 37.5x23.2 m
    f.flat_roof(-16.91, 20.6, -9.23, 13.92, 30.12)
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.06, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.17, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.28, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.39, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.5, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.61, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.72, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.83, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-16.91, -9.23], [20.6, -9.23], 0.94, 2.2, 0.1, 3.03)  # ground arch front
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 20.95, 22.78, mullions=1)  # front floor 7
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 24.28, 26.12, mullions=1)  # front floor 8
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.06, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.17, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.28, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.39, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.5, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.61, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.72, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.83, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([-16.91, -9.23], [20.6, -9.23], 0.94, 1.1, 27.62, 29.45, mullions=1)  # front floor 9
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 20.95, 22.78, mullions=1)  # side floor 7
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 20.95, 22.78, mullions=1)  # side floor 7
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 20.95, 22.78, mullions=1)  # side floor 7
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 20.95, 22.78, mullions=1)  # side floor 7
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 20.95, 22.78, mullions=1)  # side floor 7
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 20.95, 22.78, mullions=1)  # side floor 7
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 24.28, 26.12, mullions=1)  # side floor 8
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 24.28, 26.12, mullions=1)  # side floor 8
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 24.28, 26.12, mullions=1)  # side floor 8
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 24.28, 26.12, mullions=1)  # side floor 8
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 24.28, 26.12, mullions=1)  # side floor 8
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 24.28, 26.12, mullions=1)  # side floor 8
    f.rect([20.6, -9.23], [20.6, 13.92], 0.08, 1.1, 27.62, 29.45, mullions=1)  # side floor 9
    f.rect([20.6, -9.23], [20.6, 13.92], 0.25, 1.1, 27.62, 29.45, mullions=1)  # side floor 9
    f.rect([20.6, -9.23], [20.6, 13.92], 0.42, 1.1, 27.62, 29.45, mullions=1)  # side floor 9
    f.rect([20.6, -9.23], [20.6, 13.92], 0.58, 1.1, 27.62, 29.45, mullions=1)  # side floor 9
    f.rect([20.6, -9.23], [20.6, 13.92], 0.75, 1.1, 27.62, 29.45, mullions=1)  # side floor 9
    f.rect([20.6, -9.23], [20.6, 13.92], 0.92, 1.1, 27.62, 29.45, mullions=1)  # side floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 20.95, 22.78, mullions=1)  # back floor 7
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 24.28, 26.12, mullions=1)  # back floor 8
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.06, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.19, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.31, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.44, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.56, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.69, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.81, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([20.6, 13.92], [-16.91, 13.92], 0.94, 1.1, 27.62, 29.45, mullions=1)  # back floor 9
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 20.95, 22.78, mullions=1)  # other floor 7
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 20.95, 22.78, mullions=1)  # other floor 7
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 20.95, 22.78, mullions=1)  # other floor 7
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 20.95, 22.78, mullions=1)  # other floor 7
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 20.95, 22.78, mullions=1)  # other floor 7
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 20.95, 22.78, mullions=1)  # other floor 7
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 24.28, 26.12, mullions=1)  # other floor 8
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 24.28, 26.12, mullions=1)  # other floor 8
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 24.28, 26.12, mullions=1)  # other floor 8
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 24.28, 26.12, mullions=1)  # other floor 8
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 24.28, 26.12, mullions=1)  # other floor 8
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 24.28, 26.12, mullions=1)  # other floor 8
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.08, 1.1, 27.62, 29.45, mullions=1)  # other floor 9
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.25, 1.1, 27.62, 29.45, mullions=1)  # other floor 9
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.42, 1.1, 27.62, 29.45, mullions=1)  # other floor 9
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.58, 1.1, 27.62, 29.45, mullions=1)  # other floor 9
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.75, 1.1, 27.62, 29.45, mullions=1)  # other floor 9
    f.rect([-16.91, 13.92], [-16.91, -9.23], 0.92, 1.1, 27.62, 29.45, mullions=1)  # other floor 9
    f.door([-16.91, -9.23], [20.6, -9.23], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.91, -9.23], [20.6, -9.23], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.91, 20.6, -9.23, 13.92, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-17.09, 20.78, -9.41, 14.1, 30, mat="trim", h0=29.2)  # cornice band
    f.box("wall", -16.91, 20.6, -9.23, -8.93, 30, 32)  # parapet front
    f.box("wall", -16.91, 20.6, 13.62, 13.92, 30, 32)  # parapet back
    f.box("wall", -16.91, -16.61, -9.23, 13.92, 30, 32)  # parapet side
    f.box("wall", 20.3, 20.6, -9.23, 13.92, 30, 32)  # parapet side
    f.walls_rect(-17.01, 20.7, -9.33, 14.02, 4.68, mat="trim", h0=4.5)  # belt course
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
             "heightNote": '9 stories; Overture h28.5/floors6 eave 30 total 32.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint may include adjacent.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
