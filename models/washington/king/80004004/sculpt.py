#!/usr/bin/env python3
"""United Shopping Tower (80004004), Seattle — individual manual sculpt.
Evidence read/seen: S7/photo: United Shopping/Olympic Tower stepped Art Deco tower podium; Photo p1 viewed 12-story tower setbacks storefront base.
Footprint: Overture 2026-12-16.0 GERS c3ec1892-3c66-4889-891e-65971430aed9, plan 44.2x43.7 m, fill 0.57, azimuth 172.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 42 m, total 48 m. 12 stories eave 42 total 48.
Gaps: Podium simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c3ec1892-3c66-4889-891e-65971430aed9','version':1,
  'outline':[[-122.339009,47.6102876],[-122.3388971,47.6101655],[-122.3388355,47.6101911],[-122.3386464,47.6102699],[-122.3385285,47.610319],[-122.3387684,47.6105808],[-122.3388359,47.6105527],[-122.339137,47.6104273],[-122.339009,47.6102876]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '80004004', 'c3ec1892-3c66-4889-891e-65971430aed9', 'United Shopping Tower'
WALL, ROOF, ACCENT = (0.8, 0.74, 0.64, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 42, 48

def build():
    f = Frame(GERS, 172.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-14, 14, -14, 14, 42)  # main mass 28.0x28.0 m
    f.flat_roof(-14, 14, -14, 14, 42.12)
    f.walls_rect(-9, 9, -9, 9, 52)  # tower
    f.flat_roof(-9, 9, -9, 9, 52.12)
    f.box("roof", -10, 10, -18, -14, 7, 7.25)  # canopy/marquee
    f.rect([-14, -14], [14, -14], 0.06, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.19, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.31, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.44, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.56, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.69, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.81, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.94, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 7.95, 9.95, mullions=1)  # front floor 3
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 11.45, 13.45, mullions=1)  # front floor 4
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 14.95, 16.95, mullions=1)  # front floor 5
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 18.45, 20.45, mullions=1)  # front floor 6
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 21.95, 23.95, mullions=1)  # front floor 7
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 25.45, 27.45, mullions=1)  # front floor 8
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 28.95, 30.95, mullions=1)  # front floor 9
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 32.45, 34.45, mullions=1)  # front floor 10
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 35.95, 37.95, mullions=1)  # front floor 11
    f.rect([-14, -14], [14, -14], 0.06, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.19, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.31, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.44, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.56, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.69, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.81, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([-14, -14], [14, -14], 0.94, 1.5, 39.45, 41.45, mullions=1)  # front floor 12
    f.rect([14, -14], [14, 14], 0.06, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.19, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.31, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.44, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.56, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.69, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.81, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.94, 2.52, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([14, -14], [14, 14], 0.06, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.19, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.31, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.44, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.56, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.69, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.81, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.94, 1.5, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14, -14], [14, 14], 0.06, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.19, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.31, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.44, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.56, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.69, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.81, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.94, 1.5, 7.95, 9.95, mullions=1)  # side floor 3
    f.rect([14, -14], [14, 14], 0.06, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.19, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.31, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.44, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.56, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.69, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.81, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.94, 1.5, 11.45, 13.45, mullions=1)  # side floor 4
    f.rect([14, -14], [14, 14], 0.06, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.19, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.31, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.44, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.56, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.69, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.81, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.94, 1.5, 14.95, 16.95, mullions=1)  # side floor 5
    f.rect([14, -14], [14, 14], 0.06, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.19, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.31, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.44, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.56, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.69, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.81, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.94, 1.5, 18.45, 20.45, mullions=1)  # side floor 6
    f.rect([14, -14], [14, 14], 0.06, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.19, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.31, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.44, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.56, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.69, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.81, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.94, 1.5, 21.95, 23.95, mullions=1)  # side floor 7
    f.rect([14, -14], [14, 14], 0.06, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.19, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.31, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.44, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.56, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.69, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.81, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.94, 1.5, 25.45, 27.45, mullions=1)  # side floor 8
    f.rect([14, -14], [14, 14], 0.06, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.19, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.31, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.44, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.56, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.69, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.81, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.94, 1.5, 28.95, 30.95, mullions=1)  # side floor 9
    f.rect([14, -14], [14, 14], 0.06, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.19, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.31, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.44, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.56, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.69, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.81, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.94, 1.5, 32.45, 34.45, mullions=1)  # side floor 10
    f.rect([14, -14], [14, 14], 0.06, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.19, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.31, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.44, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.56, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.69, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.81, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.94, 1.5, 35.95, 37.95, mullions=1)  # side floor 11
    f.rect([14, -14], [14, 14], 0.06, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.19, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.31, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.44, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.56, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.69, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.81, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, -14], [14, 14], 0.94, 1.5, 39.45, 41.45, mullions=1)  # side floor 12
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 7.95, 9.95, mullions=1)  # back floor 3
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 11.45, 13.45, mullions=1)  # back floor 4
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 14.95, 16.95, mullions=1)  # back floor 5
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 18.45, 20.45, mullions=1)  # back floor 6
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 21.95, 23.95, mullions=1)  # back floor 7
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 25.45, 27.45, mullions=1)  # back floor 8
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 28.95, 30.95, mullions=1)  # back floor 9
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 32.45, 34.45, mullions=1)  # back floor 10
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 35.95, 37.95, mullions=1)  # back floor 11
    f.rect([14, 14], [-14, 14], 0.07, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([14, 14], [-14, 14], 0.21, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([14, 14], [-14, 14], 0.36, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([14, 14], [-14, 14], 0.5, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([14, 14], [-14, 14], 0.64, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([14, 14], [-14, 14], 0.79, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([14, 14], [-14, 14], 0.93, 1.5, 39.45, 41.45, mullions=1)  # back floor 12
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 7.95, 9.95, mullions=1)  # other floor 3
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 11.45, 13.45, mullions=1)  # other floor 4
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 14.95, 16.95, mullions=1)  # other floor 5
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 18.45, 20.45, mullions=1)  # other floor 6
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 21.95, 23.95, mullions=1)  # other floor 7
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 25.45, 27.45, mullions=1)  # other floor 8
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 28.95, 30.95, mullions=1)  # other floor 9
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 32.45, 34.45, mullions=1)  # other floor 10
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 35.95, 37.95, mullions=1)  # other floor 11
    f.rect([-14, 14], [-14, -14], 0.06, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.19, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.31, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.44, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.56, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.69, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.81, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.rect([-14, 14], [-14, -14], 0.94, 1.5, 39.45, 41.45, mullions=1)  # other floor 12
    f.door([-14, -14], [14, -14], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-14, -14], [14, -14], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-14, 14, -14, 14, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -14, 14, -14, -13.7, 42, 48)  # parapet front
    f.box("wall", -14, 14, 13.7, 14, 42, 48)  # parapet back
    f.box("wall", -14, -13.7, -14, 14, 42, 48)  # parapet side
    f.box("wall", 13.7, 14, -14, 14, 42, 48)  # parapet side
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
             "heightNote": '12 stories eave 42 total 48.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Podium simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
