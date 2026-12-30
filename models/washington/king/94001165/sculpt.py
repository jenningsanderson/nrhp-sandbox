#!/usr/bin/env python3
"""Mukai Cold Process Fruit Barrelling Plant (94001165), Vashon — individual manual sculpt.
Evidence read/seen: S7: fruit barrelling plant drop-siding weatherboard, brick office, Colonial Revival house excluded; Photo p1 viewed: long low plant, loading porch canopy, sign band.
Footprint: Overture 2026-12-16.0 GERS eae934e0-eb2b-4198-a738-677b7cc30217, plan 37.0x23.6 m, fill 0.9, azimuth 1.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.6 m, total 6.5 m. 1 story; Overture h5.4 eave 4.6 ridge 6.5.
Gaps: House/office excluded; sign omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'eae934e0-eb2b-4198-a738-677b7cc30217','version':1,
  'outline':[[-122.4719758,47.4436709],[-122.4719761,47.4436206],[-122.4721025,47.4436209],[-122.472104,47.4433408],[-122.471799,47.4433401],[-122.4717973,47.4436705],[-122.4719758,47.4436709]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '94001165', 'eae934e0-eb2b-4198-a738-677b7cc30217', 'Mukai Cold Process Fruit Barrelling Plant'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.6, 6.5

def build():
    f = Frame(GERS, 1.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-22.7, 14.26, -12.56, 10.99, 4.6)  # main mass 37.0x23.5 m
    f.gable_roof(-22.7, 14.26, -12.56, 10.99, 4.6, 6.5, axis="x", over=0.35)
    f.box("roof", -20.22, 11.78, -16.06, -12.56, 4, 4.25)  # canopy/marquee
    f.shed_roof(-20.22, 11.78, -16.06, -12.56, 3.5, 4, low_side="y0", over=0.25)  # porch roof
    f.column(-19.92, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(-15.43, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(-10.95, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(-6.46, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(-1.98, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(2.51, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(6.99, -15.76, 0, 3.6, r=0.14)  # porch column
    f.column(11.48, -15.76, 0, 3.6, r=0.14)  # porch column
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.05, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.15, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.35, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.45, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.55, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.65, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.85, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-22.7, -12.56], [14.26, -12.56], 0.95, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([14.26, -12.56], [14.26, 10.99], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.26, -12.56], [14.26, 10.99], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.26, -12.56], [14.26, 10.99], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.26, -12.56], [14.26, 10.99], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.26, -12.56], [14.26, 10.99], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.06, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.17, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.28, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.39, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.5, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.61, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.72, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.83, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([14.26, 10.99], [-22.7, 10.99], 0.94, 1.8, 0.95, 4.05, mullions=1)  # back floor 1
    f.rect([-22.7, 10.99], [-22.7, -12.56], 0.1, 1.8, 0.95, 4.05, mullions=1)  # other floor 1
    f.rect([-22.7, 10.99], [-22.7, -12.56], 0.3, 1.8, 0.95, 4.05, mullions=1)  # other floor 1
    f.rect([-22.7, 10.99], [-22.7, -12.56], 0.5, 1.8, 0.95, 4.05, mullions=1)  # other floor 1
    f.rect([-22.7, 10.99], [-22.7, -12.56], 0.7, 1.8, 0.95, 4.05, mullions=1)  # other floor 1
    f.rect([-22.7, 10.99], [-22.7, -12.56], 0.9, 1.8, 0.95, 4.05, mullions=1)  # other floor 1
    f.door([-22.7, -12.56], [14.26, -12.56], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-22.7, -12.56], [14.26, -12.56], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-22.7, 14.26, -12.56, 10.99, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('wood')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story; Overture h5.4 eave 4.6 ridge 6.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'House/office excluded; sign omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
