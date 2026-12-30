#!/usr/bin/env python3
"""Leamington Hotel and Apartments (94000419), Seattle — individual manual sculpt.
Evidence read/seen: S7: Classical/Tudor Revival brick+terra-cotta hotel apartments; Photo p1 viewed: 4-story dark brick block, regular bays, cornice.
Footprint: Overture 2026-12-16.0 GERS 2d9c518f-2dde-4fa8-a2ea-919f7e179c1d, plan 39.7x37.5 m, fill 0.64, azimuth 142.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 15 m, total 17.2 m. 4 stories; Overture h17.2/floors4 eave 15 total 17.2.
Gaps: Ornament simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'2d9c518f-2dde-4fa8-a2ea-919f7e179c1d','version':3,
  'outline':[[-122.3323801,47.6050928],[-122.3322838,47.6049889],[-122.3322045,47.6049038],[-122.3320757,47.604958],[-122.332328,47.6052365],[-122.332712,47.6050759],[-122.3324572,47.6047974],[-122.3323287,47.6048515],[-122.332498,47.6050349],[-122.3324908,47.6050477],[-122.3324803,47.6050519],[-122.3323801,47.6050928]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '94000419', '2d9c518f-2dde-4fa8-a2ea-919f7e179c1d', 'Leamington Hotel and Apartments'
WALL, ROOF, ACCENT = (0.46, 0.32, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 15, 17.2

def build():
    f = Frame(GERS, 142.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-17.43, 14.31, -14.53, 15.49, 15)  # main mass 31.7x30.0 m
    f.flat_roof(-17.43, 14.31, -14.53, 15.49, 15.12)
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.06, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.17, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.28, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.39, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.5, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.61, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.72, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.83, 2.12, 0.1, 3.45)  # ground arch front
    f.arch([-17.43, -14.53], [14.31, -14.53], 0.94, 2.12, 0.1, 3.45)  # ground arch front
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.06, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.17, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.28, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.39, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.5, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.61, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.72, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.83, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.94, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.06, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.17, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.28, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.39, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.5, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.61, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.72, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.83, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.94, 1.1, 8.45, 10.7, mullions=1)  # front floor 3
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.06, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.17, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.28, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.39, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.5, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.61, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.72, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.83, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([-17.43, -14.53], [14.31, -14.53], 0.94, 1.1, 12.2, 14.45, mullions=1)  # front floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.07, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.21, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.36, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.5, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.64, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.79, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.93, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([14.31, -14.53], [14.31, 15.49], 0.07, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.21, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.36, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.5, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.64, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.79, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.93, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([14.31, -14.53], [14.31, 15.49], 0.07, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.21, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.36, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.5, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.64, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.79, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.93, 1.1, 8.45, 10.7, mullions=1)  # side floor 3
    f.rect([14.31, -14.53], [14.31, 15.49], 0.07, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.21, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.36, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.5, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.64, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.79, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, -14.53], [14.31, 15.49], 0.93, 1.1, 12.2, 14.45, mullions=1)  # side floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.06, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.19, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.31, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.44, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.56, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.69, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.81, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.94, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.06, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.19, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.31, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.44, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.56, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.69, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.81, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.94, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.06, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.19, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.31, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.44, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.56, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.69, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.81, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.94, 1.1, 8.45, 10.7, mullions=1)  # back floor 3
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.06, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.19, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.31, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.44, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.56, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.69, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.81, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([14.31, 15.49], [-17.43, 15.49], 0.94, 1.1, 12.2, 14.45, mullions=1)  # back floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.07, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.21, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.36, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.5, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.64, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.79, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.93, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.07, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.21, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.36, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.5, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.64, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.79, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.93, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.07, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.21, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.36, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.5, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.64, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.79, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.93, 1.1, 8.45, 10.7, mullions=1)  # other floor 3
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.07, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.21, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.36, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.5, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.64, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.79, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.rect([-17.43, 15.49], [-17.43, -14.53], 0.93, 1.1, 12.2, 14.45, mullions=1)  # other floor 4
    f.door([-17.43, -14.53], [14.31, -14.53], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17.43, -14.53], [14.31, -14.53], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17.43, 14.31, -14.53, 15.49, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-17.61, 14.49, -14.71, 15.67, 15, mat="trim", h0=14.4)  # cornice band
    f.box("wall", -17.43, 14.31, -14.53, -14.23, 15, 17.2)  # parapet front
    f.box("wall", -17.43, 14.31, 15.19, 15.49, 15, 17.2)  # parapet back
    f.box("wall", -17.43, -17.13, -14.53, 15.49, 15, 17.2)  # parapet side
    f.box("wall", 14.01, 14.31, -14.53, 15.49, 15, 17.2)  # parapet side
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
             "heightNote": '4 stories; Overture h17.2/floors4 eave 15 total 17.2.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Ornament simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
