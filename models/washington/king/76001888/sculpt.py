#!/usr/bin/env python3
"""Holyoke Building (76001888), Seattle — individual manual sculpt.
Evidence read/seen: S7: 5-story brick commercial block, rusticated stone piers, storefronts, bay pilasters, corbelled spandrels; Photo p1 viewed corner with fire escape.
Footprint: Overture 2026-12-16.0 GERS 8e31a3ed-9192-4fc8-bf1c-91beaefb23b7, plan 34.6x17.5 m, fill 0.99, azimuth 57.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 20 m, total 22 m. 5 stories; Overture h26.8/floors5 slope eave 20 total 22.
Gaps: Fire escape omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'8e31a3ed-9192-4fc8-bf1c-91beaefb23b7','version':2,
  'outline':[[-122.3366768,47.605392],[-122.3365573,47.605259],[-122.3361653,47.6054243],[-122.3362908,47.6055579],[-122.3366768,47.605392]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '76001888', '8e31a3ed-9192-4fc8-bf1c-91beaefb23b7', 'Holyoke Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 20, 22

def build():
    f = Frame(GERS, 57.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-17.34, 17.3, -8.76, 8.75, 20)  # main mass 34.6x17.5 m
    f.flat_roof(-17.34, 17.3, -8.76, 8.75, 20.12)
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.19, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.31, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.44, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.56, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.69, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.81, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.06, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.19, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.31, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.44, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.56, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.69, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.81, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.94, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.06, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.19, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.31, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.44, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.56, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.69, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.81, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.94, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.06, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.19, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.31, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.44, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.56, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.69, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.81, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.94, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.06, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.19, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.31, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.44, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.56, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.69, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.81, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-17.34, -8.76], [17.3, -8.76], 0.94, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([17.3, -8.76], [17.3, 8.75], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.3, -8.76], [17.3, 8.75], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.3, -8.76], [17.3, 8.75], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.3, -8.76], [17.3, 8.75], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.3, -8.76], [17.3, 8.75], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.3, -8.76], [17.3, 8.75], 0.1, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([17.3, -8.76], [17.3, 8.75], 0.3, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([17.3, -8.76], [17.3, 8.75], 0.5, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([17.3, -8.76], [17.3, 8.75], 0.7, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([17.3, -8.76], [17.3, 8.75], 0.9, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([17.3, -8.76], [17.3, 8.75], 0.1, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([17.3, -8.76], [17.3, 8.75], 0.3, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([17.3, -8.76], [17.3, 8.75], 0.5, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([17.3, -8.76], [17.3, 8.75], 0.7, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([17.3, -8.76], [17.3, 8.75], 0.9, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([17.3, -8.76], [17.3, 8.75], 0.1, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([17.3, -8.76], [17.3, 8.75], 0.3, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([17.3, -8.76], [17.3, 8.75], 0.5, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([17.3, -8.76], [17.3, 8.75], 0.7, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([17.3, -8.76], [17.3, 8.75], 0.9, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([17.3, -8.76], [17.3, 8.75], 0.1, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([17.3, -8.76], [17.3, 8.75], 0.3, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([17.3, -8.76], [17.3, 8.75], 0.5, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([17.3, -8.76], [17.3, 8.75], 0.7, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([17.3, -8.76], [17.3, 8.75], 0.9, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.07, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.21, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.36, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.5, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.64, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.79, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.93, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.07, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.21, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.36, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.5, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.64, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.79, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.93, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.07, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.21, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.36, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.5, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.64, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.79, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.93, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.07, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.21, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.36, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.5, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.64, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.79, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.93, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.07, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.21, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.36, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.5, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.64, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.79, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([17.3, 8.75], [-17.34, 8.75], 0.93, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.1, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.3, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.5, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.7, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.9, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.1, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.3, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.5, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.7, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.9, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.1, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.3, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.5, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.7, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.9, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.1, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.3, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.5, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.7, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.9, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.1, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.3, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.5, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.7, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-17.34, 8.75], [-17.34, -8.76], 0.9, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.door([-17.34, -8.76], [17.3, -8.76], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17.34, -8.76], [17.3, -8.76], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17.34, 17.3, -8.76, 8.75, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-17.52, 17.48, -8.94, 8.93, 20, mat="trim", h0=19.4)  # cornice band
    f.box("wall", -17.34, 17.3, -8.76, -8.46, 20, 22)  # parapet front
    f.box("wall", -17.34, 17.3, 8.45, 8.75, 20, 22)  # parapet back
    f.box("wall", -17.34, -17.04, -8.76, 8.75, 20, 22)  # parapet side
    f.box("wall", 17, 17.3, -8.76, 8.75, 20, 22)  # parapet side
    f.walls_rect(-17.44, 17.4, -8.86, 8.85, 4.68, mat="trim", h0=4.5)  # belt course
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
             "heightNote": '5 stories; Overture h26.8/floors5 slope eave 20 total 22.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Fire escape omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
