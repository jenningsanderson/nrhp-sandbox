#!/usr/bin/env python3
"""Hull Building (83003340), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1889 60x70ft 3-story red brick, stone foundation, sandstone trim, detailed spandrels; Photo p1 viewed: 4-level corner block, arched top windows, storefront.
Footprint: Overture 2026-12-16.0 GERS 0865d4b5-6760-4ac0-91f2-22b86c399792, plan 21.7x18.1 m, fill 0.98, azimuth 40.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 15 m, total 17 m. 3+basement; Overture h19.2/floors4 eave 15 total 17.
Gaps: Basement/areaway omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0865d4b5-6760-4ac0-91f2-22b86c399792','version':1,
  'outline':[[-122.3480288,47.6141193],[-122.3482083,47.6142248],[-122.3483957,47.6140805],[-122.3482182,47.6139718],[-122.3480288,47.6141193]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003340', '0865d4b5-6760-4ac0-91f2-22b86c399792', 'Hull Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 15, 17

def build():
    f = Frame(GERS, 40.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.93, 10.75, -9.01, 9.07, 15)  # main mass 21.7x18.1 m
    f.flat_roof(-10.93, 10.75, -9.01, 9.07, 15.12)
    f.rect([-10.93, -9.01], [10.75, -9.01], 0.08, 2.6, 0.35, 3.35, mullions=2)  # storefront front
    f.rect([-10.93, -9.01], [10.75, -9.01], 0.25, 2.6, 0.35, 3.35, mullions=2)  # storefront front
    f.rect([-10.93, -9.01], [10.75, -9.01], 0.42, 2.6, 0.35, 3.35, mullions=2)  # storefront front
    f.rect([-10.93, -9.01], [10.75, -9.01], 0.58, 2.6, 0.35, 3.35, mullions=2)  # storefront front
    f.rect([-10.93, -9.01], [10.75, -9.01], 0.75, 2.6, 0.35, 3.35, mullions=2)  # storefront front
    f.rect([-10.93, -9.01], [10.75, -9.01], 0.92, 2.6, 0.35, 3.35, mullions=2)  # storefront front
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.08, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.25, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.42, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.58, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.75, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.92, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.08, 1.1, 8.45, 10.7)  # front floor 3
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.25, 1.1, 8.45, 10.7)  # front floor 3
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.42, 1.1, 8.45, 10.7)  # front floor 3
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.58, 1.1, 8.45, 10.7)  # front floor 3
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.75, 1.1, 8.45, 10.7)  # front floor 3
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.92, 1.1, 8.45, 10.7)  # front floor 3
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.08, 1.1, 12.2, 14.45)  # front floor 4
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.25, 1.1, 12.2, 14.45)  # front floor 4
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.42, 1.1, 12.2, 14.45)  # front floor 4
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.58, 1.1, 12.2, 14.45)  # front floor 4
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.75, 1.1, 12.2, 14.45)  # front floor 4
    f.arch([-10.93, -9.01], [10.75, -9.01], 0.92, 1.1, 12.2, 14.45)  # front floor 4
    f.rect([10.75, -9.01], [10.75, 9.07], 0.08, 2.6, 0.35, 3.35, mullions=2)  # storefront side
    f.rect([10.75, -9.01], [10.75, 9.07], 0.25, 2.6, 0.35, 3.35, mullions=2)  # storefront side
    f.rect([10.75, -9.01], [10.75, 9.07], 0.42, 2.6, 0.35, 3.35, mullions=2)  # storefront side
    f.rect([10.75, -9.01], [10.75, 9.07], 0.58, 2.6, 0.35, 3.35, mullions=2)  # storefront side
    f.rect([10.75, -9.01], [10.75, 9.07], 0.75, 2.6, 0.35, 3.35, mullions=2)  # storefront side
    f.rect([10.75, -9.01], [10.75, 9.07], 0.92, 2.6, 0.35, 3.35, mullions=2)  # storefront side
    f.arch([10.75, -9.01], [10.75, 9.07], 0.08, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([10.75, -9.01], [10.75, 9.07], 0.25, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([10.75, -9.01], [10.75, 9.07], 0.42, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([10.75, -9.01], [10.75, 9.07], 0.58, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([10.75, -9.01], [10.75, 9.07], 0.75, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([10.75, -9.01], [10.75, 9.07], 0.92, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([10.75, -9.01], [10.75, 9.07], 0.08, 1.1, 8.45, 10.7)  # side floor 3
    f.arch([10.75, -9.01], [10.75, 9.07], 0.25, 1.1, 8.45, 10.7)  # side floor 3
    f.arch([10.75, -9.01], [10.75, 9.07], 0.42, 1.1, 8.45, 10.7)  # side floor 3
    f.arch([10.75, -9.01], [10.75, 9.07], 0.58, 1.1, 8.45, 10.7)  # side floor 3
    f.arch([10.75, -9.01], [10.75, 9.07], 0.75, 1.1, 8.45, 10.7)  # side floor 3
    f.arch([10.75, -9.01], [10.75, 9.07], 0.92, 1.1, 8.45, 10.7)  # side floor 3
    f.arch([10.75, -9.01], [10.75, 9.07], 0.08, 1.1, 12.2, 14.45)  # side floor 4
    f.arch([10.75, -9.01], [10.75, 9.07], 0.25, 1.1, 12.2, 14.45)  # side floor 4
    f.arch([10.75, -9.01], [10.75, 9.07], 0.42, 1.1, 12.2, 14.45)  # side floor 4
    f.arch([10.75, -9.01], [10.75, 9.07], 0.58, 1.1, 12.2, 14.45)  # side floor 4
    f.arch([10.75, -9.01], [10.75, 9.07], 0.75, 1.1, 12.2, 14.45)  # side floor 4
    f.arch([10.75, -9.01], [10.75, 9.07], 0.92, 1.1, 12.2, 14.45)  # side floor 4
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.1, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.3, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.5, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.7, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.9, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.1, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.3, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.5, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.7, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.9, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.1, 1.1, 8.45, 10.7)  # back floor 3
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.3, 1.1, 8.45, 10.7)  # back floor 3
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.5, 1.1, 8.45, 10.7)  # back floor 3
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.7, 1.1, 8.45, 10.7)  # back floor 3
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.9, 1.1, 8.45, 10.7)  # back floor 3
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.1, 1.1, 12.2, 14.45)  # back floor 4
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.3, 1.1, 12.2, 14.45)  # back floor 4
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.5, 1.1, 12.2, 14.45)  # back floor 4
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.7, 1.1, 12.2, 14.45)  # back floor 4
    f.arch([10.75, 9.07], [-10.93, 9.07], 0.9, 1.1, 12.2, 14.45)  # back floor 4
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.08, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.25, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.42, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.58, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.75, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.92, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.08, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.25, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.42, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.58, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.75, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.92, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.08, 1.1, 8.45, 10.7)  # other floor 3
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.25, 1.1, 8.45, 10.7)  # other floor 3
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.42, 1.1, 8.45, 10.7)  # other floor 3
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.58, 1.1, 8.45, 10.7)  # other floor 3
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.75, 1.1, 8.45, 10.7)  # other floor 3
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.92, 1.1, 8.45, 10.7)  # other floor 3
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.08, 1.1, 12.2, 14.45)  # other floor 4
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.25, 1.1, 12.2, 14.45)  # other floor 4
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.42, 1.1, 12.2, 14.45)  # other floor 4
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.58, 1.1, 12.2, 14.45)  # other floor 4
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.75, 1.1, 12.2, 14.45)  # other floor 4
    f.arch([-10.93, 9.07], [-10.93, -9.01], 0.92, 1.1, 12.2, 14.45)  # other floor 4
    f.door([-10.93, -9.01], [10.75, -9.01], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.93, -9.01], [10.75, -9.01], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.93, 10.75, -9.01, 9.07, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-11.11, 10.93, -9.19, 9.25, 15, mat="trim", h0=14.3)  # cornice band
    f.box("wall", -10.93, 10.75, -9.01, -8.71, 15, 17)  # parapet front
    f.box("wall", -10.93, 10.75, 8.77, 9.07, 15, 17)  # parapet back
    f.box("wall", -10.93, -10.63, -9.01, 9.07, 15, 17)  # parapet side
    f.box("wall", 10.45, 10.75, -9.01, 9.07, 15, 17)  # parapet side
    f.walls_rect(-11.03, 10.85, -9.11, 9.17, 4.38, mat="trim", h0=4.2)  # belt course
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
             "heightNote": '3+basement; Overture h19.2/floors4 eave 15 total 17.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Basement/areaway omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
