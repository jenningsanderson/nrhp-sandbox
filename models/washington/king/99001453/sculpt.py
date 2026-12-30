#!/usr/bin/env python3
"""El Rio Apartment Hotel (99001453), Seattle — individual manual sculpt.
Evidence read/seen: S7: 5-story Art Deco apartment hotel, footprint 60x120ft, brick/stone/concrete; Photo p1 viewed: stepped parapet, regular bays, rooftop sign structure. Matched footprint is modern Childrens Research building, S7 dims centred on anchor.
Footprint: Overture 2026-12-16.0 GERS 302b987c-d9fa-4058-9e77-239e8329b734, plan 72.0x37.2 m, fill 0.98, azimuth 130.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 17 m, total 20 m. 5 stories; eave 17 total 20, Overture h54.3 rejected.
Gaps: Footprint merged/modern, fit low; sign simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'302b987c-d9fa-4058-9e77-239e8329b734','version':3,
  'outline':[[-122.3344816,47.6157507],[-122.3341583,47.6159959],[-122.3342108,47.6160249],[-122.3342065,47.6160292],[-122.3348117,47.6163903],[-122.3348183,47.6163833],[-122.3348779,47.6164207],[-122.335194,47.6161791],[-122.3344816,47.6157507]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '99001453', '302b987c-d9fa-4058-9e77-239e8329b734', 'El Rio Apartment Hotel'
WALL, ROOF, ACCENT = (0.74, 0.62, 0.47, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 17, 20

def build():
    f = Frame(GERS, 130.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.5, 18.5, -9, 9, 17)  # main mass 37.0x18.0 m
    f.flat_roof(-18.5, 18.5, -9, 9, 17.12)
    f.walls_rect(9.95, 15.95, 1.5, 7.5, 20)  # tower
    f.flat_roof(9.95, 15.95, 1.5, 7.5, 20.12)
    f.rect([-18.5, -9], [18.5, -9], 0.06, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.17, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.28, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.39, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.5, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.61, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.72, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.83, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.94, 2.6, 0.35, 3, mullions=2)  # storefront front
    f.rect([-18.5, -9], [18.5, -9], 0.06, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.17, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.28, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.39, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.5, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.61, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.72, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.83, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.94, 1.1, 4.35, 6.25, mullions=1)  # front floor 2
    f.rect([-18.5, -9], [18.5, -9], 0.06, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.17, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.28, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.39, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.5, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.61, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.72, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.83, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.94, 1.1, 7.75, 9.65, mullions=1)  # front floor 3
    f.rect([-18.5, -9], [18.5, -9], 0.06, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.17, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.28, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.39, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.5, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.61, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.72, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.83, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.94, 1.1, 11.15, 13.05, mullions=1)  # front floor 4
    f.rect([-18.5, -9], [18.5, -9], 0.06, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.17, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.28, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.39, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.5, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.61, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.72, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.83, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([-18.5, -9], [18.5, -9], 0.94, 1.1, 14.55, 16.45, mullions=1)  # front floor 5
    f.rect([18.5, -9], [18.5, 9], 0.1, 2.6, 0.35, 3, mullions=2)  # storefront side
    f.rect([18.5, -9], [18.5, 9], 0.3, 2.6, 0.35, 3, mullions=2)  # storefront side
    f.rect([18.5, -9], [18.5, 9], 0.5, 2.6, 0.35, 3, mullions=2)  # storefront side
    f.rect([18.5, -9], [18.5, 9], 0.7, 2.6, 0.35, 3, mullions=2)  # storefront side
    f.rect([18.5, -9], [18.5, 9], 0.9, 2.6, 0.35, 3, mullions=2)  # storefront side
    f.rect([18.5, -9], [18.5, 9], 0.1, 1.1, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([18.5, -9], [18.5, 9], 0.3, 1.1, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([18.5, -9], [18.5, 9], 0.5, 1.1, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([18.5, -9], [18.5, 9], 0.7, 1.1, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([18.5, -9], [18.5, 9], 0.9, 1.1, 4.35, 6.25, mullions=1)  # side floor 2
    f.rect([18.5, -9], [18.5, 9], 0.1, 1.1, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([18.5, -9], [18.5, 9], 0.3, 1.1, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([18.5, -9], [18.5, 9], 0.5, 1.1, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([18.5, -9], [18.5, 9], 0.7, 1.1, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([18.5, -9], [18.5, 9], 0.9, 1.1, 7.75, 9.65, mullions=1)  # side floor 3
    f.rect([18.5, -9], [18.5, 9], 0.1, 1.1, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([18.5, -9], [18.5, 9], 0.3, 1.1, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([18.5, -9], [18.5, 9], 0.5, 1.1, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([18.5, -9], [18.5, 9], 0.7, 1.1, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([18.5, -9], [18.5, 9], 0.9, 1.1, 11.15, 13.05, mullions=1)  # side floor 4
    f.rect([18.5, -9], [18.5, 9], 0.1, 1.1, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([18.5, -9], [18.5, 9], 0.3, 1.1, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([18.5, -9], [18.5, 9], 0.5, 1.1, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([18.5, -9], [18.5, 9], 0.7, 1.1, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([18.5, -9], [18.5, 9], 0.9, 1.1, 14.55, 16.45, mullions=1)  # side floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.06, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.19, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.31, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.44, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.56, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.69, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.81, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.94, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([18.5, 9], [-18.5, 9], 0.06, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.19, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.31, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.44, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.56, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.69, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.81, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.94, 1.1, 4.35, 6.25, mullions=1)  # back floor 2
    f.rect([18.5, 9], [-18.5, 9], 0.06, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.19, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.31, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.44, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.56, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.69, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.81, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.94, 1.1, 7.75, 9.65, mullions=1)  # back floor 3
    f.rect([18.5, 9], [-18.5, 9], 0.06, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.19, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.31, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.44, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.56, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.69, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.81, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.94, 1.1, 11.15, 13.05, mullions=1)  # back floor 4
    f.rect([18.5, 9], [-18.5, 9], 0.06, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.19, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.31, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.44, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.56, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.69, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.81, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([18.5, 9], [-18.5, 9], 0.94, 1.1, 14.55, 16.45, mullions=1)  # back floor 5
    f.rect([-18.5, 9], [-18.5, -9], 0.1, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-18.5, 9], [-18.5, -9], 0.3, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-18.5, 9], [-18.5, -9], 0.5, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-18.5, 9], [-18.5, -9], 0.7, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-18.5, 9], [-18.5, -9], 0.9, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-18.5, 9], [-18.5, -9], 0.1, 1.1, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-18.5, 9], [-18.5, -9], 0.3, 1.1, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-18.5, 9], [-18.5, -9], 0.5, 1.1, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-18.5, 9], [-18.5, -9], 0.7, 1.1, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-18.5, 9], [-18.5, -9], 0.9, 1.1, 4.35, 6.25, mullions=1)  # other floor 2
    f.rect([-18.5, 9], [-18.5, -9], 0.1, 1.1, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-18.5, 9], [-18.5, -9], 0.3, 1.1, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-18.5, 9], [-18.5, -9], 0.5, 1.1, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-18.5, 9], [-18.5, -9], 0.7, 1.1, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-18.5, 9], [-18.5, -9], 0.9, 1.1, 7.75, 9.65, mullions=1)  # other floor 3
    f.rect([-18.5, 9], [-18.5, -9], 0.1, 1.1, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-18.5, 9], [-18.5, -9], 0.3, 1.1, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-18.5, 9], [-18.5, -9], 0.5, 1.1, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-18.5, 9], [-18.5, -9], 0.7, 1.1, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-18.5, 9], [-18.5, -9], 0.9, 1.1, 11.15, 13.05, mullions=1)  # other floor 4
    f.rect([-18.5, 9], [-18.5, -9], 0.1, 1.1, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-18.5, 9], [-18.5, -9], 0.3, 1.1, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-18.5, 9], [-18.5, -9], 0.5, 1.1, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-18.5, 9], [-18.5, -9], 0.7, 1.1, 14.55, 16.45, mullions=1)  # other floor 5
    f.rect([-18.5, 9], [-18.5, -9], 0.9, 1.1, 14.55, 16.45, mullions=1)  # other floor 5
    f.door([-18.5, -9], [18.5, -9], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.5, -9], [18.5, -9], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.5, 18.5, -9, 9, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-18.68, 18.68, -9.18, 9.18, 17, mat="trim", h0=16.4)  # cornice band
    f.box("wall", -18.5, 18.5, -9, -8.7, 17, 20)  # parapet front
    f.box("wall", -18.5, 18.5, 8.7, 9, 17, 20)  # parapet back
    f.box("wall", -18.5, -18.2, -9, 9, 17, 20)  # parapet side
    f.box("wall", 18.2, 18.5, -9, 9, 17, 20)  # parapet side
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
             "heightNote": '5 stories; eave 17 total 20, Overture h54.3 rejected.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint merged/modern, fit low; sign simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
