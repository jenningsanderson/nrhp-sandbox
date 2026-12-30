#!/usr/bin/env python3
"""Union Stables (13000210), Seattle — individual manual sculpt.
Evidence read/seen: S7: Italian Renaissance brick cast stone/terra-cotta 4-story 120x120ft full parcel bearing brick large regular windows Roman-arch 4th central bays; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 8f730e92-c9de-44aa-892d-e5625fc0924f, plan 46.3x45.8 m, fill 0.62, azimuth 60.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 18 m, total 20 m. 4 stories; Overture h22/floors4 eave 18 total 20.
Gaps: Text-only."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'8f730e92-c9de-44aa-892d-e5625fc0924f','version':3,
  'outline':[[-122.3457888,47.6123296],[-122.3461508,47.6125433],[-122.3464708,47.6122969],[-122.3461088,47.6120832],[-122.3457888,47.6123296]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000210', '8f730e92-c9de-44aa-892d-e5625fc0924f', 'Union Stables'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 18, 20

def build():
    f = Frame(GERS, 60.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.3, 18.3, -18.3, 18.3, 18)  # main mass 36.6x36.6 m
    f.flat_roof(-18.3, 18.3, -18.3, 18.3, 18.12)
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.06, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.17, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.28, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.39, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.61, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.72, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.83, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.94, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.06, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.17, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.28, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.39, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.5, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.61, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.72, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.83, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.94, 2, 5.45, 8.45)  # front floor 2
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.06, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.17, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.28, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.39, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.5, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.61, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.72, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.83, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.94, 2, 9.95, 12.95)  # front floor 3
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.06, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.17, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.28, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.39, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.5, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.61, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.72, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.83, 2, 14.45, 17.45)  # front floor 4
    f.arch([-18.3, -18.3], [18.3, -18.3], 0.94, 2, 14.45, 17.45)  # front floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.06, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.17, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.28, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.39, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.5, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.61, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.72, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.83, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.94, 2, 0.95, 3.95)  # side floor 1
    f.arch([18.3, -18.3], [18.3, 18.3], 0.06, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.17, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.28, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.39, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.5, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.61, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.72, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.83, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.94, 2, 5.45, 8.45)  # side floor 2
    f.arch([18.3, -18.3], [18.3, 18.3], 0.06, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.17, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.28, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.39, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.5, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.61, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.72, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.83, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.94, 2, 9.95, 12.95)  # side floor 3
    f.arch([18.3, -18.3], [18.3, 18.3], 0.06, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.17, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.28, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.39, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.5, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.61, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.72, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.83, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, -18.3], [18.3, 18.3], 0.94, 2, 14.45, 17.45)  # side floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.06, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.19, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.31, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.44, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.56, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.69, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.81, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.94, 2, 0.95, 3.95)  # back floor 1
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.06, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.19, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.31, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.44, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.56, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.69, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.81, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.94, 2, 5.45, 8.45)  # back floor 2
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.06, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.19, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.31, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.44, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.56, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.69, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.81, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.94, 2, 9.95, 12.95)  # back floor 3
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.06, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.19, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.31, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.44, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.56, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.69, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.81, 2, 14.45, 17.45)  # back floor 4
    f.arch([18.3, 18.3], [-18.3, 18.3], 0.94, 2, 14.45, 17.45)  # back floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.06, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.17, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.28, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.39, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.5, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.61, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.72, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.83, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.94, 2, 0.95, 3.95)  # other floor 1
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.06, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.17, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.28, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.39, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.5, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.61, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.72, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.83, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.94, 2, 5.45, 8.45)  # other floor 2
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.06, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.17, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.28, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.39, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.5, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.61, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.72, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.83, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.94, 2, 9.95, 12.95)  # other floor 3
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.06, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.17, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.28, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.39, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.5, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.61, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.72, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.83, 2, 14.45, 17.45)  # other floor 4
    f.arch([-18.3, 18.3], [-18.3, -18.3], 0.94, 2, 14.45, 17.45)  # other floor 4
    f.door([-18.3, -18.3], [18.3, -18.3], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.3, -18.3], [18.3, -18.3], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.3, 18.3, -18.3, 18.3, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-18.48, 18.48, -18.48, 18.48, 18, mat="trim", h0=17.3)  # cornice band
    f.box("wall", -18.3, 18.3, -18.3, -18, 18, 20)  # parapet front
    f.box("wall", -18.3, 18.3, 18, 18.3, 18, 20)  # parapet back
    f.box("wall", -18.3, -18, -18.3, 18.3, 18, 20)  # parapet side
    f.box("wall", 18, 18.3, -18.3, 18.3, 18, 20)  # parapet side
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
             "heightNote": '4 stories; Overture h22/floors4 eave 18 total 20.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
