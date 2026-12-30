#!/usr/bin/env python3
"""Camlin Hotel (99000405), Seattle — individual manual sculpt.
Evidence read/seen: S7: 11-story Tudor Revival T-plan, brick veneer front/painted concrete sides, terra-cotta base, 7 bays, arcaded balconies 2nd floor, 10th-floor clerestory-like top, 4 terra-cotta spires above parapet; Photo small view viewed.
Footprint: Overture 2026-12-16.0 GERS a56c1e67-5091-4d0b-9868-3fe826df0fd5, plan 106.6x80.2 m, fill 0.92, azimuth 147.3 deg; matched GERS named Sheraton Seattle; Camlin form sculpted from S7 at anchor.
Height: eave 36.5 m, total 40.5 m. 11 stories; Overture height/footprint are neighbouring tower, rejected.
Gaps: FOOTPRINT MISMATCH MAJOR: matched polygon is Sheraton block 106x80m/h112m, not Camlin; evidence-dimension form centred, held for footprint fit. T-plan simplified to rectangle."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'a56c1e67-5091-4d0b-9868-3fe826df0fd5','version':3,
  'outline':[[-122.3329266,47.6105474],[-122.3327163,47.6107319],[-122.3333872,47.6114609],[-122.3337263,47.6113202],[-122.3342095,47.611117],[-122.3342086,47.6110309],[-122.3338976,47.6109153],[-122.3339949,47.610794],[-122.333667,47.6104185],[-122.3335514,47.6102905],[-122.3334543,47.6103304],[-122.3334418,47.6103165],[-122.3330148,47.6104918],[-122.3330276,47.6105059],[-122.3329266,47.6105474]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '99000405', 'a56c1e67-5091-4d0b-9868-3fe826df0fd5', 'Camlin Hotel'
WALL, ROOF, ACCENT = (0.6, 0.42, 0.34, 1), (0.3, 0.28, 0.26, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 36.5, 40.5

def build():
    f = Frame(GERS, 147.3)  # u along principal facade azimuth, v depth
    # main mass: 30.0 x 20.0 m, eave 36.5 m (11 stories)
    f.walls_rect(-15.0, 15.0, -10.0, 10.0, 36.5)
    f.flat_roof(-15.0, 15.0, -10.0, 10.0, 36.5)
    f.walls_rect(-15.0, 15.0, -10.0, 10.0, 37.0, mat="trim", h0=36.5)  # parapet
    # openings: front 7 bays, side 4 bays, 11 floors (bay rhythm from evidence/photo)
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.12, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.247, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.373, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.5, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.627, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.753, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 0.95, 2.85, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 4.27, 6.17, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 7.59, 9.49, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 10.91, 12.81, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 14.23, 16.13, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 17.55, 19.45, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 20.87, 22.77, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 24.19, 26.09, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 27.51, 29.41, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 30.83, 32.73, mullions=2)  # front
    f.rect([-15.0, -10.0], [15.0, -10.0], 0.88, 1.5, 34.15, 36.05, mullions=2)  # front
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 0.95, 2.85, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 4.27, 6.17, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 7.59, 9.49, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 10.91, 12.81, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 14.23, 16.13, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 17.55, 19.45, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 20.87, 22.77, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 24.19, 26.09, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 27.51, 29.41, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 30.83, 32.73, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.12, 1.5, 34.15, 36.05, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 0.95, 2.85, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 4.27, 6.17, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 7.59, 9.49, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 10.91, 12.81, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 14.23, 16.13, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 17.55, 19.45, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 20.87, 22.77, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 24.19, 26.09, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 27.51, 29.41, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 30.83, 32.73, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.373, 1.5, 34.15, 36.05, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 0.95, 2.85, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 4.27, 6.17, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 7.59, 9.49, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 10.91, 12.81, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 14.23, 16.13, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 17.55, 19.45, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 20.87, 22.77, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 24.19, 26.09, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 27.51, 29.41, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 30.83, 32.73, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.627, 1.5, 34.15, 36.05, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 0.95, 2.85, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 4.27, 6.17, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 7.59, 9.49, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 10.91, 12.81, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 14.23, 16.13, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 17.55, 19.45, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 20.87, 22.77, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 24.19, 26.09, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 27.51, 29.41, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 30.83, 32.73, mullions=2)  # side
    f.rect([15.0, -10.0], [15.0, 10.0], 0.88, 1.5, 34.15, 36.05, mullions=2)  # side
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 4.27, 6.17, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 7.59, 9.49, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 10.91, 12.81, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 14.23, 16.13, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 17.55, 19.45, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 20.87, 22.77, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 24.19, 26.09, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 27.51, 29.41, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 30.83, 32.73, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.12, 1.5, 34.15, 36.05, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 4.27, 6.17, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 7.59, 9.49, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 10.91, 12.81, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 14.23, 16.13, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 17.55, 19.45, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 20.87, 22.77, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 24.19, 26.09, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 27.51, 29.41, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 30.83, 32.73, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.373, 1.5, 34.15, 36.05, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 4.27, 6.17, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 7.59, 9.49, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 10.91, 12.81, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 14.23, 16.13, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 17.55, 19.45, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 20.87, 22.77, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 24.19, 26.09, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 27.51, 29.41, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 30.83, 32.73, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.627, 1.5, 34.15, 36.05, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 4.27, 6.17, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 7.59, 9.49, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 10.91, 12.81, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 14.23, 16.13, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 17.55, 19.45, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 20.87, 22.77, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 24.19, 26.09, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 27.51, 29.41, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 30.83, 32.73, mullions=2)  # back
    f.rect([15.0, 10.0], [-15.0, 10.0], 0.88, 1.5, 34.15, 36.05, mullions=2)  # back
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 4.27, 6.17, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 7.59, 9.49, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 10.91, 12.81, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 14.23, 16.13, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 17.55, 19.45, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 20.87, 22.77, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 24.19, 26.09, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 27.51, 29.41, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 30.83, 32.73, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.12, 1.5, 34.15, 36.05, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 4.27, 6.17, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 7.59, 9.49, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 10.91, 12.81, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 14.23, 16.13, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 17.55, 19.45, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 20.87, 22.77, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 24.19, 26.09, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 27.51, 29.41, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 30.83, 32.73, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.373, 1.5, 34.15, 36.05, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 4.27, 6.17, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 7.59, 9.49, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 10.91, 12.81, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 14.23, 16.13, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 17.55, 19.45, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 20.87, 22.77, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 24.19, 26.09, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 27.51, 29.41, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 30.83, 32.73, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.627, 1.5, 34.15, 36.05, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 4.27, 6.17, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 7.59, 9.49, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 10.91, 12.81, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 14.23, 16.13, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 17.55, 19.45, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 20.87, 22.77, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 24.19, 26.09, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 27.51, 29.41, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 30.83, 32.73, mullions=2)  # other
    f.rect([-15.0, 10.0], [-15.0, -10.0], 0.88, 1.5, 34.15, 36.05, mullions=2)  # other
    f.arch([-15.0, -10.0], [15.0, -10.0], 0.5, 2.4, 0.0, 3.6, keystone=True)  # arched entry
    f.door([-15.0, -10.0], [15.0, -10.0], 0.5, w=2.4, h0=0.0, h1=2.5, double=True)
    f.steps([-15.0, -10.0], [15.0, -10.0], 0.5, w=3.4, top=0.5, n=3)
    # feature: balcony [6.2] (evidence)
    f.box("trim", -15.0, 15.0, -11.1, -10.0, 6.2, 6.38)  # balcony slab
    f.strip([-15.0, -11.1], [15.0, -11.1], 6.38, 7.2, "accent", 0.02)  # balcony rail
    # feature: tower [-7, -9.5, 2.2, 38.6, 'spire', 2.4] (evidence)
    f.walls_rect(-8.1, -5.9, -10.6, -8.4, 38.6)  # tower
    f.cylinder(-7.0, -9.5, 38.6, 41.0, 1.21, mat="roof", seg=8, r_top=0.03)
    f.arch([-8.1, -10.6], [-5.9, -10.6], 0.5, 0.85, 21.23, 22.73)  # tower window
    f.arch([-8.1, -10.6], [-5.9, -10.6], 0.5, 0.85, 37.0, 38.5)  # tower window
    # feature: tower [7, -9.5, 2.2, 38.6, 'spire', 2.4] (evidence)
    f.walls_rect(5.9, 8.1, -10.6, -8.4, 38.6)  # tower
    f.cylinder(7.0, -9.5, 38.6, 41.0, 1.21, mat="roof", seg=8, r_top=0.03)
    f.arch([5.9, -10.6], [8.1, -10.6], 0.5, 0.85, 21.23, 22.73)  # tower window
    f.arch([5.9, -10.6], [8.1, -10.6], 0.5, 0.85, 37.0, 38.5)  # tower window
    # feature: tower [-14, -9.5, 1.8, 38.0, 'spire', 2.0] (evidence)
    f.walls_rect(-14.9, -13.1, -10.4, -8.6, 38.0)  # tower
    f.cylinder(-14.0, -9.5, 38.0, 40.0, 0.99, mat="roof", seg=8, r_top=0.03)
    f.arch([-14.9, -10.4], [-13.1, -10.4], 0.5, 0.85, 20.9, 22.4)  # tower window
    f.arch([-14.9, -10.4], [-13.1, -10.4], 0.5, 0.85, 36.4, 37.9)  # tower window
    # feature: tower [14, -9.5, 1.8, 38.0, 'spire', 2.0] (evidence)
    f.walls_rect(13.1, 14.9, -10.4, -8.6, 38.0)  # tower
    f.cylinder(14.0, -9.5, 38.0, 40.0, 0.99, mat="roof", seg=8, r_top=0.03)
    f.arch([13.1, -10.4], [14.9, -10.4], 0.5, 0.85, 20.9, 22.4)  # tower window
    f.arch([13.1, -10.4], [14.9, -10.4], 0.5, 0.85, 36.4, 37.9)  # tower window
    f.walls_rect(-15.0, 15.0, -10.0, 10.0, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.strip([-15.0, -10.0], [15.0, -10.0], 7.0, 7.22, "trim", 0.07)  # belt course front
    f.strip([15.0, -10.0], [15.0, 10.0], 7.0, 7.22, "trim", 0.07)
    f.strip([-15.0, -10.0], [15.0, -10.0], 30.5, 30.72, "trim", 0.07)  # belt course front
    f.strip([15.0, -10.0], [15.0, 10.0], 30.5, 30.72, "trim", 0.07)
    f.strip([-15.0, -10.0], [15.0, -10.0], 35.95, 36.45, "trim", 0.16)  # cornice front
    f.strip([15.0, -10.0], [15.0, 10.0], 35.95, 36.45, "trim", 0.16)  # cornice side
    f.strip([15.0, 10.0], [-15.0, 10.0], 35.95, 36.45, "trim", 0.16)
    f.strip([-15.0, 10.0], [-15.0, -10.0], 35.95, 36.45, "trim", 0.16)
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
             "heightNote": '11 stories; Overture height/footprint are neighbouring tower, rejected.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'FOOTPRINT MISMATCH MAJOR: matched polygon is Sheraton block 106x80m/h112m, not Camlin; evidence-dimension form centred, held for footprint fit. T-plan simplified to rectangle.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
