#!/usr/bin/env python3
"""Eagles Auditorium Building (83003338), Seattle — individual manual sculpt.
Evidence read/seen: S7: 6-story Eagles auditorium 120x175ft, steel/concrete, beige blue-flecked terra cotta, rusticated base with storefronts, giant pilasters 4 stories to cornice, segmental arch pediments; Photo p1 viewed corner.
Footprint: Overture 2026-12-16.0 GERS a1f94313-6af0-4929-8b8b-e1e8ac31ad96, plan 54.2x36.8 m, fill 0.98, azimuth 148.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 26 m, total 29 m. 6 stories; eave 26 total 29, Overture h96.7 is neighbouring tower.
Gaps: Pilasters/pediments simplified to belt/cornice; Overture h96.7 rejected."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'a1f94313-6af0-4929-8b8b-e1e8ac31ad96','version':1,
  'outline':[[-122.3320193,47.6109291],[-122.3323848,47.6113485],[-122.3328033,47.6111747],[-122.3324222,47.6107606],[-122.3320193,47.6109291]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003338', 'a1f94313-6af0-4929-8b8b-e1e8ac31ad96', 'Eagles Auditorium Building'
WALL, ROOF, ACCENT = (0.86, 0.79, 0.67, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 26, 29

def build():
    f = Frame(GERS, 148.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-26.47, 26.53, -18.6, 18.4, 26)  # main mass 53.0x37.0 m
    f.flat_roof(-26.47, 26.53, -18.6, 18.4, 26.12)
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.05, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.14, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.23, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.32, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.41, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.59, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.68, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.77, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.86, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-26.47, -18.6], [26.53, -18.6], 0.95, 2.2, 0.1, 3.8)  # ground arch front
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.05, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.14, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.23, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.32, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.41, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.5, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.59, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.68, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.77, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.86, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.95, 1.5, 5.28, 8.12, mullions=1)  # front floor 2
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.05, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.14, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.23, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.32, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.41, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.5, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.59, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.68, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.77, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.86, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.95, 1.5, 9.62, 12.45, mullions=1)  # front floor 3
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.05, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.14, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.23, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.32, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.41, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.5, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.59, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.68, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.77, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.86, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.95, 1.5, 13.95, 16.78, mullions=1)  # front floor 4
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.05, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.14, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.23, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.32, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.41, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.5, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.59, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.68, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.77, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.86, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.95, 1.5, 18.28, 21.12, mullions=1)  # front floor 5
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.05, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.14, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.23, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.32, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.41, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.5, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.59, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.68, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.77, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.86, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([-26.47, -18.6], [26.53, -18.6], 0.95, 1.5, 22.62, 25.45, mullions=1)  # front floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.06, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.19, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.31, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.44, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.56, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.69, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.81, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.94, 1.5, 0.95, 3.78, mullions=1)  # side floor 1
    f.rect([26.53, -18.6], [26.53, 18.4], 0.06, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.19, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.31, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.44, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.56, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.69, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.81, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.94, 1.5, 5.28, 8.12, mullions=1)  # side floor 2
    f.rect([26.53, -18.6], [26.53, 18.4], 0.06, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.19, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.31, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.44, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.56, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.69, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.81, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.94, 1.5, 9.62, 12.45, mullions=1)  # side floor 3
    f.rect([26.53, -18.6], [26.53, 18.4], 0.06, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.19, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.31, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.44, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.56, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.69, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.81, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.94, 1.5, 13.95, 16.78, mullions=1)  # side floor 4
    f.rect([26.53, -18.6], [26.53, 18.4], 0.06, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.19, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.31, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.44, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.56, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.69, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.81, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.94, 1.5, 18.28, 21.12, mullions=1)  # side floor 5
    f.rect([26.53, -18.6], [26.53, 18.4], 0.06, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.19, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.31, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.44, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.56, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.69, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.81, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, -18.6], [26.53, 18.4], 0.94, 1.5, 22.62, 25.45, mullions=1)  # side floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.05, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.15, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.25, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.35, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.45, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.55, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.65, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.75, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.85, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.95, 1.5, 0.95, 3.78, mullions=1)  # back floor 1
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.05, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.15, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.25, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.35, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.45, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.55, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.65, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.75, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.85, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.95, 1.5, 5.28, 8.12, mullions=1)  # back floor 2
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.05, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.15, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.25, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.35, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.45, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.55, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.65, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.75, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.85, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.95, 1.5, 9.62, 12.45, mullions=1)  # back floor 3
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.05, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.15, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.25, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.35, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.45, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.55, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.65, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.75, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.85, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.95, 1.5, 13.95, 16.78, mullions=1)  # back floor 4
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.05, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.15, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.25, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.35, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.45, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.55, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.65, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.75, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.85, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.95, 1.5, 18.28, 21.12, mullions=1)  # back floor 5
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.05, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.15, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.25, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.35, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.45, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.55, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.65, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.75, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.85, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([26.53, 18.4], [-26.47, 18.4], 0.95, 1.5, 22.62, 25.45, mullions=1)  # back floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.06, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.19, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.31, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.44, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.56, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.69, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.81, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.94, 1.5, 0.95, 3.78, mullions=1)  # other floor 1
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.06, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.19, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.31, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.44, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.56, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.69, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.81, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.94, 1.5, 5.28, 8.12, mullions=1)  # other floor 2
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.06, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.19, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.31, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.44, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.56, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.69, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.81, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.94, 1.5, 9.62, 12.45, mullions=1)  # other floor 3
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.06, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.19, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.31, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.44, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.56, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.69, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.81, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.94, 1.5, 13.95, 16.78, mullions=1)  # other floor 4
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.06, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.19, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.31, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.44, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.56, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.69, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.81, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.94, 1.5, 18.28, 21.12, mullions=1)  # other floor 5
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.06, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.19, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.31, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.44, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.56, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.69, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.81, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.rect([-26.47, 18.4], [-26.47, -18.6], 0.94, 1.5, 22.62, 25.45, mullions=1)  # other floor 6
    f.door([-26.47, -18.6], [26.53, -18.6], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-26.47, -18.6], [26.53, -18.6], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-26.47, 26.53, -18.6, 18.4, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-26.65, 26.71, -18.78, 18.58, 26, mat="trim", h0=25.2)  # cornice band
    f.box("wall", -26.47, 26.53, -18.6, -18.3, 26, 29)  # parapet front
    f.box("wall", -26.47, 26.53, 18.1, 18.4, 26, 29)  # parapet back
    f.box("wall", -26.47, -26.17, -18.6, 18.4, 26, 29)  # parapet side
    f.box("wall", 26.23, 26.53, -18.6, 18.4, 26, 29)  # parapet side
    f.walls_rect(-26.57, 26.63, -18.7, 18.5, 5.18, mat="trim", h0=5)  # belt course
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
             "heightNote": '6 stories; eave 26 total 29, Overture h96.7 is neighbouring tower.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Pilasters/pediments simplified to belt/cornice; Overture h96.7 rejected.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
