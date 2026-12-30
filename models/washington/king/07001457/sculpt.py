#!/usr/bin/env python3
"""Palmer, A.L., Building (07001457), Seattle — individual manual sculpt.
Evidence read/seen: S7: 6-story Beaux Arts red brick/terra-cotta 80x130ft heavy timber interior; Photo p1 viewed arched top windows, water tower. Match provisional dist 418m name Heritage.
Footprint: Overture 2026-12-16.0 GERS 98a9dd20-b35b-4cf4-b755-e53273a418a8, plan 36.5x34.2 m, fill 1.0, azimuth 179.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 24 m, total 27 m. 6 stories; Overture h29.8/floors5 eave 24 total 27.
Gaps: Provisional match; water tower simplified stack."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'98a9dd20-b35b-4cf4-b755-e53273a418a8','version':1,
  'outline':[[-122.3335649,47.5987837],[-122.3335655,47.5991139],[-122.3340206,47.5991135],[-122.33402,47.5987834],[-122.3335649,47.5987837]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '07001457', '98a9dd20-b35b-4cf4-b755-e53273a418a8', 'Palmer, A.L., Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 24, 27

def build():
    f = Frame(GERS, 179.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-20, 20, -12, 12, 24)  # main mass 40.0x24.0 m
    f.flat_roof(-20, 20, -12, 12, 24.12)
    f.cylinder(-14, 7.2, 0, 33, 2.6, seg=14)  # stack/silo
    f.rect([-20, -12], [20, -12], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.17, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.28, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.39, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.61, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.72, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.83, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20, -12], [20, -12], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.arch([-20, -12], [20, -12], 0.06, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.17, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.28, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.39, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.5, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.61, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.72, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.83, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.94, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-20, -12], [20, -12], 0.06, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.17, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.28, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.39, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.5, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.61, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.72, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.83, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.94, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-20, -12], [20, -12], 0.06, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.17, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.28, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.39, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.5, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.61, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.72, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.83, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.94, 1.8, 12.95, 15.45)  # front floor 4
    f.arch([-20, -12], [20, -12], 0.06, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.17, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.28, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.39, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.5, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.61, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.72, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.83, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.94, 1.8, 16.95, 19.45)  # front floor 5
    f.arch([-20, -12], [20, -12], 0.06, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.17, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.28, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.39, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.5, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.61, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.72, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.83, 1.8, 20.95, 23.45)  # front floor 6
    f.arch([-20, -12], [20, -12], 0.94, 1.8, 20.95, 23.45)  # front floor 6
    f.rect([20, -12], [20, 12], 0.08, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([20, -12], [20, 12], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([20, -12], [20, 12], 0.42, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([20, -12], [20, 12], 0.58, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([20, -12], [20, 12], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([20, -12], [20, 12], 0.92, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.arch([20, -12], [20, 12], 0.08, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([20, -12], [20, 12], 0.25, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([20, -12], [20, 12], 0.42, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([20, -12], [20, 12], 0.58, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([20, -12], [20, 12], 0.75, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([20, -12], [20, 12], 0.92, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([20, -12], [20, 12], 0.08, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([20, -12], [20, 12], 0.25, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([20, -12], [20, 12], 0.42, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([20, -12], [20, 12], 0.58, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([20, -12], [20, 12], 0.75, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([20, -12], [20, 12], 0.92, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([20, -12], [20, 12], 0.08, 1.8, 12.95, 15.45)  # side floor 4
    f.arch([20, -12], [20, 12], 0.25, 1.8, 12.95, 15.45)  # side floor 4
    f.arch([20, -12], [20, 12], 0.42, 1.8, 12.95, 15.45)  # side floor 4
    f.arch([20, -12], [20, 12], 0.58, 1.8, 12.95, 15.45)  # side floor 4
    f.arch([20, -12], [20, 12], 0.75, 1.8, 12.95, 15.45)  # side floor 4
    f.arch([20, -12], [20, 12], 0.92, 1.8, 12.95, 15.45)  # side floor 4
    f.arch([20, -12], [20, 12], 0.08, 1.8, 16.95, 19.45)  # side floor 5
    f.arch([20, -12], [20, 12], 0.25, 1.8, 16.95, 19.45)  # side floor 5
    f.arch([20, -12], [20, 12], 0.42, 1.8, 16.95, 19.45)  # side floor 5
    f.arch([20, -12], [20, 12], 0.58, 1.8, 16.95, 19.45)  # side floor 5
    f.arch([20, -12], [20, 12], 0.75, 1.8, 16.95, 19.45)  # side floor 5
    f.arch([20, -12], [20, 12], 0.92, 1.8, 16.95, 19.45)  # side floor 5
    f.arch([20, -12], [20, 12], 0.08, 1.8, 20.95, 23.45)  # side floor 6
    f.arch([20, -12], [20, 12], 0.25, 1.8, 20.95, 23.45)  # side floor 6
    f.arch([20, -12], [20, 12], 0.42, 1.8, 20.95, 23.45)  # side floor 6
    f.arch([20, -12], [20, 12], 0.58, 1.8, 20.95, 23.45)  # side floor 6
    f.arch([20, -12], [20, 12], 0.75, 1.8, 20.95, 23.45)  # side floor 6
    f.arch([20, -12], [20, 12], 0.92, 1.8, 20.95, 23.45)  # side floor 6
    f.arch([20, 12], [-20, 12], 0.06, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.19, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.31, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.44, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.56, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.69, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.81, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.94, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([20, 12], [-20, 12], 0.06, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.19, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.31, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.44, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.56, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.69, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.81, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.94, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([20, 12], [-20, 12], 0.06, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.19, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.31, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.44, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.56, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.69, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.81, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.94, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([20, 12], [-20, 12], 0.06, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.19, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.31, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.44, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.56, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.69, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.81, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.94, 1.8, 12.95, 15.45)  # back floor 4
    f.arch([20, 12], [-20, 12], 0.06, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.19, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.31, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.44, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.56, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.69, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.81, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.94, 1.8, 16.95, 19.45)  # back floor 5
    f.arch([20, 12], [-20, 12], 0.06, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.19, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.31, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.44, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.56, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.69, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.81, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([20, 12], [-20, 12], 0.94, 1.8, 20.95, 23.45)  # back floor 6
    f.arch([-20, 12], [-20, -12], 0.08, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-20, 12], [-20, -12], 0.25, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-20, 12], [-20, -12], 0.42, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-20, 12], [-20, -12], 0.58, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-20, 12], [-20, -12], 0.75, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-20, 12], [-20, -12], 0.92, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-20, 12], [-20, -12], 0.08, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-20, 12], [-20, -12], 0.25, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-20, 12], [-20, -12], 0.42, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-20, 12], [-20, -12], 0.58, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-20, 12], [-20, -12], 0.75, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-20, 12], [-20, -12], 0.92, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-20, 12], [-20, -12], 0.08, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-20, 12], [-20, -12], 0.25, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-20, 12], [-20, -12], 0.42, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-20, 12], [-20, -12], 0.58, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-20, 12], [-20, -12], 0.75, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-20, 12], [-20, -12], 0.92, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-20, 12], [-20, -12], 0.08, 1.8, 12.95, 15.45)  # other floor 4
    f.arch([-20, 12], [-20, -12], 0.25, 1.8, 12.95, 15.45)  # other floor 4
    f.arch([-20, 12], [-20, -12], 0.42, 1.8, 12.95, 15.45)  # other floor 4
    f.arch([-20, 12], [-20, -12], 0.58, 1.8, 12.95, 15.45)  # other floor 4
    f.arch([-20, 12], [-20, -12], 0.75, 1.8, 12.95, 15.45)  # other floor 4
    f.arch([-20, 12], [-20, -12], 0.92, 1.8, 12.95, 15.45)  # other floor 4
    f.arch([-20, 12], [-20, -12], 0.08, 1.8, 16.95, 19.45)  # other floor 5
    f.arch([-20, 12], [-20, -12], 0.25, 1.8, 16.95, 19.45)  # other floor 5
    f.arch([-20, 12], [-20, -12], 0.42, 1.8, 16.95, 19.45)  # other floor 5
    f.arch([-20, 12], [-20, -12], 0.58, 1.8, 16.95, 19.45)  # other floor 5
    f.arch([-20, 12], [-20, -12], 0.75, 1.8, 16.95, 19.45)  # other floor 5
    f.arch([-20, 12], [-20, -12], 0.92, 1.8, 16.95, 19.45)  # other floor 5
    f.arch([-20, 12], [-20, -12], 0.08, 1.8, 20.95, 23.45)  # other floor 6
    f.arch([-20, 12], [-20, -12], 0.25, 1.8, 20.95, 23.45)  # other floor 6
    f.arch([-20, 12], [-20, -12], 0.42, 1.8, 20.95, 23.45)  # other floor 6
    f.arch([-20, 12], [-20, -12], 0.58, 1.8, 20.95, 23.45)  # other floor 6
    f.arch([-20, 12], [-20, -12], 0.75, 1.8, 20.95, 23.45)  # other floor 6
    f.arch([-20, 12], [-20, -12], 0.92, 1.8, 20.95, 23.45)  # other floor 6
    f.door([-20, -12], [20, -12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-20, -12], [20, -12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-20, 20, -12, 12, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-20.18, 20.18, -12.18, 12.18, 24, mat="trim", h0=23.3)  # cornice band
    f.box("wall", -20, 20, -12, -11.7, 24, 27)  # parapet front
    f.box("wall", -20, 20, 11.7, 12, 24, 27)  # parapet back
    f.box("wall", -20, -19.7, -12, 12, 24, 27)  # parapet side
    f.box("wall", 19.7, 20, -12, 12, 24, 27)  # parapet side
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
             "heightNote": '6 stories; Overture h29.8/floors5 eave 24 total 27.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match; water tower simplified stack.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
