#!/usr/bin/env python3
"""Colman Automotive Building (13000017), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1915-16 Commercial Style auto building, 107x92ft, concrete/brick/cast iron, 2-story brick piers, monumental 2-story openings, entablature; Photos not digitized in cache (22KB) — text-only.
Footprint: Overture 2026-12-16.0 GERS d65efe38-a45e-468a-ab00-ad23882c2a7a, plan 43.5x32.7 m, fill 0.99, azimuth 0.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11.5 m, total 13.1 m. 2 tall stories; Overture h13.1 adopted eave 11.5 total 13.1.
Gaps: Text-only; cast-iron detail simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d65efe38-a45e-468a-ab00-ad23882c2a7a','version':1,
  'outline':[[-122.326255,47.6147311],[-122.3262523,47.6151054],[-122.3262799,47.6151244],[-122.3266546,47.6151269],[-122.3266843,47.615106],[-122.3266906,47.6147351],[-122.326255,47.6147311]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000017', 'd65efe38-a45e-468a-ab00-ad23882c2a7a', 'Colman Automotive Building'
WALL, ROOF, ACCENT = (0.6, 0.45, 0.36, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11.5, 13.1

def build():
    f = Frame(GERS, 0.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-28.24, 15.21, -16.39, 16.3, 11.5)  # main mass 43.5x32.7 m
    f.flat_roof(-28.24, 15.21, -16.39, 16.3, 11.62)
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.19, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.31, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.44, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.56, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.69, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.81, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.06, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.19, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.31, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.44, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.56, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.69, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.81, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([-28.24, -16.39], [15.21, -16.39], 0.94, 2.4, 6.7, 10.95, mullions=1)  # front floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([15.21, -16.39], [15.21, 16.3], 0.07, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.21, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.36, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.5, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.64, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.79, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, -16.39], [15.21, 16.3], 0.93, 2.4, 6.7, 10.95, mullions=1)  # side floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.07, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.21, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.36, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.5, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.64, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.79, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.93, 2.4, 0.95, 5.2, mullions=1)  # back floor 1
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.07, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.21, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.36, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.5, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.64, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.79, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([15.21, 16.3], [-28.24, 16.3], 0.93, 2.4, 6.7, 10.95, mullions=1)  # back floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.07, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.21, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.36, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.5, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.64, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.79, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.93, 2.4, 0.95, 5.2, mullions=1)  # other floor 1
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.07, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.21, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.36, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.5, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.64, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.79, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.rect([-28.24, 16.3], [-28.24, -16.39], 0.93, 2.4, 6.7, 10.95, mullions=1)  # other floor 2
    f.door([-28.24, -16.39], [15.21, -16.39], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-28.24, -16.39], [15.21, -16.39], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-28.24, 15.21, -16.39, 16.3, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-28.42, 15.39, -16.57, 16.48, 11.5, mat="trim", h0=10.9)  # cornice band
    f.box("wall", -28.24, 15.21, -16.39, -16.09, 11.5, 13.1)  # parapet front
    f.box("wall", -28.24, 15.21, 16, 16.3, 11.5, 13.1)  # parapet back
    f.box("wall", -28.24, -27.94, -16.39, 16.3, 11.5, 13.1)  # parapet side
    f.box("wall", 14.91, 15.21, -16.39, 16.3, 11.5, 13.1)  # parapet side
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
             "heightNote": '2 tall stories; Overture h13.1 adopted eave 11.5 total 13.1.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; cast-iron detail simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
