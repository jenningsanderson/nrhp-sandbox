#!/usr/bin/env python3
"""Ford Motor Company Assembly Plant (13000823), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1932 Ford assembly plant, concrete/brick industrial, assembly-line plant; Photos not digitized — text-only. Footprint small fragment dist 56m.
Footprint: Overture 2026-12-16.0 GERS b7720e26-9f8f-4587-abf1-d9d5a7d97b8c, plan 23.1x12.3 m, fill 0.78, azimuth 177.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 11 m. 2 industrial stories eave 10 total 11 assumed.
Gaps: Text-only; footprint fragment fit low; sawtooth/industrial sash simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b7720e26-9f8f-4587-abf1-d9d5a7d97b8c','version':1,
  'outline':[[-122.342379,47.5603822],[-122.3424816,47.5603818],[-122.3424829,47.5602008],[-122.3424715,47.5602007],[-122.3424735,47.5601756],[-122.3424557,47.5601779],[-122.3424094,47.5601789],[-122.3423696,47.5601763],[-122.3423669,47.5601998],[-122.3423186,47.5601994],[-122.342379,47.5603822]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000823', 'b7720e26-9f8f-4587-abf1-d9d5a7d97b8c', 'Ford Motor Company Assembly Plant'
WALL, ROOF, ACCENT = (0.68, 0.6, 0.52, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 11

def build():
    f = Frame(GERS, 177.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-30, 30, -15, 15, 10)  # main mass 60.0x30.0 m
    f.flat_roof(-30, 30, -15, 15, 10.12)
    f.cylinder(24, 9, 0, 22, 1.6, seg=14)  # stack/silo
    f.rect([-30, -15], [30, -15], 0.04, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.12, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.29, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.38, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.46, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.54, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.62, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.71, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.88, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.96, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-30, -15], [30, -15], 0.04, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.12, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.21, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.29, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.38, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.46, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.54, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.62, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.71, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.79, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.88, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-30, -15], [30, -15], 0.96, 2.6, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([30, -15], [30, 15], 0.08, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([30, -15], [30, 15], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([30, -15], [30, 15], 0.42, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([30, -15], [30, 15], 0.58, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([30, -15], [30, 15], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([30, -15], [30, 15], 0.92, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([30, -15], [30, 15], 0.08, 2.6, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([30, -15], [30, 15], 0.25, 2.6, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([30, -15], [30, 15], 0.42, 2.6, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([30, -15], [30, 15], 0.58, 2.6, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([30, -15], [30, 15], 0.75, 2.6, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([30, -15], [30, 15], 0.92, 2.6, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([30, 15], [-30, 15], 0.05, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.14, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.23, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.32, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.41, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.5, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.59, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.68, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.77, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.86, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.95, 2.6, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([30, 15], [-30, 15], 0.05, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.14, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.23, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.32, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.41, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.5, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.59, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.68, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.77, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.86, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([30, 15], [-30, 15], 0.95, 2.6, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([-30, 15], [-30, -15], 0.08, 2.6, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-30, 15], [-30, -15], 0.25, 2.6, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-30, 15], [-30, -15], 0.42, 2.6, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-30, 15], [-30, -15], 0.58, 2.6, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-30, 15], [-30, -15], 0.75, 2.6, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-30, 15], [-30, -15], 0.92, 2.6, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-30, 15], [-30, -15], 0.08, 2.6, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-30, 15], [-30, -15], 0.25, 2.6, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-30, 15], [-30, -15], 0.42, 2.6, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-30, 15], [-30, -15], 0.58, 2.6, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-30, 15], [-30, -15], 0.75, 2.6, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-30, 15], [-30, -15], 0.92, 2.6, 5.95, 9.45, mullions=1)  # other floor 2
    f.door([-30, -15], [30, -15], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-30, -15], [30, -15], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-30, 30, -15, 15, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -30, 30, -15, -14.7, 10, 11)  # parapet front
    f.box("wall", -30, 30, 14.7, 15, 10, 11)  # parapet back
    f.box("wall", -30, -29.7, -15, 15, 10, 11)  # parapet side
    f.box("wall", 29.7, 30, -15, 15, 10, 11)  # parapet side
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
             "heightNote": '2 industrial stories eave 10 total 11 assumed.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint fragment fit low; sawtooth/industrial sash simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
