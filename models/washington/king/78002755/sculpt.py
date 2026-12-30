#!/usr/bin/env python3
"""Seattle Electric Company Georgetown Steam Plant (78002755), Seattle — individual manual sculpt.
Evidence read/seen: S7: reinforced concrete frame steam plant, cast concrete grids, 1906 date panel, belt/cornice, roof clerestory casements; Photo p1 viewed tall industrial facade. Footprint named Boeing 3-333.
Footprint: Overture 2026-12-16.0 GERS c5421a4e-36f5-431d-b8fb-caefb889dffc, plan 71.4x15.8 m, fill 0.83, azimuth 51.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 18 m, total 21 m. Tall plant; Overture h10.5 eave 18 total 21.
Gaps: Stacks/machinery omitted; footprint identity uncertain."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c5421a4e-36f5-431d-b8fb-caefb889dffc','version':1,
  'outline':[[-122.3176598,47.5413796],[-122.3176699,47.5413879],[-122.3169849,47.5417675],[-122.317026,47.5418015],[-122.3170089,47.541811],[-122.3170219,47.5418217],[-122.3170347,47.5418146],[-122.3170424,47.5418209],[-122.317031,47.5418273],[-122.3170806,47.5418684],[-122.3176019,47.5415795],[-122.3176125,47.5415882],[-122.317665,47.5415591],[-122.3176543,47.5415502],[-122.3178146,47.5414615],[-122.3176933,47.5413611],[-122.3176598,47.5413796]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '78002755', 'c5421a4e-36f5-431d-b8fb-caefb889dffc', 'Seattle Electric Company Georgetown Steam Plant'
WALL, ROOF, ACCENT = (0.74, 0.68, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 18, 21

def build():
    f = Frame(GERS, 51.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-37.09, 27.96, -8.1, 6.29, 18)  # main mass 65.1x14.4 m
    f.flat_roof(-37.09, 27.96, -8.1, 6.29, 18.12)
    f.walls_rect(-31.89, 22.76, -6.66, -5.22, 20.5, mat="accent", h0=18)  # clerestory/glass band
    f.flat_roof(-31.89, 22.76, -6.66, -5.22, 20.62)
    f.cylinder(21.46, 2.7, 0, 34, 3, seg=14)  # stack/silo
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.05, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.15, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.25, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.35, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.45, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.55, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.65, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.75, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.85, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-37.09, -8.1], [27.96, -8.1], 0.95, 2.2, 0.1, 3.8)  # ground arch front
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.05, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.15, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.25, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.35, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.45, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.55, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.65, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.75, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.85, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.95, 2.2, 6.95, 11.45, mullions=1)  # front floor 2
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.05, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.15, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.25, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.35, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.45, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.55, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.65, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.75, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.85, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([-37.09, -8.1], [27.96, -8.1], 0.95, 2.2, 12.95, 17.45, mullions=1)  # front floor 3
    f.rect([27.96, -8.1], [27.96, 6.29], 0.17, 2.2, 0.95, 5.45, mullions=1)  # side floor 1
    f.rect([27.96, -8.1], [27.96, 6.29], 0.5, 2.2, 0.95, 5.45, mullions=1)  # side floor 1
    f.rect([27.96, -8.1], [27.96, 6.29], 0.83, 2.2, 0.95, 5.45, mullions=1)  # side floor 1
    f.rect([27.96, -8.1], [27.96, 6.29], 0.17, 2.2, 6.95, 11.45, mullions=1)  # side floor 2
    f.rect([27.96, -8.1], [27.96, 6.29], 0.5, 2.2, 6.95, 11.45, mullions=1)  # side floor 2
    f.rect([27.96, -8.1], [27.96, 6.29], 0.83, 2.2, 6.95, 11.45, mullions=1)  # side floor 2
    f.rect([27.96, -8.1], [27.96, 6.29], 0.17, 2.2, 12.95, 17.45, mullions=1)  # side floor 3
    f.rect([27.96, -8.1], [27.96, 6.29], 0.5, 2.2, 12.95, 17.45, mullions=1)  # side floor 3
    f.rect([27.96, -8.1], [27.96, 6.29], 0.83, 2.2, 12.95, 17.45, mullions=1)  # side floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.06, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.17, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.28, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.39, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.5, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.61, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.72, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.83, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.94, 2.2, 0.95, 5.45, mullions=1)  # back floor 1
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.06, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.17, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.28, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.39, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.5, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.61, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.72, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.83, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.94, 2.2, 6.95, 11.45, mullions=1)  # back floor 2
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.06, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.17, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.28, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.39, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.5, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.61, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.72, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.83, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([27.96, 6.29], [-37.09, 6.29], 0.94, 2.2, 12.95, 17.45, mullions=1)  # back floor 3
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.17, 2.2, 0.95, 5.45, mullions=1)  # other floor 1
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.5, 2.2, 0.95, 5.45, mullions=1)  # other floor 1
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.83, 2.2, 0.95, 5.45, mullions=1)  # other floor 1
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.17, 2.2, 6.95, 11.45, mullions=1)  # other floor 2
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.5, 2.2, 6.95, 11.45, mullions=1)  # other floor 2
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.83, 2.2, 6.95, 11.45, mullions=1)  # other floor 2
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.17, 2.2, 12.95, 17.45, mullions=1)  # other floor 3
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.5, 2.2, 12.95, 17.45, mullions=1)  # other floor 3
    f.rect([-37.09, 6.29], [-37.09, -8.1], 0.83, 2.2, 12.95, 17.45, mullions=1)  # other floor 3
    f.door([-37.09, -8.1], [27.96, -8.1], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-37.09, -8.1], [27.96, -8.1], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-37.09, 27.96, -8.1, 6.29, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-37.27, 28.14, -8.28, 6.47, 18, mat="trim", h0=17.4)  # cornice band
    f.box("wall", -37.09, 27.96, -8.1, -7.8, 18, 21)  # parapet front
    f.box("wall", -37.09, 27.96, 5.99, 6.29, 18, 21)  # parapet back
    f.box("wall", -37.09, -36.79, -8.1, 6.29, 18, 21)  # parapet side
    f.box("wall", 27.66, 27.96, -8.1, 6.29, 18, 21)  # parapet side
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
             "heightNote": 'Tall plant; Overture h10.5 eave 18 total 21.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Stacks/machinery omitted; footprint identity uncertain.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
