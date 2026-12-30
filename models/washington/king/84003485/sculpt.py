#!/usr/bin/env python3
"""Cobb Building (84003485), Seattle — individual manual sculpt.
Evidence read/seen: S7: 11 stories+penthouse Beaux-Arts/Commercial, brick+terra cotta, 107x120ft lower plan, L upper, rounded corner, 6 bays paired windows, 2-story terra-cotta storefront base, capital; Photo p1 viewed: tall brick block. Matched footprint 20x14m/h101.8 is a fragment, S7 dims used at anchor.
Footprint: Overture 2026-12-16.0 GERS 603b9a30-9680-4402-b6e8-c570fe00e2fb, plan 20.1x14.0 m, fill 0.67, azimuth 142.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 38 m, total 41 m. 11 stories; eave 38 total 41 by story count, Overture h101.8 rejected.
Gaps: Footprint fragment/wrong height, fit low; rounded corner squared."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'603b9a30-9680-4402-b6e8-c570fe00e2fb','version':1,
  'outline':[[-122.3353417,47.6175771],[-122.3354236,47.6175124],[-122.3352671,47.6174224],[-122.3352365,47.6174048],[-122.3351471,47.6174753],[-122.3353343,47.6175829],[-122.3353417,47.6175771]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '84003485', '603b9a30-9680-4402-b6e8-c570fe00e2fb', 'Cobb Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 38, 41

def build():
    f = Frame(GERS, 142.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.5, 16.5, -18.5, 18.5, 38)  # main mass 33.0x37.0 m
    f.flat_roof(-16.5, 16.5, -18.5, 18.5, 38.12)
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 2.6, 0.35, 3.05, mullions=2)  # storefront front
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 2.6, 0.35, 3.05, mullions=2)  # storefront front
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 2.6, 0.35, 3.05, mullions=2)  # storefront front
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 2.6, 0.35, 3.05, mullions=2)  # storefront front
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 2.6, 0.35, 3.05, mullions=2)  # storefront front
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 2.6, 0.35, 3.05, mullions=2)  # storefront front
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 4.4, 6.36, mullions=1)  # front floor 2
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 4.4, 6.36, mullions=1)  # front floor 2
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 4.4, 6.36, mullions=1)  # front floor 2
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 4.4, 6.36, mullions=1)  # front floor 2
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 4.4, 6.36, mullions=1)  # front floor 2
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 4.4, 6.36, mullions=1)  # front floor 2
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 7.86, 9.81, mullions=1)  # front floor 3
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 7.86, 9.81, mullions=1)  # front floor 3
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 7.86, 9.81, mullions=1)  # front floor 3
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 7.86, 9.81, mullions=1)  # front floor 3
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 7.86, 9.81, mullions=1)  # front floor 3
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 7.86, 9.81, mullions=1)  # front floor 3
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 11.31, 13.27, mullions=1)  # front floor 4
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 11.31, 13.27, mullions=1)  # front floor 4
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 11.31, 13.27, mullions=1)  # front floor 4
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 11.31, 13.27, mullions=1)  # front floor 4
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 11.31, 13.27, mullions=1)  # front floor 4
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 11.31, 13.27, mullions=1)  # front floor 4
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 14.77, 16.72, mullions=1)  # front floor 5
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 14.77, 16.72, mullions=1)  # front floor 5
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 14.77, 16.72, mullions=1)  # front floor 5
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 14.77, 16.72, mullions=1)  # front floor 5
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 14.77, 16.72, mullions=1)  # front floor 5
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 14.77, 16.72, mullions=1)  # front floor 5
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 18.22, 20.18, mullions=1)  # front floor 6
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 18.22, 20.18, mullions=1)  # front floor 6
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 18.22, 20.18, mullions=1)  # front floor 6
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 18.22, 20.18, mullions=1)  # front floor 6
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 18.22, 20.18, mullions=1)  # front floor 6
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 18.22, 20.18, mullions=1)  # front floor 6
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 21.68, 23.63, mullions=1)  # front floor 7
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 21.68, 23.63, mullions=1)  # front floor 7
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 21.68, 23.63, mullions=1)  # front floor 7
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 21.68, 23.63, mullions=1)  # front floor 7
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 21.68, 23.63, mullions=1)  # front floor 7
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 21.68, 23.63, mullions=1)  # front floor 7
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 25.13, 27.09, mullions=1)  # front floor 8
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 25.13, 27.09, mullions=1)  # front floor 8
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 25.13, 27.09, mullions=1)  # front floor 8
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 25.13, 27.09, mullions=1)  # front floor 8
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 25.13, 27.09, mullions=1)  # front floor 8
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 25.13, 27.09, mullions=1)  # front floor 8
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 28.59, 30.54, mullions=1)  # front floor 9
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 28.59, 30.54, mullions=1)  # front floor 9
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 28.59, 30.54, mullions=1)  # front floor 9
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 28.59, 30.54, mullions=1)  # front floor 9
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 28.59, 30.54, mullions=1)  # front floor 9
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 28.59, 30.54, mullions=1)  # front floor 9
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 32.04, 34, mullions=1)  # front floor 10
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 32.04, 34, mullions=1)  # front floor 10
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 32.04, 34, mullions=1)  # front floor 10
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 32.04, 34, mullions=1)  # front floor 10
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 32.04, 34, mullions=1)  # front floor 10
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 32.04, 34, mullions=1)  # front floor 10
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.08, 1.4, 35.5, 37.45, mullions=1)  # front floor 11
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.25, 1.4, 35.5, 37.45, mullions=1)  # front floor 11
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.42, 1.4, 35.5, 37.45, mullions=1)  # front floor 11
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.58, 1.4, 35.5, 37.45, mullions=1)  # front floor 11
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.75, 1.4, 35.5, 37.45, mullions=1)  # front floor 11
    f.rect([-16.5, -18.5], [16.5, -18.5], 0.92, 1.4, 35.5, 37.45, mullions=1)  # front floor 11
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 2.6, 0.35, 3.05, mullions=2)  # storefront side
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 2.6, 0.35, 3.05, mullions=2)  # storefront side
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 2.6, 0.35, 3.05, mullions=2)  # storefront side
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 2.6, 0.35, 3.05, mullions=2)  # storefront side
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 2.6, 0.35, 3.05, mullions=2)  # storefront side
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 2.6, 0.35, 3.05, mullions=2)  # storefront side
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 4.4, 6.36, mullions=1)  # side floor 2
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 4.4, 6.36, mullions=1)  # side floor 2
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 4.4, 6.36, mullions=1)  # side floor 2
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 4.4, 6.36, mullions=1)  # side floor 2
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 4.4, 6.36, mullions=1)  # side floor 2
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 4.4, 6.36, mullions=1)  # side floor 2
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 7.86, 9.81, mullions=1)  # side floor 3
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 7.86, 9.81, mullions=1)  # side floor 3
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 7.86, 9.81, mullions=1)  # side floor 3
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 7.86, 9.81, mullions=1)  # side floor 3
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 7.86, 9.81, mullions=1)  # side floor 3
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 7.86, 9.81, mullions=1)  # side floor 3
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 11.31, 13.27, mullions=1)  # side floor 4
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 11.31, 13.27, mullions=1)  # side floor 4
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 11.31, 13.27, mullions=1)  # side floor 4
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 11.31, 13.27, mullions=1)  # side floor 4
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 11.31, 13.27, mullions=1)  # side floor 4
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 11.31, 13.27, mullions=1)  # side floor 4
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 14.77, 16.72, mullions=1)  # side floor 5
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 14.77, 16.72, mullions=1)  # side floor 5
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 14.77, 16.72, mullions=1)  # side floor 5
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 14.77, 16.72, mullions=1)  # side floor 5
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 14.77, 16.72, mullions=1)  # side floor 5
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 14.77, 16.72, mullions=1)  # side floor 5
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 18.22, 20.18, mullions=1)  # side floor 6
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 18.22, 20.18, mullions=1)  # side floor 6
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 18.22, 20.18, mullions=1)  # side floor 6
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 18.22, 20.18, mullions=1)  # side floor 6
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 18.22, 20.18, mullions=1)  # side floor 6
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 18.22, 20.18, mullions=1)  # side floor 6
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 21.68, 23.63, mullions=1)  # side floor 7
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 21.68, 23.63, mullions=1)  # side floor 7
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 21.68, 23.63, mullions=1)  # side floor 7
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 21.68, 23.63, mullions=1)  # side floor 7
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 21.68, 23.63, mullions=1)  # side floor 7
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 21.68, 23.63, mullions=1)  # side floor 7
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 25.13, 27.09, mullions=1)  # side floor 8
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 25.13, 27.09, mullions=1)  # side floor 8
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 25.13, 27.09, mullions=1)  # side floor 8
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 25.13, 27.09, mullions=1)  # side floor 8
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 25.13, 27.09, mullions=1)  # side floor 8
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 25.13, 27.09, mullions=1)  # side floor 8
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 28.59, 30.54, mullions=1)  # side floor 9
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 28.59, 30.54, mullions=1)  # side floor 9
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 28.59, 30.54, mullions=1)  # side floor 9
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 28.59, 30.54, mullions=1)  # side floor 9
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 28.59, 30.54, mullions=1)  # side floor 9
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 28.59, 30.54, mullions=1)  # side floor 9
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 32.04, 34, mullions=1)  # side floor 10
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 32.04, 34, mullions=1)  # side floor 10
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 32.04, 34, mullions=1)  # side floor 10
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 32.04, 34, mullions=1)  # side floor 10
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 32.04, 34, mullions=1)  # side floor 10
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 32.04, 34, mullions=1)  # side floor 10
    f.rect([16.5, -18.5], [16.5, 18.5], 0.08, 1.4, 35.5, 37.45, mullions=1)  # side floor 11
    f.rect([16.5, -18.5], [16.5, 18.5], 0.25, 1.4, 35.5, 37.45, mullions=1)  # side floor 11
    f.rect([16.5, -18.5], [16.5, 18.5], 0.42, 1.4, 35.5, 37.45, mullions=1)  # side floor 11
    f.rect([16.5, -18.5], [16.5, 18.5], 0.58, 1.4, 35.5, 37.45, mullions=1)  # side floor 11
    f.rect([16.5, -18.5], [16.5, 18.5], 0.75, 1.4, 35.5, 37.45, mullions=1)  # side floor 11
    f.rect([16.5, -18.5], [16.5, 18.5], 0.92, 1.4, 35.5, 37.45, mullions=1)  # side floor 11
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 0.95, 2.9, mullions=1)  # back floor 1
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 0.95, 2.9, mullions=1)  # back floor 1
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 0.95, 2.9, mullions=1)  # back floor 1
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 0.95, 2.9, mullions=1)  # back floor 1
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 0.95, 2.9, mullions=1)  # back floor 1
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 4.4, 6.36, mullions=1)  # back floor 2
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 4.4, 6.36, mullions=1)  # back floor 2
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 4.4, 6.36, mullions=1)  # back floor 2
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 4.4, 6.36, mullions=1)  # back floor 2
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 4.4, 6.36, mullions=1)  # back floor 2
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 7.86, 9.81, mullions=1)  # back floor 3
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 7.86, 9.81, mullions=1)  # back floor 3
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 7.86, 9.81, mullions=1)  # back floor 3
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 7.86, 9.81, mullions=1)  # back floor 3
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 7.86, 9.81, mullions=1)  # back floor 3
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 11.31, 13.27, mullions=1)  # back floor 4
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 11.31, 13.27, mullions=1)  # back floor 4
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 11.31, 13.27, mullions=1)  # back floor 4
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 11.31, 13.27, mullions=1)  # back floor 4
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 11.31, 13.27, mullions=1)  # back floor 4
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 14.77, 16.72, mullions=1)  # back floor 5
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 14.77, 16.72, mullions=1)  # back floor 5
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 14.77, 16.72, mullions=1)  # back floor 5
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 14.77, 16.72, mullions=1)  # back floor 5
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 14.77, 16.72, mullions=1)  # back floor 5
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 18.22, 20.18, mullions=1)  # back floor 6
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 18.22, 20.18, mullions=1)  # back floor 6
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 18.22, 20.18, mullions=1)  # back floor 6
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 18.22, 20.18, mullions=1)  # back floor 6
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 18.22, 20.18, mullions=1)  # back floor 6
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 21.68, 23.63, mullions=1)  # back floor 7
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 21.68, 23.63, mullions=1)  # back floor 7
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 21.68, 23.63, mullions=1)  # back floor 7
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 21.68, 23.63, mullions=1)  # back floor 7
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 21.68, 23.63, mullions=1)  # back floor 7
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 25.13, 27.09, mullions=1)  # back floor 8
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 25.13, 27.09, mullions=1)  # back floor 8
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 25.13, 27.09, mullions=1)  # back floor 8
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 25.13, 27.09, mullions=1)  # back floor 8
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 25.13, 27.09, mullions=1)  # back floor 8
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 28.59, 30.54, mullions=1)  # back floor 9
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 28.59, 30.54, mullions=1)  # back floor 9
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 28.59, 30.54, mullions=1)  # back floor 9
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 28.59, 30.54, mullions=1)  # back floor 9
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 28.59, 30.54, mullions=1)  # back floor 9
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 32.04, 34, mullions=1)  # back floor 10
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 32.04, 34, mullions=1)  # back floor 10
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 32.04, 34, mullions=1)  # back floor 10
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 32.04, 34, mullions=1)  # back floor 10
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 32.04, 34, mullions=1)  # back floor 10
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.1, 1.4, 35.5, 37.45, mullions=1)  # back floor 11
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.3, 1.4, 35.5, 37.45, mullions=1)  # back floor 11
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.5, 1.4, 35.5, 37.45, mullions=1)  # back floor 11
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.7, 1.4, 35.5, 37.45, mullions=1)  # back floor 11
    f.rect([16.5, 18.5], [-16.5, 18.5], 0.9, 1.4, 35.5, 37.45, mullions=1)  # back floor 11
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 0.95, 2.9, mullions=1)  # other floor 1
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 0.95, 2.9, mullions=1)  # other floor 1
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 0.95, 2.9, mullions=1)  # other floor 1
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 0.95, 2.9, mullions=1)  # other floor 1
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 0.95, 2.9, mullions=1)  # other floor 1
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 0.95, 2.9, mullions=1)  # other floor 1
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 4.4, 6.36, mullions=1)  # other floor 2
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 4.4, 6.36, mullions=1)  # other floor 2
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 4.4, 6.36, mullions=1)  # other floor 2
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 4.4, 6.36, mullions=1)  # other floor 2
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 4.4, 6.36, mullions=1)  # other floor 2
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 4.4, 6.36, mullions=1)  # other floor 2
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 7.86, 9.81, mullions=1)  # other floor 3
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 7.86, 9.81, mullions=1)  # other floor 3
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 7.86, 9.81, mullions=1)  # other floor 3
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 7.86, 9.81, mullions=1)  # other floor 3
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 7.86, 9.81, mullions=1)  # other floor 3
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 7.86, 9.81, mullions=1)  # other floor 3
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 11.31, 13.27, mullions=1)  # other floor 4
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 11.31, 13.27, mullions=1)  # other floor 4
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 11.31, 13.27, mullions=1)  # other floor 4
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 11.31, 13.27, mullions=1)  # other floor 4
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 11.31, 13.27, mullions=1)  # other floor 4
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 11.31, 13.27, mullions=1)  # other floor 4
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 14.77, 16.72, mullions=1)  # other floor 5
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 14.77, 16.72, mullions=1)  # other floor 5
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 14.77, 16.72, mullions=1)  # other floor 5
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 14.77, 16.72, mullions=1)  # other floor 5
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 14.77, 16.72, mullions=1)  # other floor 5
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 14.77, 16.72, mullions=1)  # other floor 5
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 18.22, 20.18, mullions=1)  # other floor 6
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 18.22, 20.18, mullions=1)  # other floor 6
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 18.22, 20.18, mullions=1)  # other floor 6
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 18.22, 20.18, mullions=1)  # other floor 6
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 18.22, 20.18, mullions=1)  # other floor 6
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 18.22, 20.18, mullions=1)  # other floor 6
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 21.68, 23.63, mullions=1)  # other floor 7
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 21.68, 23.63, mullions=1)  # other floor 7
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 21.68, 23.63, mullions=1)  # other floor 7
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 21.68, 23.63, mullions=1)  # other floor 7
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 21.68, 23.63, mullions=1)  # other floor 7
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 21.68, 23.63, mullions=1)  # other floor 7
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 25.13, 27.09, mullions=1)  # other floor 8
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 25.13, 27.09, mullions=1)  # other floor 8
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 25.13, 27.09, mullions=1)  # other floor 8
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 25.13, 27.09, mullions=1)  # other floor 8
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 25.13, 27.09, mullions=1)  # other floor 8
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 25.13, 27.09, mullions=1)  # other floor 8
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 28.59, 30.54, mullions=1)  # other floor 9
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 28.59, 30.54, mullions=1)  # other floor 9
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 28.59, 30.54, mullions=1)  # other floor 9
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 28.59, 30.54, mullions=1)  # other floor 9
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 28.59, 30.54, mullions=1)  # other floor 9
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 28.59, 30.54, mullions=1)  # other floor 9
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 32.04, 34, mullions=1)  # other floor 10
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 32.04, 34, mullions=1)  # other floor 10
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 32.04, 34, mullions=1)  # other floor 10
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 32.04, 34, mullions=1)  # other floor 10
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 32.04, 34, mullions=1)  # other floor 10
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 32.04, 34, mullions=1)  # other floor 10
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.08, 1.4, 35.5, 37.45, mullions=1)  # other floor 11
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.25, 1.4, 35.5, 37.45, mullions=1)  # other floor 11
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.42, 1.4, 35.5, 37.45, mullions=1)  # other floor 11
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.58, 1.4, 35.5, 37.45, mullions=1)  # other floor 11
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.75, 1.4, 35.5, 37.45, mullions=1)  # other floor 11
    f.rect([-16.5, 18.5], [-16.5, -18.5], 0.92, 1.4, 35.5, 37.45, mullions=1)  # other floor 11
    f.door([-16.5, -18.5], [16.5, -18.5], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.5, -18.5], [16.5, -18.5], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.5, 16.5, -18.5, 18.5, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-16.68, 16.68, -18.68, 18.68, 38, mat="trim", h0=37.2)  # cornice band
    f.walls_rect(-16.6, 16.6, -18.6, 18.6, 7.18, mat="trim", h0=7)  # belt course
    f.walls_rect(-16.6, 16.6, -18.6, 18.6, 34.18, mat="trim", h0=34)  # belt course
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
             "heightNote": '11 stories; eave 38 total 41 by story count, Overture h101.8 rejected.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint fragment/wrong height, fit low; rounded corner squared.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
