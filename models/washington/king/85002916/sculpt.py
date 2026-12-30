#!/usr/bin/env python3
"""Queen Anne High School (85002916), Seattle — individual manual sculpt.
Evidence read/seen: S7: 4 stories+attic buff pressed brick school, rusticated basement/1st, terra-cotta courses, column portico, projecting wings; Photo p1 aerial campus.
Footprint: Overture 2026-12-16.0 GERS 91a749f0-1162-46ec-b45a-15e7ed88ce0e, plan 152.6x87.9 m, fill 0.36, azimuth 17.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 17 m, total 21 m. 4+attic; Overture h14/floors5 eave 17 ridge 21.
Gaps: Campus footprint fill 0.36 wings simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '85002916', '91a749f0-1162-46ec-b45a-15e7ed88ce0e', 'Queen Anne High School'
WALL, ROOF, ACCENT = (0.74, 0.62, 0.47, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 17, 21

def build():
    f = Frame(GERS, 17.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-47.5, 47.5, -21, 21, 17)  # main mass 95.0x42.0 m
    f.hip_roof(-47.5, 47.5, -21, 21, 17, 21, 13.44, over=0.35)
    f.gable_roof(-8, 8, -25, -21, 10, 11.4, axis="y", over=0.25)  # porch roof
    f.column(-7.7, -24.7, 0, 9.6, r=0.14)  # porch column
    f.column(-2.57, -24.7, 0, 9.6, r=0.14)  # porch column
    f.column(2.57, -24.7, 0, 9.6, r=0.14)  # porch column
    f.column(7.7, -24.7, 0, 9.6, r=0.14)  # porch column
    f.walls_rect(-45.1, -27.1, -21, 21, 17)  # cross-gable wing
    f.gable_roof(-45.1, -27.1, -21, 21, 17, 21.5, axis="y", over=0.3)
    f.walls_rect(27.1, 45.1, -21, 21, 17)  # cross-gable wing
    f.gable_roof(27.1, 45.1, -21, 21, 17, 21.5, axis="y", over=0.3)
    f.walls_rect(-1.1, 1.1, -1.1, 1.1, 19.2, h0=17)  # cupola
    f.hip_roof(-1.1, 1.1, -1.1, 1.1, 19.2, 21, 0.9, over=0.2)
    f.rect([-47.5, -21], [47.5, -21], 0.03, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.09, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.16, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.22, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.28, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.34, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.41, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.59, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.66, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.72, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.78, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.84, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.91, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.97, 1.6, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-47.5, -21], [47.5, -21], 0.03, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.09, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.16, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.22, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.28, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.34, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.41, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.47, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.53, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.59, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.66, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.72, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.78, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.84, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.91, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.97, 1.6, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-47.5, -21], [47.5, -21], 0.03, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.09, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.16, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.22, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.28, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.34, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.41, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.47, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.53, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.59, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.66, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.72, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.78, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.84, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.91, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.97, 1.6, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-47.5, -21], [47.5, -21], 0.03, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.09, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.16, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.22, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.28, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.34, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.41, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.47, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.53, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.59, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.66, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.72, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.78, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.84, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.91, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.97, 1.6, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-47.5, -21], [47.5, -21], 0.03, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.09, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.16, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.22, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.28, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.34, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.41, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.47, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.53, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.59, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.66, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.72, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.78, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.84, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.91, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-47.5, -21], [47.5, -21], 0.97, 1.6, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([47.5, -21], [47.5, 21], 0.07, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.21, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.36, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.5, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.64, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.79, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.93, 1.6, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([47.5, -21], [47.5, 21], 0.07, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.21, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.36, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.5, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.64, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.79, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.93, 1.6, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([47.5, -21], [47.5, 21], 0.07, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.21, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.36, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.5, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.64, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.79, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.93, 1.6, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([47.5, -21], [47.5, 21], 0.07, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.21, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.36, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.5, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.64, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.79, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.93, 1.6, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([47.5, -21], [47.5, 21], 0.07, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, -21], [47.5, 21], 0.21, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, -21], [47.5, 21], 0.36, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, -21], [47.5, 21], 0.5, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, -21], [47.5, 21], 0.64, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, -21], [47.5, 21], 0.79, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, -21], [47.5, 21], 0.93, 1.6, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.03, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.1, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.17, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.23, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.3, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.37, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.43, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.5, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.57, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.63, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.7, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.77, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.83, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.9, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.97, 1.6, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([47.5, 21], [-47.5, 21], 0.03, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.1, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.17, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.23, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.3, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.37, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.43, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.5, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.57, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.63, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.7, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.77, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.83, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.9, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.97, 1.6, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([47.5, 21], [-47.5, 21], 0.03, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.1, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.17, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.23, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.3, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.37, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.43, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.5, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.57, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.63, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.7, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.77, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.83, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.9, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.97, 1.6, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([47.5, 21], [-47.5, 21], 0.03, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.1, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.17, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.23, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.3, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.37, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.43, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.5, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.57, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.63, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.7, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.77, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.83, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.9, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.97, 1.6, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([47.5, 21], [-47.5, 21], 0.03, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.1, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.17, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.23, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.3, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.37, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.43, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.5, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.57, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.63, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.7, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.77, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.83, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.9, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([47.5, 21], [-47.5, 21], 0.97, 1.6, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.07, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.21, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.36, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.5, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.64, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.79, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.93, 1.6, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-47.5, 21], [-47.5, -21], 0.07, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.21, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.36, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.5, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.64, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.79, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.93, 1.6, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-47.5, 21], [-47.5, -21], 0.07, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.21, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.36, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.5, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.64, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.79, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.93, 1.6, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-47.5, 21], [-47.5, -21], 0.07, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.21, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.36, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.5, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.64, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.79, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.93, 1.6, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-47.5, 21], [-47.5, -21], 0.07, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.21, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.36, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.5, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.64, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.79, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-47.5, 21], [-47.5, -21], 0.93, 1.6, 14.55, 16.45, mullions=1)  # other floor 5
    f.door([-47.5, -21], [47.5, -21], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-47.5, -21], [47.5, -21], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-47.5, 47.5, -21, 21, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '4+attic; Overture h14/floors5 eave 17 ridge 21.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Campus footprint fill 0.36 wings simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
