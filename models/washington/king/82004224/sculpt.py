#!/usr/bin/env python3
"""Masonic Lodge Building (82004224), Kirkland — individual manual sculpt.
Evidence read/seen: S7: 2-story rectangular brick flat roof, brick piers+cast-iron columns street level, tall windows raised brick panels, corbeling, curved decorative parapet/frieze angled corner; Photo p1 viewed.
Footprint: Overture 2026-12-16.0 GERS eff2b00c-020f-45db-9c9c-743ae75618d0, plan 27.8x22.4 m, fill 0.72, azimuth 77.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 10.5 m. 2 tall stories; Overture h10 eave 9 total 10.5.
Gaps: Angled corner squared."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'eff2b00c-020f-45db-9c9c-743ae75618d0','version':1,
  'outline':[[-122.2091182,47.6804862],[-122.2091229,47.6806509],[-122.2094566,47.6806426],[-122.2094492,47.6804904],[-122.209433,47.6804822],[-122.2091182,47.6804862]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004224', 'eff2b00c-020f-45db-9c9c-743ae75618d0', 'Masonic Lodge Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 10.5

def build():
    f = Frame(GERS, 77.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.1, 14.46, -8.49, 10.55, 9)  # main mass 23.6x19.0 m
    f.flat_roof(-9.1, 14.46, -8.49, 10.55, 9.12)
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.07, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.21, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.36, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.5, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.64, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.79, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.93, 2.42, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.07, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.21, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.36, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.5, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.64, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.79, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-9.1, -8.49], [14.46, -8.49], 0.93, 1.5, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([14.46, -8.49], [14.46, 10.55], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.46, -8.49], [14.46, 10.55], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.46, -8.49], [14.46, 10.55], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.46, -8.49], [14.46, 10.55], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.46, -8.49], [14.46, 10.55], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.46, -8.49], [14.46, 10.55], 0.1, 1.5, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([14.46, -8.49], [14.46, 10.55], 0.3, 1.5, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([14.46, -8.49], [14.46, 10.55], 0.5, 1.5, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([14.46, -8.49], [14.46, 10.55], 0.7, 1.5, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([14.46, -8.49], [14.46, 10.55], 0.9, 1.5, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.08, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.25, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.42, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.58, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.75, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.92, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.08, 1.5, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.25, 1.5, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.42, 1.5, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.58, 1.5, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.75, 1.5, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([14.46, 10.55], [-9.1, 10.55], 0.92, 1.5, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.1, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.3, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.5, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.7, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.9, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.1, 1.5, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.3, 1.5, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.5, 1.5, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.7, 1.5, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-9.1, 10.55], [-9.1, -8.49], 0.9, 1.5, 5.45, 8.45, mullions=1)  # other floor 2
    f.door([-9.1, -8.49], [14.46, -8.49], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.1, -8.49], [14.46, -8.49], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.1, 14.46, -8.49, 10.55, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-9.28, 14.64, -8.67, 10.73, 9, mat="trim", h0=8.4)  # cornice band
    f.box("wall", -9.1, 14.46, -8.49, -8.19, 9, 10.5)  # parapet front
    f.box("wall", -9.1, 14.46, 10.25, 10.55, 9, 10.5)  # parapet back
    f.box("wall", -9.1, -8.8, -8.49, 10.55, 9, 10.5)  # parapet side
    f.box("wall", 14.16, 14.46, -8.49, 10.55, 9, 10.5)  # parapet side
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
             "heightNote": '2 tall stories; Overture h10 eave 9 total 10.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Angled corner squared.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
