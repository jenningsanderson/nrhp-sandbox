#!/usr/bin/env python3
"""Paramount Theatre (74001959), Seattle — individual manual sculpt.
Evidence read/seen: S7/photo: Paramount Theatre large brick theatre/office block, marquee entry; Photo p1 viewed 9-story block.
Footprint: Overture 2026-12-16.0 GERS 1c54d89b-a495-429b-9dad-c1a2ee466f0c, plan 88.4x41.1 m, fill 0.82, azimuth 152.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 32 m, total 35.6 m. Overture h35.6/floors9 eave 32 total 35.6.
Gaps: Marquee/auditorium simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1c54d89b-a495-429b-9dad-c1a2ee466f0c','version':3,
  'outline':[[-122.331314,47.6129005],[-122.3313095,47.6129023],[-122.3312472,47.6128332],[-122.3309652,47.6129501],[-122.3309428,47.613055],[-122.3310027,47.6131252],[-122.3311037,47.6132363],[-122.3310621,47.6132536],[-122.3314398,47.613665],[-122.3318516,47.6134858],[-122.3315124,47.6131185],[-122.331314,47.6129005]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '74001959', '1c54d89b-a495-429b-9dad-c1a2ee466f0c', 'Paramount Theatre'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 32, 35.6

def build():
    f = Frame(GERS, 152.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-54.1, 25.98, -20.77, 16.41, 32)  # main mass 80.1x37.2 m
    f.flat_roof(-54.1, 25.98, -20.77, 16.41, 32.12)
    f.box("roof", -42.08, -26.08, -24.77, -20.77, 6.5, 6.75)  # canopy/marquee
    f.walls_rect(6.97, 20.97, -1.74, 12.26, 38)  # tower
    f.flat_roof(6.97, 20.97, -1.74, 12.26, 38.12)
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.04, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.11, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.18, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.25, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.32, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.39, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.46, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.54, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.61, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.68, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.75, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.82, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.89, 2.2, 0.1, 3.26)  # ground arch front
    f.arch([-54.1, -20.77], [25.98, -20.77], 0.96, 2.2, 0.1, 3.26)  # ground arch front
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 4.51, 6.56, mullions=1)  # front floor 2
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 8.06, 10.12, mullions=1)  # front floor 3
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 11.62, 13.67, mullions=1)  # front floor 4
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 15.17, 17.23, mullions=1)  # front floor 5
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 18.73, 20.78, mullions=1)  # front floor 6
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 22.28, 24.34, mullions=1)  # front floor 7
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 25.84, 27.89, mullions=1)  # front floor 8
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.04, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.11, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.18, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.25, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.32, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.39, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.46, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.54, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.61, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.68, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.75, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.82, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.89, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([-54.1, -20.77], [25.98, -20.77], 0.96, 1.1, 29.39, 31.45, mullions=1)  # front floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 0.95, 3.01, mullions=1)  # side floor 1
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 4.51, 6.56, mullions=1)  # side floor 2
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 8.06, 10.12, mullions=1)  # side floor 3
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 11.62, 13.67, mullions=1)  # side floor 4
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 15.17, 17.23, mullions=1)  # side floor 5
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 18.73, 20.78, mullions=1)  # side floor 6
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 22.28, 24.34, mullions=1)  # side floor 7
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 25.84, 27.89, mullions=1)  # side floor 8
    f.rect([25.98, -20.77], [25.98, 16.41], 0.07, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.21, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.36, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.5, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.64, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.79, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, -20.77], [25.98, 16.41], 0.93, 1.1, 29.39, 31.45, mullions=1)  # side floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 0.95, 3.01, mullions=1)  # back floor 1
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 4.51, 6.56, mullions=1)  # back floor 2
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 8.06, 10.12, mullions=1)  # back floor 3
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 11.62, 13.67, mullions=1)  # back floor 4
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 15.17, 17.23, mullions=1)  # back floor 5
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 18.73, 20.78, mullions=1)  # back floor 6
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 22.28, 24.34, mullions=1)  # back floor 7
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 25.84, 27.89, mullions=1)  # back floor 8
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.04, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.12, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.19, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.27, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.35, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.42, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.5, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.58, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.65, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.73, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.81, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.88, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([25.98, 16.41], [-54.1, 16.41], 0.96, 1.1, 29.39, 31.45, mullions=1)  # back floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 0.95, 3.01, mullions=1)  # other floor 1
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 4.51, 6.56, mullions=1)  # other floor 2
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 8.06, 10.12, mullions=1)  # other floor 3
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 11.62, 13.67, mullions=1)  # other floor 4
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 15.17, 17.23, mullions=1)  # other floor 5
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 18.73, 20.78, mullions=1)  # other floor 6
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 22.28, 24.34, mullions=1)  # other floor 7
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 25.84, 27.89, mullions=1)  # other floor 8
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.07, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.21, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.36, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.5, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.64, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.79, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.rect([-54.1, 16.41], [-54.1, -20.77], 0.93, 1.1, 29.39, 31.45, mullions=1)  # other floor 9
    f.door([-54.1, -20.77], [25.98, -20.77], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-54.1, -20.77], [25.98, -20.77], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-54.1, 25.98, -20.77, 16.41, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-54.28, 26.16, -20.95, 16.59, 32, mat="trim", h0=31.3)  # cornice band
    f.box("wall", -54.1, 25.98, -20.77, -20.47, 32, 35.6)  # parapet front
    f.box("wall", -54.1, 25.98, 16.11, 16.41, 32, 35.6)  # parapet back
    f.box("wall", -54.1, -53.8, -20.77, 16.41, 32, 35.6)  # parapet side
    f.box("wall", 25.68, 25.98, -20.77, 16.41, 32, 35.6)  # parapet side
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
             "heightNote": 'Overture h35.6/floors9 eave 32 total 35.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Marquee/auditorium simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
