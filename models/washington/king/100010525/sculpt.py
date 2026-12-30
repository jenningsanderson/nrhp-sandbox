#!/usr/bin/env python3
"""Continental Hotel (100010525), Seattle — individual manual sculpt.
Evidence read/seen: Nomination Text+Photos NOT DIGITIZED (1965-byte placeholders). Sculpted from Overture footprint (18.6x13.9m, h41.2, named Hotel Seattle) + hotel identity only; labelled not-digitized, low confidence.
Footprint: Overture 2026-12-16.0 GERS b77c5ba8-115a-4f05-b6e0-e7a5abb40e5d, plan 18.6x13.9 m, fill 0.97, azimuth 57.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 41.2 m, total 43 m. Overture h41.2 adopted; ~12 stories assumed, flagged.
Gaps: NOT DIGITIZED; form/fenestration inferred from footprint height only."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b77c5ba8-115a-4f05-b6e0-e7a5abb40e5d','version':1,
  'outline':[[-122.3344604,47.6073044],[-122.33467,47.6072167],[-122.334574,47.6071112],[-122.3343676,47.6071974],[-122.3344604,47.6073044]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100010525', 'b77c5ba8-115a-4f05-b6e0-e7a5abb40e5d', 'Continental Hotel'
WALL, ROOF, ACCENT = (0.72, 0.6, 0.45, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 41.2, 43

def build():
    f = Frame(GERS, 57.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.24, 9.38, -6.97, 6.96, 41.2)  # main mass 18.6x13.9 m
    f.flat_roof(-9.24, 9.38, -6.97, 6.96, 41.32)
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 2.6, 0.35, 3.03, mullions=2)  # storefront front
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 4.38, 6.32, mullions=1)  # front floor 2
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 4.38, 6.32, mullions=1)  # front floor 2
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 4.38, 6.32, mullions=1)  # front floor 2
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 4.38, 6.32, mullions=1)  # front floor 2
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 4.38, 6.32, mullions=1)  # front floor 2
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 7.82, 9.75, mullions=1)  # front floor 3
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 7.82, 9.75, mullions=1)  # front floor 3
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 7.82, 9.75, mullions=1)  # front floor 3
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 7.82, 9.75, mullions=1)  # front floor 3
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 7.82, 9.75, mullions=1)  # front floor 3
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 11.25, 13.18, mullions=1)  # front floor 4
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 11.25, 13.18, mullions=1)  # front floor 4
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 11.25, 13.18, mullions=1)  # front floor 4
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 11.25, 13.18, mullions=1)  # front floor 4
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 11.25, 13.18, mullions=1)  # front floor 4
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 14.68, 16.62, mullions=1)  # front floor 5
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 14.68, 16.62, mullions=1)  # front floor 5
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 14.68, 16.62, mullions=1)  # front floor 5
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 14.68, 16.62, mullions=1)  # front floor 5
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 14.68, 16.62, mullions=1)  # front floor 5
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 18.12, 20.05, mullions=1)  # front floor 6
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 18.12, 20.05, mullions=1)  # front floor 6
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 18.12, 20.05, mullions=1)  # front floor 6
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 18.12, 20.05, mullions=1)  # front floor 6
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 18.12, 20.05, mullions=1)  # front floor 6
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 21.55, 23.48, mullions=1)  # front floor 7
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 21.55, 23.48, mullions=1)  # front floor 7
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 21.55, 23.48, mullions=1)  # front floor 7
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 21.55, 23.48, mullions=1)  # front floor 7
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 21.55, 23.48, mullions=1)  # front floor 7
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 24.98, 26.92, mullions=1)  # front floor 8
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 24.98, 26.92, mullions=1)  # front floor 8
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 24.98, 26.92, mullions=1)  # front floor 8
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 24.98, 26.92, mullions=1)  # front floor 8
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 24.98, 26.92, mullions=1)  # front floor 8
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 28.42, 30.35, mullions=1)  # front floor 9
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 28.42, 30.35, mullions=1)  # front floor 9
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 28.42, 30.35, mullions=1)  # front floor 9
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 28.42, 30.35, mullions=1)  # front floor 9
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 28.42, 30.35, mullions=1)  # front floor 9
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 31.85, 33.78, mullions=1)  # front floor 10
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 31.85, 33.78, mullions=1)  # front floor 10
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 31.85, 33.78, mullions=1)  # front floor 10
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 31.85, 33.78, mullions=1)  # front floor 10
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 31.85, 33.78, mullions=1)  # front floor 10
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 35.28, 37.22, mullions=1)  # front floor 11
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 35.28, 37.22, mullions=1)  # front floor 11
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 35.28, 37.22, mullions=1)  # front floor 11
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 35.28, 37.22, mullions=1)  # front floor 11
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 35.28, 37.22, mullions=1)  # front floor 11
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.1, 1.1, 38.72, 40.65, mullions=1)  # front floor 12
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.3, 1.1, 38.72, 40.65, mullions=1)  # front floor 12
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.5, 1.1, 38.72, 40.65, mullions=1)  # front floor 12
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.7, 1.1, 38.72, 40.65, mullions=1)  # front floor 12
    f.rect([-9.24, -6.97], [9.38, -6.97], 0.9, 1.1, 38.72, 40.65, mullions=1)  # front floor 12
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 2.6, 0.35, 3.03, mullions=2)  # storefront side
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 4.38, 6.32, mullions=1)  # side floor 2
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 4.38, 6.32, mullions=1)  # side floor 2
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 4.38, 6.32, mullions=1)  # side floor 2
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 4.38, 6.32, mullions=1)  # side floor 2
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 7.82, 9.75, mullions=1)  # side floor 3
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 7.82, 9.75, mullions=1)  # side floor 3
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 7.82, 9.75, mullions=1)  # side floor 3
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 7.82, 9.75, mullions=1)  # side floor 3
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 11.25, 13.18, mullions=1)  # side floor 4
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 11.25, 13.18, mullions=1)  # side floor 4
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 11.25, 13.18, mullions=1)  # side floor 4
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 11.25, 13.18, mullions=1)  # side floor 4
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 14.68, 16.62, mullions=1)  # side floor 5
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 14.68, 16.62, mullions=1)  # side floor 5
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 14.68, 16.62, mullions=1)  # side floor 5
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 14.68, 16.62, mullions=1)  # side floor 5
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 18.12, 20.05, mullions=1)  # side floor 6
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 18.12, 20.05, mullions=1)  # side floor 6
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 18.12, 20.05, mullions=1)  # side floor 6
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 18.12, 20.05, mullions=1)  # side floor 6
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 21.55, 23.48, mullions=1)  # side floor 7
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 21.55, 23.48, mullions=1)  # side floor 7
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 21.55, 23.48, mullions=1)  # side floor 7
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 21.55, 23.48, mullions=1)  # side floor 7
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 24.98, 26.92, mullions=1)  # side floor 8
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 24.98, 26.92, mullions=1)  # side floor 8
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 24.98, 26.92, mullions=1)  # side floor 8
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 24.98, 26.92, mullions=1)  # side floor 8
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 28.42, 30.35, mullions=1)  # side floor 9
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 28.42, 30.35, mullions=1)  # side floor 9
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 28.42, 30.35, mullions=1)  # side floor 9
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 28.42, 30.35, mullions=1)  # side floor 9
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 31.85, 33.78, mullions=1)  # side floor 10
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 31.85, 33.78, mullions=1)  # side floor 10
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 31.85, 33.78, mullions=1)  # side floor 10
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 31.85, 33.78, mullions=1)  # side floor 10
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 35.28, 37.22, mullions=1)  # side floor 11
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 35.28, 37.22, mullions=1)  # side floor 11
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 35.28, 37.22, mullions=1)  # side floor 11
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 35.28, 37.22, mullions=1)  # side floor 11
    f.rect([9.38, -6.97], [9.38, 6.96], 0.12, 1.1, 38.72, 40.65, mullions=1)  # side floor 12
    f.rect([9.38, -6.97], [9.38, 6.96], 0.38, 1.1, 38.72, 40.65, mullions=1)  # side floor 12
    f.rect([9.38, -6.97], [9.38, 6.96], 0.62, 1.1, 38.72, 40.65, mullions=1)  # side floor 12
    f.rect([9.38, -6.97], [9.38, 6.96], 0.88, 1.1, 38.72, 40.65, mullions=1)  # side floor 12
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 0.95, 2.88, mullions=1)  # back floor 1
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 4.38, 6.32, mullions=1)  # back floor 2
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 4.38, 6.32, mullions=1)  # back floor 2
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 4.38, 6.32, mullions=1)  # back floor 2
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 4.38, 6.32, mullions=1)  # back floor 2
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 7.82, 9.75, mullions=1)  # back floor 3
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 7.82, 9.75, mullions=1)  # back floor 3
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 7.82, 9.75, mullions=1)  # back floor 3
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 7.82, 9.75, mullions=1)  # back floor 3
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 11.25, 13.18, mullions=1)  # back floor 4
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 11.25, 13.18, mullions=1)  # back floor 4
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 11.25, 13.18, mullions=1)  # back floor 4
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 11.25, 13.18, mullions=1)  # back floor 4
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 14.68, 16.62, mullions=1)  # back floor 5
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 14.68, 16.62, mullions=1)  # back floor 5
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 14.68, 16.62, mullions=1)  # back floor 5
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 14.68, 16.62, mullions=1)  # back floor 5
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 18.12, 20.05, mullions=1)  # back floor 6
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 18.12, 20.05, mullions=1)  # back floor 6
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 18.12, 20.05, mullions=1)  # back floor 6
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 18.12, 20.05, mullions=1)  # back floor 6
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 21.55, 23.48, mullions=1)  # back floor 7
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 21.55, 23.48, mullions=1)  # back floor 7
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 21.55, 23.48, mullions=1)  # back floor 7
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 21.55, 23.48, mullions=1)  # back floor 7
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 24.98, 26.92, mullions=1)  # back floor 8
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 24.98, 26.92, mullions=1)  # back floor 8
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 24.98, 26.92, mullions=1)  # back floor 8
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 24.98, 26.92, mullions=1)  # back floor 8
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 28.42, 30.35, mullions=1)  # back floor 9
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 28.42, 30.35, mullions=1)  # back floor 9
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 28.42, 30.35, mullions=1)  # back floor 9
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 28.42, 30.35, mullions=1)  # back floor 9
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 31.85, 33.78, mullions=1)  # back floor 10
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 31.85, 33.78, mullions=1)  # back floor 10
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 31.85, 33.78, mullions=1)  # back floor 10
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 31.85, 33.78, mullions=1)  # back floor 10
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 35.28, 37.22, mullions=1)  # back floor 11
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 35.28, 37.22, mullions=1)  # back floor 11
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 35.28, 37.22, mullions=1)  # back floor 11
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 35.28, 37.22, mullions=1)  # back floor 11
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.12, 1.1, 38.72, 40.65, mullions=1)  # back floor 12
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.38, 1.1, 38.72, 40.65, mullions=1)  # back floor 12
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.62, 1.1, 38.72, 40.65, mullions=1)  # back floor 12
    f.rect([9.38, 6.96], [-9.24, 6.96], 0.88, 1.1, 38.72, 40.65, mullions=1)  # back floor 12
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 0.95, 2.88, mullions=1)  # other floor 1
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 4.38, 6.32, mullions=1)  # other floor 2
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 4.38, 6.32, mullions=1)  # other floor 2
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 4.38, 6.32, mullions=1)  # other floor 2
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 4.38, 6.32, mullions=1)  # other floor 2
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 7.82, 9.75, mullions=1)  # other floor 3
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 7.82, 9.75, mullions=1)  # other floor 3
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 7.82, 9.75, mullions=1)  # other floor 3
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 7.82, 9.75, mullions=1)  # other floor 3
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 11.25, 13.18, mullions=1)  # other floor 4
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 11.25, 13.18, mullions=1)  # other floor 4
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 11.25, 13.18, mullions=1)  # other floor 4
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 11.25, 13.18, mullions=1)  # other floor 4
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 14.68, 16.62, mullions=1)  # other floor 5
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 14.68, 16.62, mullions=1)  # other floor 5
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 14.68, 16.62, mullions=1)  # other floor 5
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 14.68, 16.62, mullions=1)  # other floor 5
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 18.12, 20.05, mullions=1)  # other floor 6
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 18.12, 20.05, mullions=1)  # other floor 6
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 18.12, 20.05, mullions=1)  # other floor 6
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 18.12, 20.05, mullions=1)  # other floor 6
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 21.55, 23.48, mullions=1)  # other floor 7
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 21.55, 23.48, mullions=1)  # other floor 7
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 21.55, 23.48, mullions=1)  # other floor 7
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 21.55, 23.48, mullions=1)  # other floor 7
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 24.98, 26.92, mullions=1)  # other floor 8
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 24.98, 26.92, mullions=1)  # other floor 8
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 24.98, 26.92, mullions=1)  # other floor 8
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 24.98, 26.92, mullions=1)  # other floor 8
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 28.42, 30.35, mullions=1)  # other floor 9
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 28.42, 30.35, mullions=1)  # other floor 9
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 28.42, 30.35, mullions=1)  # other floor 9
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 28.42, 30.35, mullions=1)  # other floor 9
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 31.85, 33.78, mullions=1)  # other floor 10
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 31.85, 33.78, mullions=1)  # other floor 10
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 31.85, 33.78, mullions=1)  # other floor 10
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 31.85, 33.78, mullions=1)  # other floor 10
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 35.28, 37.22, mullions=1)  # other floor 11
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 35.28, 37.22, mullions=1)  # other floor 11
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 35.28, 37.22, mullions=1)  # other floor 11
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 35.28, 37.22, mullions=1)  # other floor 11
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.12, 1.1, 38.72, 40.65, mullions=1)  # other floor 12
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.38, 1.1, 38.72, 40.65, mullions=1)  # other floor 12
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.62, 1.1, 38.72, 40.65, mullions=1)  # other floor 12
    f.rect([-9.24, 6.96], [-9.24, -6.97], 0.88, 1.1, 38.72, 40.65, mullions=1)  # other floor 12
    f.door([-9.24, -6.97], [9.38, -6.97], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.24, -6.97], [9.38, -6.97], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.24, 9.38, -6.97, 6.96, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -9.24, 9.38, -6.97, -6.67, 41.2, 43)  # parapet front
    f.box("wall", -9.24, 9.38, 6.66, 6.96, 41.2, 43)  # parapet back
    f.box("wall", -9.24, -8.94, -6.97, 6.96, 41.2, 43)  # parapet side
    f.box("wall", 9.08, 9.38, -6.97, 6.96, 41.2, 43)  # parapet side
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
             "heightNote": 'Overture h41.2 adopted; ~12 stories assumed, flagged.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'NOT DIGITIZED; form/fenestration inferred from footprint height only.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
