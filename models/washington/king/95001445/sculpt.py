#!/usr/bin/env python3
"""Shafer Building (95001445), Seattle — individual manual sculpt.
Evidence read/seen: S7: Chicago/Skyscraper glass windows wood frames concrete columns terra-cotta cladding; Photo p1 viewed 10-story grid facade storefront.
Footprint: Overture 2026-12-16.0 GERS c5d4852b-017c-45e6-9a73-72733e1cebf7, plan 37.0x16.6 m, fill 0.99, azimuth 58.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 33 m, total 35.4 m. 10 stories; Overture h35.4/floors10 eave 33 total 35.4.
Gaps: Light well omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c5d4852b-017c-45e6-9a73-72733e1cebf7','version':1,
  'outline':[[-122.335409,47.6120033],[-122.3358257,47.611829],[-122.3357095,47.611701],[-122.3352914,47.6118781],[-122.335409,47.6120033]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '95001445', 'c5d4852b-017c-45e6-9a73-72733e1cebf7', 'Shafer Building'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 33, 35.4

def build():
    f = Frame(GERS, 58.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.44, 18.55, -8.34, 8.28, 33)  # main mass 37.0x16.6 m
    f.flat_roof(-18.44, 18.55, -8.34, 8.28, 33.12)
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 2.6, 0.35, 2.9, mullions=2)  # storefront front
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 4.25, 6.05, mullions=1)  # front floor 2
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 7.55, 9.35, mullions=1)  # front floor 3
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 10.85, 12.65, mullions=1)  # front floor 4
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 14.15, 15.95, mullions=1)  # front floor 5
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 17.45, 19.25, mullions=1)  # front floor 6
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 20.75, 22.55, mullions=1)  # front floor 7
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 24.05, 25.85, mullions=1)  # front floor 8
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 27.35, 29.15, mullions=1)  # front floor 9
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.06, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.17, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.28, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.39, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.5, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.61, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.72, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.83, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([-18.44, -8.34], [18.55, -8.34], 0.94, 1.9, 30.65, 32.45, mullions=1)  # front floor 10
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 2.6, 0.35, 2.9, mullions=2)  # storefront side
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 2.6, 0.35, 2.9, mullions=2)  # storefront side
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 2.6, 0.35, 2.9, mullions=2)  # storefront side
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 2.6, 0.35, 2.9, mullions=2)  # storefront side
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 4.25, 6.05, mullions=1)  # side floor 2
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 4.25, 6.05, mullions=1)  # side floor 2
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 4.25, 6.05, mullions=1)  # side floor 2
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 4.25, 6.05, mullions=1)  # side floor 2
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 7.55, 9.35, mullions=1)  # side floor 3
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 7.55, 9.35, mullions=1)  # side floor 3
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 7.55, 9.35, mullions=1)  # side floor 3
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 7.55, 9.35, mullions=1)  # side floor 3
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 10.85, 12.65, mullions=1)  # side floor 4
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 10.85, 12.65, mullions=1)  # side floor 4
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 10.85, 12.65, mullions=1)  # side floor 4
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 10.85, 12.65, mullions=1)  # side floor 4
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 14.15, 15.95, mullions=1)  # side floor 5
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 14.15, 15.95, mullions=1)  # side floor 5
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 14.15, 15.95, mullions=1)  # side floor 5
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 14.15, 15.95, mullions=1)  # side floor 5
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 17.45, 19.25, mullions=1)  # side floor 6
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 17.45, 19.25, mullions=1)  # side floor 6
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 17.45, 19.25, mullions=1)  # side floor 6
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 17.45, 19.25, mullions=1)  # side floor 6
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 20.75, 22.55, mullions=1)  # side floor 7
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 20.75, 22.55, mullions=1)  # side floor 7
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 20.75, 22.55, mullions=1)  # side floor 7
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 20.75, 22.55, mullions=1)  # side floor 7
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 24.05, 25.85, mullions=1)  # side floor 8
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 24.05, 25.85, mullions=1)  # side floor 8
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 24.05, 25.85, mullions=1)  # side floor 8
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 24.05, 25.85, mullions=1)  # side floor 8
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 27.35, 29.15, mullions=1)  # side floor 9
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 27.35, 29.15, mullions=1)  # side floor 9
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 27.35, 29.15, mullions=1)  # side floor 9
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 27.35, 29.15, mullions=1)  # side floor 9
    f.rect([18.55, -8.34], [18.55, 8.28], 0.12, 1.9, 30.65, 32.45, mullions=1)  # side floor 10
    f.rect([18.55, -8.34], [18.55, 8.28], 0.38, 1.9, 30.65, 32.45, mullions=1)  # side floor 10
    f.rect([18.55, -8.34], [18.55, 8.28], 0.62, 1.9, 30.65, 32.45, mullions=1)  # side floor 10
    f.rect([18.55, -8.34], [18.55, 8.28], 0.88, 1.9, 30.65, 32.45, mullions=1)  # side floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 0.95, 2.75, mullions=1)  # back floor 1
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 4.25, 6.05, mullions=1)  # back floor 2
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 7.55, 9.35, mullions=1)  # back floor 3
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 10.85, 12.65, mullions=1)  # back floor 4
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 14.15, 15.95, mullions=1)  # back floor 5
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 17.45, 19.25, mullions=1)  # back floor 6
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 20.75, 22.55, mullions=1)  # back floor 7
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 24.05, 25.85, mullions=1)  # back floor 8
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 27.35, 29.15, mullions=1)  # back floor 9
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.06, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.19, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.31, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.44, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.56, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.69, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.81, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([18.55, 8.28], [-18.44, 8.28], 0.94, 1.9, 30.65, 32.45, mullions=1)  # back floor 10
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 0.95, 2.75, mullions=1)  # other floor 1
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 0.95, 2.75, mullions=1)  # other floor 1
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 0.95, 2.75, mullions=1)  # other floor 1
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 0.95, 2.75, mullions=1)  # other floor 1
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 4.25, 6.05, mullions=1)  # other floor 2
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 4.25, 6.05, mullions=1)  # other floor 2
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 4.25, 6.05, mullions=1)  # other floor 2
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 4.25, 6.05, mullions=1)  # other floor 2
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 7.55, 9.35, mullions=1)  # other floor 3
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 7.55, 9.35, mullions=1)  # other floor 3
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 7.55, 9.35, mullions=1)  # other floor 3
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 7.55, 9.35, mullions=1)  # other floor 3
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 10.85, 12.65, mullions=1)  # other floor 4
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 10.85, 12.65, mullions=1)  # other floor 4
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 10.85, 12.65, mullions=1)  # other floor 4
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 10.85, 12.65, mullions=1)  # other floor 4
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 14.15, 15.95, mullions=1)  # other floor 5
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 14.15, 15.95, mullions=1)  # other floor 5
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 14.15, 15.95, mullions=1)  # other floor 5
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 14.15, 15.95, mullions=1)  # other floor 5
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 17.45, 19.25, mullions=1)  # other floor 6
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 17.45, 19.25, mullions=1)  # other floor 6
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 17.45, 19.25, mullions=1)  # other floor 6
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 17.45, 19.25, mullions=1)  # other floor 6
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 20.75, 22.55, mullions=1)  # other floor 7
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 20.75, 22.55, mullions=1)  # other floor 7
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 20.75, 22.55, mullions=1)  # other floor 7
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 20.75, 22.55, mullions=1)  # other floor 7
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 24.05, 25.85, mullions=1)  # other floor 8
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 24.05, 25.85, mullions=1)  # other floor 8
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 24.05, 25.85, mullions=1)  # other floor 8
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 24.05, 25.85, mullions=1)  # other floor 8
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 27.35, 29.15, mullions=1)  # other floor 9
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 27.35, 29.15, mullions=1)  # other floor 9
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 27.35, 29.15, mullions=1)  # other floor 9
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 27.35, 29.15, mullions=1)  # other floor 9
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.12, 1.9, 30.65, 32.45, mullions=1)  # other floor 10
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.38, 1.9, 30.65, 32.45, mullions=1)  # other floor 10
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.62, 1.9, 30.65, 32.45, mullions=1)  # other floor 10
    f.rect([-18.44, 8.28], [-18.44, -8.34], 0.88, 1.9, 30.65, 32.45, mullions=1)  # other floor 10
    f.door([-18.44, -8.34], [18.55, -8.34], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.44, -8.34], [18.55, -8.34], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.44, 18.55, -8.34, 8.28, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-18.62, 18.73, -8.52, 8.46, 33, mat="trim", h0=32.3)  # cornice band
    f.box("wall", -18.44, 18.55, -8.34, -8.04, 33, 35.4)  # parapet front
    f.box("wall", -18.44, 18.55, 7.98, 8.28, 33, 35.4)  # parapet back
    f.box("wall", -18.44, -18.14, -8.34, 8.28, 33, 35.4)  # parapet side
    f.box("wall", 18.25, 18.55, -8.34, 8.28, 33, 35.4)  # parapet side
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
             "heightNote": '10 stories; Overture h35.4/floors10 eave 33 total 35.4.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Light well omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
