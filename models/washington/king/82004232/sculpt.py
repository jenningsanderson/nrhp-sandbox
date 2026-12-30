#!/usr/bin/env python3
"""Colonial Hotel (82004232), Seattle — individual manual sculpt.
Evidence read/seen: S7: 4/7-story brick hotel on slope, 1901 Federal addition tan pressed brick+ivory terra cotta above belt course, segmental arched windows, Palladian centre, modillion cornice; Photo p1 viewed under scaffold: arched lower bays, regular upper floors.
Footprint: Overture 2026-12-16.0 GERS beb3d483-37c4-482b-a232-4a2b5b12b9dc, plan 34.3x20.7 m, fill 0.83, azimuth 63.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 23.5 m, total 25.9 m. 7 stories Post Ave side; Overture h25.9 adopted eave 23.5 total 25.9.
Gaps: Slope split-level simplified to full 7 stories; balconies omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'beb3d483-37c4-482b-a232-4a2b5b12b9dc','version':1,
  'outline':[[-122.3376259,47.6059869],[-122.3380021,47.6058344],[-122.3378778,47.6056936],[-122.3375044,47.6058506],[-122.3375199,47.605868],[-122.3376259,47.6059869]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004232', 'beb3d483-37c4-482b-a232-4a2b5b12b9dc', 'Colonial Hotel'
WALL, ROOF, ACCENT = (0.72, 0.6, 0.45, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 23.5, 25.9

def build():
    f = Frame(GERS, 63.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-19.01, 12.24, -8.57, 10.33, 23.5)  # main mass 31.3x18.9 m
    f.flat_roof(-19.01, 12.24, -8.57, 10.33, 23.62)
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.06, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.19, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.31, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.44, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.56, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.69, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.81, 2.2, 0.1, 3.06)  # ground arch front
    f.arch([-19.01, -8.57], [12.24, -8.57], 0.94, 2.2, 0.1, 3.06)  # ground arch front
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.06, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.19, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.31, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.44, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.56, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.69, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.81, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.94, 1.1, 4.31, 6.16, mullions=1)  # front floor 2
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.06, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.19, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.31, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.44, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.56, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.69, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.81, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.94, 1.1, 7.66, 9.52, mullions=1)  # front floor 3
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.06, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.19, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.31, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.44, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.56, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.69, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.81, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.94, 1.1, 11.02, 12.88, mullions=1)  # front floor 4
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.06, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.19, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.31, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.44, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.56, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.69, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.81, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.94, 1.1, 14.38, 16.24, mullions=1)  # front floor 5
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.06, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.19, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.31, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.44, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.56, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.69, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.81, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.94, 1.1, 17.74, 19.59, mullions=1)  # front floor 6
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.06, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.19, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.31, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.44, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.56, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.69, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.81, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([-19.01, -8.57], [12.24, -8.57], 0.94, 1.1, 21.09, 22.95, mullions=1)  # front floor 7
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 0.95, 2.81, mullions=1)  # side floor 1
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 0.95, 2.81, mullions=1)  # side floor 1
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 0.95, 2.81, mullions=1)  # side floor 1
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 0.95, 2.81, mullions=1)  # side floor 1
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 0.95, 2.81, mullions=1)  # side floor 1
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 4.31, 6.16, mullions=1)  # side floor 2
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 4.31, 6.16, mullions=1)  # side floor 2
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 4.31, 6.16, mullions=1)  # side floor 2
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 4.31, 6.16, mullions=1)  # side floor 2
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 4.31, 6.16, mullions=1)  # side floor 2
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 7.66, 9.52, mullions=1)  # side floor 3
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 7.66, 9.52, mullions=1)  # side floor 3
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 7.66, 9.52, mullions=1)  # side floor 3
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 7.66, 9.52, mullions=1)  # side floor 3
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 7.66, 9.52, mullions=1)  # side floor 3
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 11.02, 12.88, mullions=1)  # side floor 4
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 11.02, 12.88, mullions=1)  # side floor 4
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 11.02, 12.88, mullions=1)  # side floor 4
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 11.02, 12.88, mullions=1)  # side floor 4
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 11.02, 12.88, mullions=1)  # side floor 4
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 14.38, 16.24, mullions=1)  # side floor 5
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 14.38, 16.24, mullions=1)  # side floor 5
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 14.38, 16.24, mullions=1)  # side floor 5
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 14.38, 16.24, mullions=1)  # side floor 5
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 14.38, 16.24, mullions=1)  # side floor 5
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 17.74, 19.59, mullions=1)  # side floor 6
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 17.74, 19.59, mullions=1)  # side floor 6
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 17.74, 19.59, mullions=1)  # side floor 6
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 17.74, 19.59, mullions=1)  # side floor 6
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 17.74, 19.59, mullions=1)  # side floor 6
    f.rect([12.24, -8.57], [12.24, 10.33], 0.1, 1.1, 21.09, 22.95, mullions=1)  # side floor 7
    f.rect([12.24, -8.57], [12.24, 10.33], 0.3, 1.1, 21.09, 22.95, mullions=1)  # side floor 7
    f.rect([12.24, -8.57], [12.24, 10.33], 0.5, 1.1, 21.09, 22.95, mullions=1)  # side floor 7
    f.rect([12.24, -8.57], [12.24, 10.33], 0.7, 1.1, 21.09, 22.95, mullions=1)  # side floor 7
    f.rect([12.24, -8.57], [12.24, 10.33], 0.9, 1.1, 21.09, 22.95, mullions=1)  # side floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 0.95, 2.81, mullions=1)  # back floor 1
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 4.31, 6.16, mullions=1)  # back floor 2
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 7.66, 9.52, mullions=1)  # back floor 3
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 11.02, 12.88, mullions=1)  # back floor 4
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 14.38, 16.24, mullions=1)  # back floor 5
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 17.74, 19.59, mullions=1)  # back floor 6
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.07, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.21, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.36, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.5, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.64, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.79, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([12.24, 10.33], [-19.01, 10.33], 0.93, 1.1, 21.09, 22.95, mullions=1)  # back floor 7
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 0.95, 2.81, mullions=1)  # other floor 1
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 0.95, 2.81, mullions=1)  # other floor 1
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 0.95, 2.81, mullions=1)  # other floor 1
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 0.95, 2.81, mullions=1)  # other floor 1
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 0.95, 2.81, mullions=1)  # other floor 1
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 4.31, 6.16, mullions=1)  # other floor 2
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 4.31, 6.16, mullions=1)  # other floor 2
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 4.31, 6.16, mullions=1)  # other floor 2
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 4.31, 6.16, mullions=1)  # other floor 2
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 4.31, 6.16, mullions=1)  # other floor 2
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 7.66, 9.52, mullions=1)  # other floor 3
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 7.66, 9.52, mullions=1)  # other floor 3
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 7.66, 9.52, mullions=1)  # other floor 3
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 7.66, 9.52, mullions=1)  # other floor 3
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 7.66, 9.52, mullions=1)  # other floor 3
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 11.02, 12.88, mullions=1)  # other floor 4
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 11.02, 12.88, mullions=1)  # other floor 4
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 11.02, 12.88, mullions=1)  # other floor 4
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 11.02, 12.88, mullions=1)  # other floor 4
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 11.02, 12.88, mullions=1)  # other floor 4
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 14.38, 16.24, mullions=1)  # other floor 5
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 14.38, 16.24, mullions=1)  # other floor 5
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 14.38, 16.24, mullions=1)  # other floor 5
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 14.38, 16.24, mullions=1)  # other floor 5
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 14.38, 16.24, mullions=1)  # other floor 5
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 17.74, 19.59, mullions=1)  # other floor 6
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 17.74, 19.59, mullions=1)  # other floor 6
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 17.74, 19.59, mullions=1)  # other floor 6
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 17.74, 19.59, mullions=1)  # other floor 6
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 17.74, 19.59, mullions=1)  # other floor 6
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.1, 1.1, 21.09, 22.95, mullions=1)  # other floor 7
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.3, 1.1, 21.09, 22.95, mullions=1)  # other floor 7
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.5, 1.1, 21.09, 22.95, mullions=1)  # other floor 7
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.7, 1.1, 21.09, 22.95, mullions=1)  # other floor 7
    f.rect([-19.01, 10.33], [-19.01, -8.57], 0.9, 1.1, 21.09, 22.95, mullions=1)  # other floor 7
    f.door([-19.01, -8.57], [12.24, -8.57], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-19.01, -8.57], [12.24, -8.57], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-19.01, 12.24, -8.57, 10.33, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-19.19, 12.42, -8.75, 10.51, 23.5, mat="trim", h0=22.8)  # cornice band
    f.box("wall", -19.01, 12.24, -8.57, -8.27, 23.5, 25.9)  # parapet front
    f.box("wall", -19.01, 12.24, 10.03, 10.33, 23.5, 25.9)  # parapet back
    f.box("wall", -19.01, -18.71, -8.57, 10.33, 23.5, 25.9)  # parapet side
    f.box("wall", 11.94, 12.24, -8.57, 10.33, 23.5, 25.9)  # parapet side
    f.walls_rect(-19.11, 12.34, -8.67, 10.43, 13.68, mat="trim", h0=13.5)  # belt course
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
             "heightNote": '7 stories Post Ave side; Overture h25.9 adopted eave 23.5 total 25.9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Slope split-level simplified to full 7 stories; balconies omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
