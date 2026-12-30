#!/usr/bin/env python3
"""Rainier Club (76001889), Seattle — individual manual sculpt.
Evidence read/seen: S7: 5-story brick club, 6 stories south slope; Photo p1 viewed ivy-covered Jacobethan block steep gables dormers.
Footprint: Overture 2026-12-16.0 GERS 9f3029a8-ded7-41e6-8be9-cfa8da0cf5c4, plan 50.1x27.0 m, fill 0.95, azimuth 148.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 20 m, total 26 m. 5-6 stories; Overture h25.9/floors5 eave 20 ridge 26.
Gaps: Ivy omitted; provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'9f3029a8-ded7-41e6-8be9-cfa8da0cf5c4','version':1,
  'outline':[[-122.3314827,47.6053592],[-122.3316349,47.6055263],[-122.3319396,47.6054],[-122.331693,47.6051295],[-122.3315892,47.6050156],[-122.3313715,47.6051058],[-122.3313176,47.6051281],[-122.3313934,47.6052112],[-122.3313763,47.6052183],[-122.3314185,47.6052651],[-122.331495,47.605354],[-122.3314827,47.6053592]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '76001889', '9f3029a8-ded7-41e6-8be9-cfa8da0cf5c4', 'Rainier Club'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 20, 26

def build():
    f = Frame(GERS, 148.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-30.94, 19.13, -18.21, 8.79, 20)  # main mass 50.1x27.0 m
    f.gable_roof(-30.94, 19.13, -18.21, 8.79, 20, 26, axis="x", over=0.35)
    f.walls_rect(-26.93, -14.93, -18.21, 8.79, 20)  # cross-gable wing
    f.gable_roof(-26.93, -14.93, -18.21, 8.79, 20, 26.5, axis="y", over=0.3)
    f.walls_rect(-9.4, 2.6, -18.21, 8.79, 20)  # cross-gable wing
    f.gable_roof(-9.4, 2.6, -18.21, 8.79, 20, 26.5, axis="y", over=0.3)
    f.walls_rect(7.12, 19.12, -18.21, 8.79, 20)  # cross-gable wing
    f.gable_roof(7.12, 19.12, -18.21, 8.79, 20, 26.5, axis="y", over=0.3)
    f.walls_rect(-26.63, -25.23, -14.15, -12.55, 21.5, h0=19.6)  # dormer
    f.gable_roof(-26.63, -25.23, -14.15, -12.55, 21.5, 22.3, axis="y", over=0.15)
    f.rect([-26.63, -14.15], [-25.23, -14.15], 0.5, 0.8, 20.1, 21.3)
    f.walls_rect(-16.62, -15.22, -14.15, -12.55, 21.5, h0=19.6)  # dormer
    f.gable_roof(-16.62, -15.22, -14.15, -12.55, 21.5, 22.3, axis="y", over=0.15)
    f.rect([-16.62, -14.15], [-15.22, -14.15], 0.5, 0.8, 20.1, 21.3)
    f.walls_rect(-6.61, -5.21, -14.15, -12.55, 21.5, h0=19.6)  # dormer
    f.gable_roof(-6.61, -5.21, -14.15, -12.55, 21.5, 22.3, axis="y", over=0.15)
    f.rect([-6.61, -14.15], [-5.21, -14.15], 0.5, 0.8, 20.1, 21.3)
    f.walls_rect(3.41, 4.81, -14.15, -12.55, 21.5, h0=19.6)  # dormer
    f.gable_roof(3.41, 4.81, -14.15, -12.55, 21.5, 22.3, axis="y", over=0.15)
    f.rect([3.41, -14.15], [4.81, -14.15], 0.5, 0.8, 20.1, 21.3)
    f.walls_rect(13.42, 14.82, -14.15, -12.55, 21.5, h0=19.6)  # dormer
    f.gable_roof(13.42, 14.82, -14.15, -12.55, 21.5, 22.3, axis="y", over=0.15)
    f.rect([13.42, -14.15], [14.82, -14.15], 0.5, 0.8, 20.1, 21.3)
    f.chimney(-10.91, 0.69, 18.5, 27.5, w=1.1)
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.04, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.12, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.21, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.29, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.38, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.46, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.54, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.62, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.71, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.79, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.88, 2.2, 0.1, 3.03)  # ground arch front
    f.arch([-30.94, -18.21], [19.13, -18.21], 0.96, 2.2, 0.1, 3.03)  # ground arch front
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.04, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.12, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.21, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.29, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.38, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.46, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.54, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.62, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.71, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.79, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.88, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.96, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.04, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.12, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.21, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.29, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.38, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.46, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.54, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.62, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.71, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.79, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.88, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.96, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.04, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.12, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.21, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.29, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.38, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.46, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.54, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.62, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.71, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.79, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.88, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.96, 1.1, 10.95, 12.78, mullions=1)  # front floor 4
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.04, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.12, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.21, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.29, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.38, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.46, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.54, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.62, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.71, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.79, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.88, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.96, 1.1, 14.28, 16.12, mullions=1)  # front floor 5
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.04, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.12, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.21, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.29, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.38, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.46, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.54, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.62, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.71, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.79, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.88, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([-30.94, -18.21], [19.13, -18.21], 0.96, 1.1, 17.62, 19.45, mullions=1)  # front floor 6
    f.rect([19.13, -18.21], [19.13, 8.79], 0.08, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([19.13, -18.21], [19.13, 8.79], 0.25, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([19.13, -18.21], [19.13, 8.79], 0.42, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([19.13, -18.21], [19.13, 8.79], 0.58, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([19.13, -18.21], [19.13, 8.79], 0.75, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([19.13, -18.21], [19.13, 8.79], 0.92, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([19.13, -18.21], [19.13, 8.79], 0.08, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([19.13, -18.21], [19.13, 8.79], 0.25, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([19.13, -18.21], [19.13, 8.79], 0.42, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([19.13, -18.21], [19.13, 8.79], 0.58, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([19.13, -18.21], [19.13, 8.79], 0.75, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([19.13, -18.21], [19.13, 8.79], 0.92, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([19.13, -18.21], [19.13, 8.79], 0.08, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([19.13, -18.21], [19.13, 8.79], 0.25, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([19.13, -18.21], [19.13, 8.79], 0.42, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([19.13, -18.21], [19.13, 8.79], 0.58, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([19.13, -18.21], [19.13, 8.79], 0.75, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([19.13, -18.21], [19.13, 8.79], 0.92, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([19.13, -18.21], [19.13, 8.79], 0.08, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([19.13, -18.21], [19.13, 8.79], 0.25, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([19.13, -18.21], [19.13, 8.79], 0.42, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([19.13, -18.21], [19.13, 8.79], 0.58, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([19.13, -18.21], [19.13, 8.79], 0.75, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([19.13, -18.21], [19.13, 8.79], 0.92, 1.1, 10.95, 12.78, mullions=1)  # side floor 4
    f.rect([19.13, -18.21], [19.13, 8.79], 0.08, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([19.13, -18.21], [19.13, 8.79], 0.25, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([19.13, -18.21], [19.13, 8.79], 0.42, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([19.13, -18.21], [19.13, 8.79], 0.58, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([19.13, -18.21], [19.13, 8.79], 0.75, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([19.13, -18.21], [19.13, 8.79], 0.92, 1.1, 14.28, 16.12, mullions=1)  # side floor 5
    f.rect([19.13, -18.21], [19.13, 8.79], 0.08, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([19.13, -18.21], [19.13, 8.79], 0.25, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([19.13, -18.21], [19.13, 8.79], 0.42, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([19.13, -18.21], [19.13, 8.79], 0.58, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([19.13, -18.21], [19.13, 8.79], 0.75, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([19.13, -18.21], [19.13, 8.79], 0.92, 1.1, 17.62, 19.45, mullions=1)  # side floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.05, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.14, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.23, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.32, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.41, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.5, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.59, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.68, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.77, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.86, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.95, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.05, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.14, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.23, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.32, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.41, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.5, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.59, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.68, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.77, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.86, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.95, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.05, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.14, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.23, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.32, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.41, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.5, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.59, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.68, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.77, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.86, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.95, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.05, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.14, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.23, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.32, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.41, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.5, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.59, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.68, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.77, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.86, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.95, 1.1, 10.95, 12.78, mullions=1)  # back floor 4
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.05, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.14, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.23, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.32, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.41, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.5, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.59, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.68, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.77, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.86, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.95, 1.1, 14.28, 16.12, mullions=1)  # back floor 5
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.05, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.14, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.23, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.32, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.41, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.5, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.59, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.68, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.77, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.86, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([19.13, 8.79], [-30.94, 8.79], 0.95, 1.1, 17.62, 19.45, mullions=1)  # back floor 6
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.08, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.25, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.42, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.58, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.75, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.92, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.08, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.25, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.42, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.58, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.75, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.92, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.08, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.25, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.42, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.58, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.75, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.92, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.08, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.25, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.42, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.58, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.75, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.92, 1.1, 10.95, 12.78, mullions=1)  # other floor 4
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.08, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.25, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.42, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.58, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.75, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.92, 1.1, 14.28, 16.12, mullions=1)  # other floor 5
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.08, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.25, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.42, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.58, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.75, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.rect([-30.94, 8.79], [-30.94, -18.21], 0.92, 1.1, 17.62, 19.45, mullions=1)  # other floor 6
    f.door([-30.94, -18.21], [19.13, -18.21], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-30.94, -18.21], [19.13, -18.21], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-30.94, 19.13, -18.21, 8.79, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '5-6 stories; Overture h25.9/floors5 eave 20 ridge 26.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Ivy omitted; provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
