#!/usr/bin/env python3
"""Queen Anne Post Office and Regional Headquarters (11000427), Seattle — individual manual sculpt.
Evidence read/seen: S7: New Formalism 4-story concrete precast curtain-wall post office, brick/stone terrazzo marble; Photos not digitized — text-only. Footprint named Schwabacher Hardware.
Footprint: Overture 2026-12-16.0 GERS 2d98ab54-1a65-41ad-b9d4-12b8a578211e, plan 41.4x28.3 m, fill 0.76, azimuth 81.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 18 m, total 20 m. 4 stories; Overture h27.5/floors5 eave 18 total 20.
Gaps: Text-only; footprint identity uncertain."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'2d98ab54-1a65-41ad-b9d4-12b8a578211e','version':1,
  'outline':[[-122.3343616,47.599124],[-122.3348746,47.5991245],[-122.3348746,47.5989663],[-122.3348746,47.5989169],[-122.3348106,47.5989168],[-122.3343616,47.5989163],[-122.3343616,47.599124]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '11000427', '2d98ab54-1a65-41ad-b9d4-12b8a578211e', 'Queen Anne Post Office and Regional Headquarters'
WALL, ROOF, ACCENT = (0.78, 0.74, 0.68, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 18, 20

def build():
    f = Frame(GERS, 81.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.06, 24.01, -10.25, 14.4, 18)  # main mass 36.1x24.6 m
    f.flat_roof(-12.06, 24.01, -10.25, 14.4, 18.12)
    f.walls_rect(-8.45, 20.4, -10.25, -8.28, 17, mat="accent", h0=13)  # clerestory/glass band
    f.flat_roof(-8.45, 20.4, -10.25, -8.28, 17.12)
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.05, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.15, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.35, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.45, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.55, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.65, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.85, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.95, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.05, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.15, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.25, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.35, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.45, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.55, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.65, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.75, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.85, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.95, 1.8, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.05, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.15, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.25, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.35, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.45, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.55, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.65, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.75, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.85, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.95, 1.8, 9.95, 12.95, mullions=1)  # front floor 3
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.05, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.15, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.25, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.35, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.45, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.55, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.65, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.75, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.85, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([-12.06, -10.25], [24.01, -10.25], 0.95, 1.8, 14.45, 17.45, mullions=1)  # front floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([24.01, -10.25], [24.01, 14.4], 0.07, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.21, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.36, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.5, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.64, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.79, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.93, 1.8, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([24.01, -10.25], [24.01, 14.4], 0.07, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.21, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.36, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.5, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.64, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.79, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.93, 1.8, 9.95, 12.95, mullions=1)  # side floor 3
    f.rect([24.01, -10.25], [24.01, 14.4], 0.07, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.21, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.36, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.5, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.64, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.79, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, -10.25], [24.01, 14.4], 0.93, 1.8, 14.45, 17.45, mullions=1)  # side floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.06, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.17, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.28, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.39, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.5, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.61, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.72, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.83, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.94, 1.8, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.06, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.17, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.28, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.39, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.5, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.61, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.72, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.83, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.94, 1.8, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.06, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.17, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.28, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.39, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.5, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.61, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.72, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.83, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.94, 1.8, 9.95, 12.95, mullions=1)  # back floor 3
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.06, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.17, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.28, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.39, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.5, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.61, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.72, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.83, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([24.01, 14.4], [-12.06, 14.4], 0.94, 1.8, 14.45, 17.45, mullions=1)  # back floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.07, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.21, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.36, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.5, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.64, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.79, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.93, 1.8, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.07, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.21, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.36, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.5, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.64, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.79, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.93, 1.8, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.07, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.21, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.36, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.5, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.64, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.79, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.93, 1.8, 9.95, 12.95, mullions=1)  # other floor 3
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.07, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.21, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.36, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.5, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.64, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.79, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.rect([-12.06, 14.4], [-12.06, -10.25], 0.93, 1.8, 14.45, 17.45, mullions=1)  # other floor 4
    f.door([-12.06, -10.25], [24.01, -10.25], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.06, -10.25], [24.01, -10.25], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.06, 24.01, -10.25, 14.4, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -12.06, 24.01, -10.25, -9.95, 18, 20)  # parapet front
    f.box("wall", -12.06, 24.01, 14.1, 14.4, 18, 20)  # parapet back
    f.box("wall", -12.06, -11.76, -10.25, 14.4, 18, 20)  # parapet side
    f.box("wall", 23.71, 24.01, -10.25, 14.4, 18, 20)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('concrete')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '4 stories; Overture h27.5/floors5 eave 18 total 20.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint identity uncertain.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
