#!/usr/bin/env python3
"""Skinner Building (78002756), Seattle — individual manual sculpt.
Evidence read/seen: S7: sandstone cut-stone 3 street facades, 7 stories recessed upper 14 bays, hipped red mission tile parapets cornices; Photo p1 viewed long stone block storefront.
Footprint: Overture 2026-12-16.0 GERS b3b2a61f-28b4-480a-a0b8-b087a3fd5b9b, plan 108.8x43.5 m, fill 0.79, azimuth 151.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 28 m, total 32 m. 7 stories; Overture h37.3/floors6 eave 28 total 32.
Gaps: Recess simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b3b2a61f-28b4-480a-a0b8-b087a3fd5b9b','version':3,
  'outline':[[-122.3338675,47.6089766],[-122.3337319,47.6088284],[-122.3333106,47.6090038],[-122.3334064,47.6091085],[-122.3338009,47.6095393],[-122.3338776,47.609623],[-122.3341119,47.6095255],[-122.3341361,47.609552],[-122.3341602,47.6095783],[-122.3341924,47.6096135],[-122.3339582,47.609711],[-122.3340629,47.6098254],[-122.3344842,47.6096501],[-122.3343473,47.6095005],[-122.3342211,47.6093627],[-122.3339959,47.6091167],[-122.33399,47.6091103],[-122.3338675,47.6089766]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '78002756', 'b3b2a61f-28b4-480a-a0b8-b087a3fd5b9b', 'Skinner Building'
WALL, ROOF, ACCENT = (0.82, 0.76, 0.66, 1), (0.62, 0.36, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 28, 32

def build():
    f = Frame(GERS, 151.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-39.29, 57.38, -17.2, 21.46, 28)  # main mass 96.7x38.7 m
    f.hip_roof(-39.29, 57.38, -17.2, 21.46, 28, 32, 12.37, over=0.35)
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.03, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.09, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.16, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.22, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.28, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.34, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.41, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.47, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.53, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.59, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.66, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.72, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.78, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.84, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.91, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([-39.29, -17.2], [57.38, -17.2], 0.97, 1.1, 24.95, 27.45, mullions=1)  # front floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([57.38, -17.2], [57.38, 21.46], 0.07, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.21, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.36, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.5, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.64, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.79, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, -17.2], [57.38, 21.46], 0.93, 1.1, 24.95, 27.45, mullions=1)  # side floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.03, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.1, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.17, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.23, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.3, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.37, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.43, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.5, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.57, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.63, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.7, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.77, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.83, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.9, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([57.38, 21.46], [-39.29, 21.46], 0.97, 1.1, 24.95, 27.45, mullions=1)  # back floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.07, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.21, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.36, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.5, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.64, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.79, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.rect([-39.29, 21.46], [-39.29, -17.2], 0.93, 1.1, 24.95, 27.45, mullions=1)  # other floor 7
    f.door([-39.29, -17.2], [57.38, -17.2], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-39.29, -17.2], [57.38, -17.2], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-39.29, 57.38, -17.2, 21.46, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-39.47, 57.56, -17.38, 21.64, 28, mat="trim", h0=27.2)  # cornice band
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
             "heightNote": '7 stories; Overture h37.3/floors6 eave 28 total 32.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Recess simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
