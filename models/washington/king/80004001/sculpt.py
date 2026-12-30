#!/usr/bin/env python3
"""De La Mar Apartments (80004001), Seattle — individual manual sculpt.
Evidence read/seen: S7: U-shaped yellow-brick neo-classic apartment block, rusticated terra-cotta base, ivory pilasters 3 stories, pedimented main windows, Doric entablature+balustrade, courtyard; Photo p1 viewed: ornate U block on slope.
Footprint: Overture 2026-12-16.0 GERS 2c9ddd32-5109-44c7-8945-12bf506b7ffa, plan 34.4x39.5 m, fill 0.71, azimuth 4.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 18 m. Base+4 stories photo; Overture floors7/h10 slope-confused, eave 16 total 18.
Gaps: Terra-cotta ornament simplified to belt/cornice; slope simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'2c9ddd32-5109-44c7-8945-12bf506b7ffa','version':2,
  'outline':[[-122.3591764,47.6266476],[-122.3591786,47.6263643],[-122.3590607,47.6263639],[-122.3590605,47.6263858],[-122.3588057,47.626385],[-122.3588059,47.626368],[-122.3586812,47.6263675],[-122.3586791,47.626649],[-122.3588658,47.6266497],[-122.358867,47.6264936],[-122.3589953,47.626494],[-122.3589941,47.626647],[-122.3591764,47.6266476]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '80004001', '2c9ddd32-5109-44c7-8945-12bf506b7ffa', 'De La Mar Apartments'
WALL, ROOF, ACCENT = (0.78, 0.66, 0.48, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 16, 18

def build():
    f = Frame(GERS, 4.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.04, 16.92, 4.04, 16.7, 16)  # wing 0
    f.flat_roof(-12.04, 16.92, 4.04, 16.7, 16.12)
    f.walls_rect(-12.04, -2.77, -16.6, 16.7, 16)  # wing 1
    f.flat_roof(-12.04, -2.77, -16.6, 16.7, 16.12)
    f.walls_rect(7.65, 16.92, -16.6, 16.7, 16)  # wing 2
    f.flat_roof(7.65, 16.92, -16.6, 16.7, 16.12)
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.06, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.17, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.28, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.39, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.61, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.72, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.83, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.94, 1.1, 0.95, 2.65, mullions=1)  # front floor 1
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.06, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.17, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.28, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.39, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.5, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.61, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.72, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.83, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.94, 1.1, 4.15, 5.85, mullions=1)  # front floor 2
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.06, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.17, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.28, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.39, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.5, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.61, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.72, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.83, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.94, 1.1, 7.35, 9.05, mullions=1)  # front floor 3
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.06, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.17, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.28, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.39, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.5, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.61, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.72, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.83, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.94, 1.1, 10.55, 12.25, mullions=1)  # front floor 4
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.06, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.17, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.28, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.39, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.5, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.61, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.72, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.83, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([-12.04, -16.6], [16.92, -16.6], 0.94, 1.1, 13.75, 15.45, mullions=1)  # front floor 5
    f.rect([16.92, -16.6], [16.92, 16.7], 0.08, 1.1, 0.95, 2.65, mullions=1)  # side floor 1
    f.rect([16.92, -16.6], [16.92, 16.7], 0.25, 1.1, 0.95, 2.65, mullions=1)  # side floor 1
    f.rect([16.92, -16.6], [16.92, 16.7], 0.42, 1.1, 0.95, 2.65, mullions=1)  # side floor 1
    f.rect([16.92, -16.6], [16.92, 16.7], 0.58, 1.1, 0.95, 2.65, mullions=1)  # side floor 1
    f.rect([16.92, -16.6], [16.92, 16.7], 0.75, 1.1, 0.95, 2.65, mullions=1)  # side floor 1
    f.rect([16.92, -16.6], [16.92, 16.7], 0.92, 1.1, 0.95, 2.65, mullions=1)  # side floor 1
    f.rect([16.92, -16.6], [16.92, 16.7], 0.08, 1.1, 4.15, 5.85, mullions=1)  # side floor 2
    f.rect([16.92, -16.6], [16.92, 16.7], 0.25, 1.1, 4.15, 5.85, mullions=1)  # side floor 2
    f.rect([16.92, -16.6], [16.92, 16.7], 0.42, 1.1, 4.15, 5.85, mullions=1)  # side floor 2
    f.rect([16.92, -16.6], [16.92, 16.7], 0.58, 1.1, 4.15, 5.85, mullions=1)  # side floor 2
    f.rect([16.92, -16.6], [16.92, 16.7], 0.75, 1.1, 4.15, 5.85, mullions=1)  # side floor 2
    f.rect([16.92, -16.6], [16.92, 16.7], 0.92, 1.1, 4.15, 5.85, mullions=1)  # side floor 2
    f.rect([16.92, -16.6], [16.92, 16.7], 0.08, 1.1, 7.35, 9.05, mullions=1)  # side floor 3
    f.rect([16.92, -16.6], [16.92, 16.7], 0.25, 1.1, 7.35, 9.05, mullions=1)  # side floor 3
    f.rect([16.92, -16.6], [16.92, 16.7], 0.42, 1.1, 7.35, 9.05, mullions=1)  # side floor 3
    f.rect([16.92, -16.6], [16.92, 16.7], 0.58, 1.1, 7.35, 9.05, mullions=1)  # side floor 3
    f.rect([16.92, -16.6], [16.92, 16.7], 0.75, 1.1, 7.35, 9.05, mullions=1)  # side floor 3
    f.rect([16.92, -16.6], [16.92, 16.7], 0.92, 1.1, 7.35, 9.05, mullions=1)  # side floor 3
    f.rect([16.92, -16.6], [16.92, 16.7], 0.08, 1.1, 10.55, 12.25, mullions=1)  # side floor 4
    f.rect([16.92, -16.6], [16.92, 16.7], 0.25, 1.1, 10.55, 12.25, mullions=1)  # side floor 4
    f.rect([16.92, -16.6], [16.92, 16.7], 0.42, 1.1, 10.55, 12.25, mullions=1)  # side floor 4
    f.rect([16.92, -16.6], [16.92, 16.7], 0.58, 1.1, 10.55, 12.25, mullions=1)  # side floor 4
    f.rect([16.92, -16.6], [16.92, 16.7], 0.75, 1.1, 10.55, 12.25, mullions=1)  # side floor 4
    f.rect([16.92, -16.6], [16.92, 16.7], 0.92, 1.1, 10.55, 12.25, mullions=1)  # side floor 4
    f.rect([16.92, -16.6], [16.92, 16.7], 0.08, 1.1, 13.75, 15.45, mullions=1)  # side floor 5
    f.rect([16.92, -16.6], [16.92, 16.7], 0.25, 1.1, 13.75, 15.45, mullions=1)  # side floor 5
    f.rect([16.92, -16.6], [16.92, 16.7], 0.42, 1.1, 13.75, 15.45, mullions=1)  # side floor 5
    f.rect([16.92, -16.6], [16.92, 16.7], 0.58, 1.1, 13.75, 15.45, mullions=1)  # side floor 5
    f.rect([16.92, -16.6], [16.92, 16.7], 0.75, 1.1, 13.75, 15.45, mullions=1)  # side floor 5
    f.rect([16.92, -16.6], [16.92, 16.7], 0.92, 1.1, 13.75, 15.45, mullions=1)  # side floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.06, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.19, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.31, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.44, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.56, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.69, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.81, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.94, 1.1, 0.95, 2.65, mullions=1)  # back floor 1
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.06, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.19, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.31, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.44, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.56, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.69, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.81, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.94, 1.1, 4.15, 5.85, mullions=1)  # back floor 2
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.06, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.19, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.31, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.44, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.56, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.69, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.81, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.94, 1.1, 7.35, 9.05, mullions=1)  # back floor 3
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.06, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.19, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.31, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.44, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.56, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.69, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.81, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.94, 1.1, 10.55, 12.25, mullions=1)  # back floor 4
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.06, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.19, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.31, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.44, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.56, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.69, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.81, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([16.92, 16.7], [-12.04, 16.7], 0.94, 1.1, 13.75, 15.45, mullions=1)  # back floor 5
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.08, 1.1, 0.95, 2.65, mullions=1)  # other floor 1
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.25, 1.1, 0.95, 2.65, mullions=1)  # other floor 1
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.42, 1.1, 0.95, 2.65, mullions=1)  # other floor 1
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.58, 1.1, 0.95, 2.65, mullions=1)  # other floor 1
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.75, 1.1, 0.95, 2.65, mullions=1)  # other floor 1
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.92, 1.1, 0.95, 2.65, mullions=1)  # other floor 1
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.08, 1.1, 4.15, 5.85, mullions=1)  # other floor 2
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.25, 1.1, 4.15, 5.85, mullions=1)  # other floor 2
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.42, 1.1, 4.15, 5.85, mullions=1)  # other floor 2
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.58, 1.1, 4.15, 5.85, mullions=1)  # other floor 2
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.75, 1.1, 4.15, 5.85, mullions=1)  # other floor 2
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.92, 1.1, 4.15, 5.85, mullions=1)  # other floor 2
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.08, 1.1, 7.35, 9.05, mullions=1)  # other floor 3
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.25, 1.1, 7.35, 9.05, mullions=1)  # other floor 3
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.42, 1.1, 7.35, 9.05, mullions=1)  # other floor 3
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.58, 1.1, 7.35, 9.05, mullions=1)  # other floor 3
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.75, 1.1, 7.35, 9.05, mullions=1)  # other floor 3
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.92, 1.1, 7.35, 9.05, mullions=1)  # other floor 3
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.08, 1.1, 10.55, 12.25, mullions=1)  # other floor 4
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.25, 1.1, 10.55, 12.25, mullions=1)  # other floor 4
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.42, 1.1, 10.55, 12.25, mullions=1)  # other floor 4
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.58, 1.1, 10.55, 12.25, mullions=1)  # other floor 4
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.75, 1.1, 10.55, 12.25, mullions=1)  # other floor 4
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.92, 1.1, 10.55, 12.25, mullions=1)  # other floor 4
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.08, 1.1, 13.75, 15.45, mullions=1)  # other floor 5
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.25, 1.1, 13.75, 15.45, mullions=1)  # other floor 5
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.42, 1.1, 13.75, 15.45, mullions=1)  # other floor 5
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.58, 1.1, 13.75, 15.45, mullions=1)  # other floor 5
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.75, 1.1, 13.75, 15.45, mullions=1)  # other floor 5
    f.rect([-12.04, 16.7], [-12.04, -16.6], 0.92, 1.1, 13.75, 15.45, mullions=1)  # other floor 5
    f.door([-12.04, -16.6], [16.92, -16.6], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.04, -16.6], [16.92, -16.6], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.04, 16.92, -16.6, 16.7, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-12.22, 17.1, -16.78, 16.88, 16, mat="trim", h0=15.3)  # cornice band
    f.walls_rect(-12.14, 17.02, -16.7, 16.8, 3.78, mat="trim", h0=3.6)  # belt course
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
             "heightNote": 'Base+4 stories photo; Overture floors7/h10 slope-confused, eave 16 total 18.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Terra-cotta ornament simplified to belt/cornice; slope simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
