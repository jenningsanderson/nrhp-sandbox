#!/usr/bin/env python3
"""Grand Pacific Hotel (82004236), Seattle — individual manual sculpt.
Evidence read/seen: S7: brick hotel sloping site, 4-story First Ave facade / 6-story rear, rusticated limestone, 2-story arcade 9 piers 8 round arches; Photo p1 viewed under scaffold (same as Colonial).
Footprint: Overture 2026-12-16.0 GERS fdece53d-fe5f-4d0e-9fe4-d47cf40a60b6, plan 33.5x18.9 m, fill 0.98, azimuth 58.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 21 m, total 23 m. 6 stories rear; Overture h28.4 eave 21 total 23.
Gaps: Slope simplified full height; arcade as ground arches."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'fdece53d-fe5f-4d0e-9fe4-d47cf40a60b6','version':1,
  'outline':[[-122.3373753,47.6057035],[-122.3375044,47.6058506],[-122.3378778,47.6056936],[-122.3377538,47.6055492],[-122.3373753,47.6057035]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004236', 'fdece53d-fe5f-4d0e-9fe4-d47cf40a60b6', 'Grand Pacific Hotel'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 21, 23

def build():
    f = Frame(GERS, 58.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.77, 16.69, -9.59, 9.36, 21)  # main mass 33.5x18.9 m
    f.flat_roof(-16.77, 16.69, -9.59, 9.36, 21.12)
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.06, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.19, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.31, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.44, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.56, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.69, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.81, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.94, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.06, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.19, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.31, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.44, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.56, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.69, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.81, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.94, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.06, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.19, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.31, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.44, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.56, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.69, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.81, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.94, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.06, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.19, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.31, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.44, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.56, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.69, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.81, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.94, 1.1, 11.45, 13.45)  # front floor 4
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.06, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.19, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.31, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.44, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.56, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.69, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.81, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.94, 1.1, 14.95, 16.95)  # front floor 5
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.06, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.19, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.31, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.44, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.56, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.69, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.81, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([-16.77, -9.59], [16.69, -9.59], 0.94, 1.1, 18.45, 20.45)  # front floor 6
    f.arch([16.69, -9.59], [16.69, 9.36], 0.1, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([16.69, -9.59], [16.69, 9.36], 0.3, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([16.69, -9.59], [16.69, 9.36], 0.5, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([16.69, -9.59], [16.69, 9.36], 0.7, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([16.69, -9.59], [16.69, 9.36], 0.9, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([16.69, -9.59], [16.69, 9.36], 0.1, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([16.69, -9.59], [16.69, 9.36], 0.3, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([16.69, -9.59], [16.69, 9.36], 0.5, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([16.69, -9.59], [16.69, 9.36], 0.7, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([16.69, -9.59], [16.69, 9.36], 0.9, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([16.69, -9.59], [16.69, 9.36], 0.1, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([16.69, -9.59], [16.69, 9.36], 0.3, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([16.69, -9.59], [16.69, 9.36], 0.5, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([16.69, -9.59], [16.69, 9.36], 0.7, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([16.69, -9.59], [16.69, 9.36], 0.9, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([16.69, -9.59], [16.69, 9.36], 0.1, 1.1, 11.45, 13.45)  # side floor 4
    f.arch([16.69, -9.59], [16.69, 9.36], 0.3, 1.1, 11.45, 13.45)  # side floor 4
    f.arch([16.69, -9.59], [16.69, 9.36], 0.5, 1.1, 11.45, 13.45)  # side floor 4
    f.arch([16.69, -9.59], [16.69, 9.36], 0.7, 1.1, 11.45, 13.45)  # side floor 4
    f.arch([16.69, -9.59], [16.69, 9.36], 0.9, 1.1, 11.45, 13.45)  # side floor 4
    f.arch([16.69, -9.59], [16.69, 9.36], 0.1, 1.1, 14.95, 16.95)  # side floor 5
    f.arch([16.69, -9.59], [16.69, 9.36], 0.3, 1.1, 14.95, 16.95)  # side floor 5
    f.arch([16.69, -9.59], [16.69, 9.36], 0.5, 1.1, 14.95, 16.95)  # side floor 5
    f.arch([16.69, -9.59], [16.69, 9.36], 0.7, 1.1, 14.95, 16.95)  # side floor 5
    f.arch([16.69, -9.59], [16.69, 9.36], 0.9, 1.1, 14.95, 16.95)  # side floor 5
    f.arch([16.69, -9.59], [16.69, 9.36], 0.1, 1.1, 18.45, 20.45)  # side floor 6
    f.arch([16.69, -9.59], [16.69, 9.36], 0.3, 1.1, 18.45, 20.45)  # side floor 6
    f.arch([16.69, -9.59], [16.69, 9.36], 0.5, 1.1, 18.45, 20.45)  # side floor 6
    f.arch([16.69, -9.59], [16.69, 9.36], 0.7, 1.1, 18.45, 20.45)  # side floor 6
    f.arch([16.69, -9.59], [16.69, 9.36], 0.9, 1.1, 18.45, 20.45)  # side floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.07, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.21, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.36, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.5, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.64, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.79, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.93, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.07, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.21, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.36, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.5, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.64, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.79, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.93, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.07, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.21, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.36, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.5, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.64, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.79, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.93, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.07, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.21, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.36, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.5, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.64, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.79, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.93, 1.1, 11.45, 13.45)  # back floor 4
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.07, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.21, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.36, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.5, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.64, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.79, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.93, 1.1, 14.95, 16.95)  # back floor 5
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.07, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.21, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.36, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.5, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.64, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.79, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([16.69, 9.36], [-16.77, 9.36], 0.93, 1.1, 18.45, 20.45)  # back floor 6
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.1, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.3, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.5, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.7, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.9, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.1, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.3, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.5, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.7, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.9, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.1, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.3, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.5, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.7, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.9, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.1, 1.1, 11.45, 13.45)  # other floor 4
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.3, 1.1, 11.45, 13.45)  # other floor 4
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.5, 1.1, 11.45, 13.45)  # other floor 4
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.7, 1.1, 11.45, 13.45)  # other floor 4
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.9, 1.1, 11.45, 13.45)  # other floor 4
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.1, 1.1, 14.95, 16.95)  # other floor 5
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.3, 1.1, 14.95, 16.95)  # other floor 5
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.5, 1.1, 14.95, 16.95)  # other floor 5
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.7, 1.1, 14.95, 16.95)  # other floor 5
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.9, 1.1, 14.95, 16.95)  # other floor 5
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.1, 1.1, 18.45, 20.45)  # other floor 6
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.3, 1.1, 18.45, 20.45)  # other floor 6
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.5, 1.1, 18.45, 20.45)  # other floor 6
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.7, 1.1, 18.45, 20.45)  # other floor 6
    f.arch([-16.77, 9.36], [-16.77, -9.59], 0.9, 1.1, 18.45, 20.45)  # other floor 6
    f.door([-16.77, -9.59], [16.69, -9.59], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.77, -9.59], [16.69, -9.59], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.77, 16.69, -9.59, 9.36, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-16.95, 16.87, -9.77, 9.54, 21, mat="trim", h0=20.3)  # cornice band
    f.box("wall", -16.77, 16.69, -9.59, -9.29, 21, 23)  # parapet front
    f.box("wall", -16.77, 16.69, 9.06, 9.36, 21, 23)  # parapet back
    f.box("wall", -16.77, -16.47, -9.59, 9.36, 21, 23)  # parapet side
    f.box("wall", 16.39, 16.69, -9.59, 9.36, 21, 23)  # parapet side
    f.walls_rect(-16.87, 16.79, -9.69, 9.46, 7.18, mat="trim", h0=7)  # belt course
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
             "heightNote": '6 stories rear; Overture h28.4 eave 21 total 23.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Slope simplified full height; arcade as ground arches.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
