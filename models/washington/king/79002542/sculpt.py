#!/usr/bin/env python3
"""U.S. Immigrant Station and Assay Office (79002542), Seattle — individual manual sculpt.
Evidence read/seen: S7: large 4-story immigrant station marble Corinthian columns/pilasters main entry; Photo p1 viewed brick block arched windows hip roof.
Footprint: Overture 2026-12-16.0 GERS f10d5528-a905-430b-8673-dab6fc6fea05, plan 73.0x24.8 m, fill 0.99, azimuth 126.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 20 m. 4 stories; Overture h11.2/floors4 eave 16 ridge 20.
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
 {'gersId':'f10d5528-a905-430b-8673-dab6fc6fea05','version':2,
  'outline':[[-122.3265972,47.5950099],[-122.3273764,47.5954026],[-122.3275744,47.595224],[-122.3267951,47.5948313],[-122.3265972,47.5950099]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002542', 'f10d5528-a905-430b-8673-dab6fc6fea05', 'U.S. Immigrant Station and Assay Office'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 16, 20

def build():
    f = Frame(GERS, 126.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-36.53, 36.52, -12.4, 12.4, 16)  # main mass 73.0x24.8 m
    f.hip_roof(-36.53, 36.52, -12.4, 12.4, 16, 20, 7.94, over=0.35)
    f.gable_roof(-7, 7, -16, -12.4, 12, 13.4, axis="y", over=0.25)  # porch roof
    f.column(-6.7, -15.7, 0, 11.6, r=0.14)  # porch column
    f.column(-4.02, -15.7, 0, 11.6, r=0.14)  # porch column
    f.column(-1.34, -15.7, 0, 11.6, r=0.14)  # porch column
    f.column(1.34, -15.7, 0, 11.6, r=0.14)  # porch column
    f.column(4.02, -15.7, 0, 11.6, r=0.14)  # porch column
    f.column(6.7, -15.7, 0, 11.6, r=0.14)  # porch column
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.03, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.1, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.17, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.23, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.3, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.37, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.43, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.57, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.63, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.7, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.77, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.83, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.9, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.97, 1.6, 0.95, 3.45)  # front floor 1
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.03, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.1, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.17, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.23, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.3, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.37, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.43, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.5, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.57, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.63, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.7, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.77, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.83, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.9, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.97, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.03, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.1, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.17, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.23, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.3, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.37, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.43, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.5, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.57, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.63, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.7, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.77, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.83, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.9, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.97, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.03, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.1, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.17, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.23, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.3, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.37, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.43, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.5, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.57, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.63, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.7, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.77, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.83, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.9, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-36.53, -12.4], [36.52, -12.4], 0.97, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([36.52, -12.4], [36.52, 12.4], 0.1, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([36.52, -12.4], [36.52, 12.4], 0.3, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([36.52, -12.4], [36.52, 12.4], 0.5, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([36.52, -12.4], [36.52, 12.4], 0.7, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([36.52, -12.4], [36.52, 12.4], 0.9, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([36.52, -12.4], [36.52, 12.4], 0.1, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([36.52, -12.4], [36.52, 12.4], 0.3, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([36.52, -12.4], [36.52, 12.4], 0.5, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([36.52, -12.4], [36.52, 12.4], 0.7, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([36.52, -12.4], [36.52, 12.4], 0.9, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([36.52, -12.4], [36.52, 12.4], 0.1, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([36.52, -12.4], [36.52, 12.4], 0.3, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([36.52, -12.4], [36.52, 12.4], 0.5, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([36.52, -12.4], [36.52, 12.4], 0.7, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([36.52, -12.4], [36.52, 12.4], 0.9, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([36.52, -12.4], [36.52, 12.4], 0.1, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([36.52, -12.4], [36.52, 12.4], 0.3, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([36.52, -12.4], [36.52, 12.4], 0.5, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([36.52, -12.4], [36.52, 12.4], 0.7, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([36.52, -12.4], [36.52, 12.4], 0.9, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.04, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.11, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.18, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.25, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.32, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.39, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.46, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.54, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.61, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.68, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.75, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.82, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.89, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.96, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.04, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.11, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.18, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.25, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.32, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.39, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.46, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.54, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.61, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.68, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.75, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.82, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.89, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.96, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.04, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.11, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.18, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.25, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.32, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.39, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.46, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.54, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.61, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.68, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.75, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.82, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.89, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.96, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.04, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.11, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.18, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.25, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.32, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.39, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.46, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.54, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.61, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.68, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.75, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.82, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.89, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([36.52, 12.4], [-36.53, 12.4], 0.96, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.1, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.3, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.5, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.7, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.9, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.1, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.3, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.5, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.7, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.9, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.1, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.3, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.5, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.7, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.9, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.1, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.3, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.5, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.7, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-36.53, 12.4], [-36.53, -12.4], 0.9, 1.6, 12.95, 15.45)  # other floor 4
    f.door([-36.53, -12.4], [36.52, -12.4], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-36.53, -12.4], [36.52, -12.4], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-36.53, 36.52, -12.4, 12.4, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-36.63, 36.62, -12.5, 12.5, 4.38, mat="trim", h0=4.2)  # belt course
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
             "heightNote": '4 stories; Overture h11.2/floors4 eave 16 ridge 20.'}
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
