#!/usr/bin/env python3
"""Lyon Building (95000806), Seattle — individual manual sculpt.
Evidence read/seen: S7: Chicago School brick/terra-cotta, stone foundation; Photo p1 viewed: 6-story block, regular bays, storefront, cornice (Morrison Hotel).
Footprint: Overture 2026-12-16.0 GERS d1fdfcdc-62ea-4220-8d71-c58aaa5de584, plan 57.4x35.8 m, fill 0.75, azimuth 145.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 24 m, total 26 m. 6 stories photo; Overture h36.3/floors8 slope eave 24 total 26.
Gaps: Footprint includes hotel complex."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d1fdfcdc-62ea-4220-8d71-c58aaa5de584','version':3,
  'outline':[[-122.3313528,47.6019106],[-122.3309775,47.6020666],[-122.3313676,47.6024934],[-122.3316507,47.6023757],[-122.3317439,47.602337],[-122.3316114,47.6021921],[-122.3313389,47.6023053],[-122.3312957,47.6022581],[-122.3315672,47.6021453],[-122.3314828,47.602053],[-122.3312131,47.602165],[-122.3311696,47.6021174],[-122.3314394,47.6020053],[-122.3313528,47.6019106]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '95000806', 'd1fdfcdc-62ea-4220-8d71-c58aaa5de584', 'Lyon Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 24, 26

def build():
    f = Frame(GERS, 145.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-24.51, 25.18, -12.05, 19.01, 24)  # main mass 49.7x31.1 m
    f.flat_roof(-24.51, 25.18, -12.05, 19.01, 24.12)
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.04, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.12, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.29, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.38, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.46, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.54, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.62, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.71, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.88, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.96, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.04, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.12, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.21, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.29, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.38, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.46, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.54, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.62, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.71, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.79, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.88, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.96, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.04, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.12, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.21, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.29, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.38, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.46, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.54, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.62, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.71, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.79, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.88, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.96, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.04, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.12, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.21, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.29, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.38, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.46, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.54, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.62, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.71, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.79, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.88, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.96, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.04, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.12, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.21, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.29, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.38, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.46, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.54, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.62, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.71, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.79, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.88, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.96, 1.1, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.04, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.12, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.21, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.29, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.38, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.46, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.54, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.62, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.71, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.79, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.88, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([-24.51, -12.05], [25.18, -12.05], 0.96, 1.1, 20.95, 23.45, mullions=1)  # front floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([25.18, -12.05], [25.18, 19.01], 0.07, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.21, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.36, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.5, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.64, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.79, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.93, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([25.18, -12.05], [25.18, 19.01], 0.07, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.21, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.36, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.5, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.64, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.79, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.93, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([25.18, -12.05], [25.18, 19.01], 0.07, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.21, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.36, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.5, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.64, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.79, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.93, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([25.18, -12.05], [25.18, 19.01], 0.07, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.21, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.36, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.5, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.64, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.79, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.93, 1.1, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([25.18, -12.05], [25.18, 19.01], 0.07, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.21, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.36, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.5, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.64, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.79, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, -12.05], [25.18, 19.01], 0.93, 1.1, 20.95, 23.45, mullions=1)  # side floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.05, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.14, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.23, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.32, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.41, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.5, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.59, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.68, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.77, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.86, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.95, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.05, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.14, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.23, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.32, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.41, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.5, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.59, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.68, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.77, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.86, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.95, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.05, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.14, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.23, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.32, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.41, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.5, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.59, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.68, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.77, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.86, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.95, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.05, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.14, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.23, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.32, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.41, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.5, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.59, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.68, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.77, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.86, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.95, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.05, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.14, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.23, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.32, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.41, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.5, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.59, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.68, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.77, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.86, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.95, 1.1, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.05, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.14, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.23, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.32, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.41, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.5, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.59, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.68, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.77, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.86, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([25.18, 19.01], [-24.51, 19.01], 0.95, 1.1, 20.95, 23.45, mullions=1)  # back floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.07, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.21, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.36, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.5, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.64, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.79, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.93, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.07, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.21, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.36, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.5, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.64, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.79, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.93, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.07, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.21, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.36, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.5, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.64, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.79, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.93, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.07, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.21, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.36, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.5, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.64, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.79, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.93, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.07, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.21, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.36, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.5, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.64, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.79, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.93, 1.1, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.07, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.21, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.36, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.5, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.64, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.79, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.rect([-24.51, 19.01], [-24.51, -12.05], 0.93, 1.1, 20.95, 23.45, mullions=1)  # other floor 6
    f.door([-24.51, -12.05], [25.18, -12.05], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-24.51, -12.05], [25.18, -12.05], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-24.51, 25.18, -12.05, 19.01, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-24.69, 25.36, -12.23, 19.19, 24, mat="trim", h0=23.3)  # cornice band
    f.box("wall", -24.51, 25.18, -12.05, -11.75, 24, 26)  # parapet front
    f.box("wall", -24.51, 25.18, 18.71, 19.01, 24, 26)  # parapet back
    f.box("wall", -24.51, -24.21, -12.05, 19.01, 24, 26)  # parapet side
    f.box("wall", 24.88, 25.18, -12.05, 19.01, 24, 26)  # parapet side
    f.walls_rect(-24.61, 25.28, -12.15, 19.11, 4.68, mat="trim", h0=4.5)  # belt course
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
             "heightNote": '6 stories photo; Overture h36.3/floors8 slope eave 24 total 26.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint includes hotel complex.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
