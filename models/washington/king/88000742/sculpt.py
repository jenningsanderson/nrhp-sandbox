#!/usr/bin/env python3
"""Lakeview School (88000742), Mercer Island — individual manual sculpt.
Evidence read/seen: S7: 1-story T-plan weatherboard school, hipped roof boxed eaves, teacher cottage rear excluded; Photo p1 viewed: columned entry porch, big classroom windows.
Footprint: Overture 2026-12-16.0 GERS 18fc67c8-6cba-4fce-ab57-e4adfce46b3d, plan 24.3x16.7 m, fill 0.69, azimuth 4.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4 m, total 6.5 m. 1 story; Overture h4.2 eave 4 ridge 6.5.
Gaps: Cottage excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'18fc67c8-6cba-4fce-ab57-e4adfce46b3d','version':2,
  'outline':[[-122.2222515,47.5416905],[-122.2222525,47.5419041],[-122.2223742,47.5419039],[-122.2223739,47.5418235],[-122.2224587,47.5418234],[-122.2224584,47.5417319],[-122.2223768,47.5417321],[-122.2223766,47.5416903],[-122.2222515,47.5416905]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '88000742', '18fc67c8-6cba-4fce-ab57-e4adfce46b3d', 'Lakeview School'
WALL, ROOF, ACCENT = (0.6, 0.52, 0.44, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4, 6.5

def build():
    f = Frame(GERS, 4.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.71, 11.5, -8, 5.91, 4)  # main mass 20.2x13.9 m
    f.hip_roof(-8.71, 11.5, -8, 5.91, 4, 6.5, 4.45, over=0.35)
    f.gable_roof(-7.66, 0.34, -10.6, -8, 4.2, 5.6, axis="y", over=0.25)  # porch roof
    f.column(-7.36, -10.3, 0, 3.8, r=0.14)  # porch column
    f.column(-4.89, -10.3, 0, 3.8, r=0.14)  # porch column
    f.column(-2.43, -10.3, 0, 3.8, r=0.14)  # porch column
    f.column(0.04, -10.3, 0, 3.8, r=0.14)  # porch column
    f.chimney(7.46, 0.34, 2.5, 7.2, w=0.85)
    f.rect([-8.71, -8], [11.5, -8], 0.07, 1.9, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-8.71, -8], [11.5, -8], 0.21, 1.9, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-8.71, -8], [11.5, -8], 0.36, 1.9, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-8.71, -8], [11.5, -8], 0.64, 1.9, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-8.71, -8], [11.5, -8], 0.79, 1.9, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-8.71, -8], [11.5, -8], 0.93, 1.9, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([11.5, -8], [11.5, 5.91], 0.12, 1.9, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([11.5, -8], [11.5, 5.91], 0.38, 1.9, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([11.5, -8], [11.5, 5.91], 0.62, 1.9, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([11.5, -8], [11.5, 5.91], 0.88, 1.9, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([11.5, 5.91], [-8.71, 5.91], 0.08, 1.9, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.5, 5.91], [-8.71, 5.91], 0.25, 1.9, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.5, 5.91], [-8.71, 5.91], 0.42, 1.9, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.5, 5.91], [-8.71, 5.91], 0.58, 1.9, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.5, 5.91], [-8.71, 5.91], 0.75, 1.9, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.5, 5.91], [-8.71, 5.91], 0.92, 1.9, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([-8.71, 5.91], [-8.71, -8], 0.12, 1.9, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-8.71, 5.91], [-8.71, -8], 0.38, 1.9, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-8.71, 5.91], [-8.71, -8], 0.62, 1.9, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-8.71, 5.91], [-8.71, -8], 0.88, 1.9, 0.95, 3.45, mullions=1)  # other floor 1
    f.door([-8.71, -8], [11.5, -8], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.71, -8], [11.5, -8], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.71, 11.5, -8, 5.91, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h4.2 eave 4 ridge 6.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Cottage excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
