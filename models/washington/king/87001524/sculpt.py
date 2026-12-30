#!/usr/bin/env python3
"""US Immigration Building (87001524), Seattle — individual manual sculpt.
Evidence read/seen: S7: brick terra-cotta immigration building rectangular red brick cream terra-cotta trim basement; Photo p1 viewed dark brick block storefront fire escapes.
Footprint: Overture 2026-12-16.0 GERS 021ba067-71ab-41c1-b629-38ba5b3c3951, plan 37.4x20.6 m, fill 0.82, azimuth 55.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 17 m, total 19 m. 4+basement; Overture h22.1/floors4 eave 17 total 19.
Gaps: Fire escapes omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'021ba067-71ab-41c1-b629-38ba5b3c3951','version':1,
  'outline':[[-122.3399062,47.6077973],[-122.340027,47.6077468],[-122.3400048,47.6077226],[-122.340144,47.6076644],[-122.3401673,47.6076898],[-122.340305,47.6076322],[-122.3401742,47.6074901],[-122.33976,47.6076632],[-122.3398896,47.6078042],[-122.3399062,47.6077973]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '87001524', '021ba067-71ab-41c1-b629-38ba5b3c3951', 'US Immigration Building'
WALL, ROOF, ACCENT = (0.48, 0.3, 0.25, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 17, 19

def build():
    f = Frame(GERS, 55.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-19.04, 14.84, -13.6, 5.11, 17)  # main mass 33.9x18.7 m
    f.flat_roof(-19.04, 14.84, -13.6, 5.11, 17.12)
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.17, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.28, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.39, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.61, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.72, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.83, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.06, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.17, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.28, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.39, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.5, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.61, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.72, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.83, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.94, 1.8, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.06, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.17, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.28, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.39, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.5, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.61, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.72, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.83, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.94, 1.8, 9.45, 12.2, mullions=1)  # front floor 3
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.06, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.17, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.28, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.39, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.5, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.61, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.72, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.83, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([-19.04, -13.6], [14.84, -13.6], 0.94, 1.8, 13.7, 16.45, mullions=1)  # front floor 4
    f.rect([14.84, -13.6], [14.84, 5.11], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.84, -13.6], [14.84, 5.11], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.84, -13.6], [14.84, 5.11], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.84, -13.6], [14.84, 5.11], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.84, -13.6], [14.84, 5.11], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([14.84, -13.6], [14.84, 5.11], 0.1, 1.8, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([14.84, -13.6], [14.84, 5.11], 0.3, 1.8, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([14.84, -13.6], [14.84, 5.11], 0.5, 1.8, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([14.84, -13.6], [14.84, 5.11], 0.7, 1.8, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([14.84, -13.6], [14.84, 5.11], 0.9, 1.8, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([14.84, -13.6], [14.84, 5.11], 0.1, 1.8, 9.45, 12.2, mullions=1)  # side floor 3
    f.rect([14.84, -13.6], [14.84, 5.11], 0.3, 1.8, 9.45, 12.2, mullions=1)  # side floor 3
    f.rect([14.84, -13.6], [14.84, 5.11], 0.5, 1.8, 9.45, 12.2, mullions=1)  # side floor 3
    f.rect([14.84, -13.6], [14.84, 5.11], 0.7, 1.8, 9.45, 12.2, mullions=1)  # side floor 3
    f.rect([14.84, -13.6], [14.84, 5.11], 0.9, 1.8, 9.45, 12.2, mullions=1)  # side floor 3
    f.rect([14.84, -13.6], [14.84, 5.11], 0.1, 1.8, 13.7, 16.45, mullions=1)  # side floor 4
    f.rect([14.84, -13.6], [14.84, 5.11], 0.3, 1.8, 13.7, 16.45, mullions=1)  # side floor 4
    f.rect([14.84, -13.6], [14.84, 5.11], 0.5, 1.8, 13.7, 16.45, mullions=1)  # side floor 4
    f.rect([14.84, -13.6], [14.84, 5.11], 0.7, 1.8, 13.7, 16.45, mullions=1)  # side floor 4
    f.rect([14.84, -13.6], [14.84, 5.11], 0.9, 1.8, 13.7, 16.45, mullions=1)  # side floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.06, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.19, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.31, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.44, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.56, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.69, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.81, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.94, 1.8, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.06, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.19, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.31, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.44, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.56, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.69, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.81, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.94, 1.8, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.06, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.19, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.31, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.44, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.56, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.69, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.81, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.94, 1.8, 9.45, 12.2, mullions=1)  # back floor 3
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.06, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.19, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.31, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.44, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.56, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.69, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.81, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([14.84, 5.11], [-19.04, 5.11], 0.94, 1.8, 13.7, 16.45, mullions=1)  # back floor 4
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.1, 1.8, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.3, 1.8, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.5, 1.8, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.7, 1.8, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.9, 1.8, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.1, 1.8, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.3, 1.8, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.5, 1.8, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.7, 1.8, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.9, 1.8, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.1, 1.8, 9.45, 12.2, mullions=1)  # other floor 3
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.3, 1.8, 9.45, 12.2, mullions=1)  # other floor 3
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.5, 1.8, 9.45, 12.2, mullions=1)  # other floor 3
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.7, 1.8, 9.45, 12.2, mullions=1)  # other floor 3
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.9, 1.8, 9.45, 12.2, mullions=1)  # other floor 3
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.1, 1.8, 13.7, 16.45, mullions=1)  # other floor 4
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.3, 1.8, 13.7, 16.45, mullions=1)  # other floor 4
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.5, 1.8, 13.7, 16.45, mullions=1)  # other floor 4
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.7, 1.8, 13.7, 16.45, mullions=1)  # other floor 4
    f.rect([-19.04, 5.11], [-19.04, -13.6], 0.9, 1.8, 13.7, 16.45, mullions=1)  # other floor 4
    f.door([-19.04, -13.6], [14.84, -13.6], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-19.04, -13.6], [14.84, -13.6], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-19.04, 14.84, -13.6, 5.11, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-19.22, 15.02, -13.78, 5.29, 17, mat="trim", h0=16.4)  # cornice band
    f.box("wall", -19.04, 14.84, -13.6, -13.3, 17, 19)  # parapet front
    f.box("wall", -19.04, 14.84, 4.81, 5.11, 17, 19)  # parapet back
    f.box("wall", -19.04, -18.74, -13.6, 5.11, 17, 19)  # parapet side
    f.box("wall", 14.54, 14.84, -13.6, 5.11, 17, 19)  # parapet side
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
             "heightNote": '4+basement; Overture h22.1/floors4 eave 17 total 19.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Fire escapes omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
