#!/usr/bin/env python3
"""Seattle Public Library (82004252), Seattle — individual manual sculpt.
Evidence read/seen: S7: Carnegie Fremont smooth stucco 1 story street level, red brick sills/band, open gable; Photo p1 viewed Craftsman gable library chimney. Provisional dist 88m name matches.
Footprint: Overture 2026-12-16.0 GERS e7ea024d-eae6-4a66-b176-bccc0ede078e, plan 24.9x19.7 m, fill 0.8, azimuth 98.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5.5 m, total 9 m. 1+basement; Overture h7.7 eave 5.5 ridge 9.
Gaps: Provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'e7ea024d-eae6-4a66-b176-bccc0ede078e','version':4,
  'outline':[[-122.3484292,47.6501517],[-122.348465,47.6501571],[-122.3484822,47.6501055],[-122.3485827,47.6501208],[-122.3486204,47.6500078],[-122.3483075,47.6499604],[-122.3482742,47.6500601],[-122.3482692,47.6500751],[-122.3482884,47.650078],[-122.3482717,47.6501278],[-122.3484292,47.6501517]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004252', 'e7ea024d-eae6-4a66-b176-bccc0ede078e', 'Seattle Public Library'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 5.5, 9

def build():
    f = Frame(GERS, 98.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.85, 8.47, -11.5, 6.17, 5.5)  # main mass 22.3x17.7 m
    f.gable_roof(-13.85, 8.47, -11.5, 6.17, 5.5, 9, axis="x", over=0.35)
    f.gable_roof(-6.69, 1.31, -14.1, -11.5, 4.8, 6.2, axis="y", over=0.25)  # porch roof
    f.column(-6.39, -13.8, 0, 4.4, r=0.14)  # porch column
    f.column(-2.69, -13.8, 0, 4.4, r=0.14)  # porch column
    f.column(1.01, -13.8, 0, 4.4, r=0.14)  # porch column
    f.chimney(-9.39, -0.9, 4, 10, w=0.85)
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.07, 1.6, 0.95, 2.2, mullions=1)  # front floor 1
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.21, 1.6, 0.95, 2.2, mullions=1)  # front floor 1
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.36, 1.6, 0.95, 2.2, mullions=1)  # front floor 1
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.64, 1.6, 0.95, 2.2, mullions=1)  # front floor 1
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.79, 1.6, 0.95, 2.2, mullions=1)  # front floor 1
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.93, 1.6, 0.95, 2.2, mullions=1)  # front floor 1
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.07, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.21, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.36, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.5, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.64, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.79, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([-13.85, -11.5], [8.47, -11.5], 0.93, 1.6, 3.7, 4.95, mullions=1)  # front floor 2
    f.rect([8.47, -11.5], [8.47, 6.17], 0.1, 1.6, 0.95, 2.2, mullions=1)  # side floor 1
    f.rect([8.47, -11.5], [8.47, 6.17], 0.3, 1.6, 0.95, 2.2, mullions=1)  # side floor 1
    f.rect([8.47, -11.5], [8.47, 6.17], 0.5, 1.6, 0.95, 2.2, mullions=1)  # side floor 1
    f.rect([8.47, -11.5], [8.47, 6.17], 0.7, 1.6, 0.95, 2.2, mullions=1)  # side floor 1
    f.rect([8.47, -11.5], [8.47, 6.17], 0.9, 1.6, 0.95, 2.2, mullions=1)  # side floor 1
    f.rect([8.47, -11.5], [8.47, 6.17], 0.1, 1.6, 3.7, 4.95, mullions=1)  # side floor 2
    f.rect([8.47, -11.5], [8.47, 6.17], 0.3, 1.6, 3.7, 4.95, mullions=1)  # side floor 2
    f.rect([8.47, -11.5], [8.47, 6.17], 0.5, 1.6, 3.7, 4.95, mullions=1)  # side floor 2
    f.rect([8.47, -11.5], [8.47, 6.17], 0.7, 1.6, 3.7, 4.95, mullions=1)  # side floor 2
    f.rect([8.47, -11.5], [8.47, 6.17], 0.9, 1.6, 3.7, 4.95, mullions=1)  # side floor 2
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.08, 1.6, 0.95, 2.2, mullions=1)  # back floor 1
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.25, 1.6, 0.95, 2.2, mullions=1)  # back floor 1
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.42, 1.6, 0.95, 2.2, mullions=1)  # back floor 1
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.58, 1.6, 0.95, 2.2, mullions=1)  # back floor 1
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.75, 1.6, 0.95, 2.2, mullions=1)  # back floor 1
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.92, 1.6, 0.95, 2.2, mullions=1)  # back floor 1
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.08, 1.6, 3.7, 4.95, mullions=1)  # back floor 2
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.25, 1.6, 3.7, 4.95, mullions=1)  # back floor 2
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.42, 1.6, 3.7, 4.95, mullions=1)  # back floor 2
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.58, 1.6, 3.7, 4.95, mullions=1)  # back floor 2
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.75, 1.6, 3.7, 4.95, mullions=1)  # back floor 2
    f.rect([8.47, 6.17], [-13.85, 6.17], 0.92, 1.6, 3.7, 4.95, mullions=1)  # back floor 2
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.1, 1.6, 0.95, 2.2, mullions=1)  # other floor 1
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.3, 1.6, 0.95, 2.2, mullions=1)  # other floor 1
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.5, 1.6, 0.95, 2.2, mullions=1)  # other floor 1
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.7, 1.6, 0.95, 2.2, mullions=1)  # other floor 1
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.9, 1.6, 0.95, 2.2, mullions=1)  # other floor 1
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.1, 1.6, 3.7, 4.95, mullions=1)  # other floor 2
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.3, 1.6, 3.7, 4.95, mullions=1)  # other floor 2
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.5, 1.6, 3.7, 4.95, mullions=1)  # other floor 2
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.7, 1.6, 3.7, 4.95, mullions=1)  # other floor 2
    f.rect([-13.85, 6.17], [-13.85, -11.5], 0.9, 1.6, 3.7, 4.95, mullions=1)  # other floor 2
    f.door([-13.85, -11.5], [8.47, -11.5], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.85, -11.5], [8.47, -11.5], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.85, 8.47, -11.5, 6.17, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1+basement; Overture h7.7 eave 5.5 ridge 9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
