#!/usr/bin/env python3
"""Tukwila School (79002544), Tukwila — individual manual sculpt.
Evidence read/seen: S7: 1-story 27x60ft frame school concrete foundation T-plan intersecting gable entry block 10x36ft; Photo p1 viewed gabled schoolhouse. Provisional name matches.
Footprint: Overture 2026-12-16.0 GERS d0cf50b1-89c6-4f20-95fb-ee33d8680d40, plan 18.8x12.2 m, fill 1.0, azimuth 179.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.5 m, total 7.4 m. 1 story; Overture h7.4 eave 4.5 ridge 7.4.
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
 {'gersId':'d0cf50b1-89c6-4f20-95fb-ee33d8680d40','version':1,
  'outline':[[-122.2595273,47.4719035],[-122.2593648,47.4719042],[-122.2593664,47.472074],[-122.2595289,47.4720733],[-122.2595273,47.4719035]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002544', 'd0cf50b1-89c6-4f20-95fb-ee33d8680d40', 'Tukwila School'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.5, 7.4

def build():
    f = Frame(GERS, 179.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.39, 9.39, -6.12, 6.12, 4.5)  # main mass 18.8x12.2 m
    f.gable_roof(-9.39, 9.39, -6.12, 6.12, 4.5, 7.4, axis="x", over=0.35)
    f.walls_rect(-2.25, 2.25, -6.72, -3.62, 4.5)  # front gable projection
    f.gable_roof(-2.25, 2.25, -6.72, -3.62, 4.5, 8, axis="y", over=0.3)
    f.gable_roof(-3.5, 3.5, -8.52, -6.12, 3.6, 5, axis="y", over=0.25)  # porch roof
    f.column(-3.2, -8.22, 0, 3.2, r=0.14)  # porch column
    f.column(0, -8.22, 0, 3.2, r=0.14)  # porch column
    f.column(3.2, -8.22, 0, 3.2, r=0.14)  # porch column
    f.chimney(5.63, 1.22, 3, 8.4, w=0.85)
    f.rect([-9.39, -6.12], [9.39, -6.12], 0.08, 1.5, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-9.39, -6.12], [9.39, -6.12], 0.25, 1.5, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-9.39, -6.12], [9.39, -6.12], 0.75, 1.5, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-9.39, -6.12], [9.39, -6.12], 0.92, 1.5, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([9.39, -6.12], [9.39, 6.12], 0.12, 1.5, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([9.39, -6.12], [9.39, 6.12], 0.38, 1.5, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([9.39, -6.12], [9.39, 6.12], 0.62, 1.5, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([9.39, -6.12], [9.39, 6.12], 0.88, 1.5, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([9.39, 6.12], [-9.39, 6.12], 0.1, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([9.39, 6.12], [-9.39, 6.12], 0.3, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([9.39, 6.12], [-9.39, 6.12], 0.5, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([9.39, 6.12], [-9.39, 6.12], 0.7, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([9.39, 6.12], [-9.39, 6.12], 0.9, 1.5, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([-9.39, 6.12], [-9.39, -6.12], 0.12, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.39, 6.12], [-9.39, -6.12], 0.38, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.39, 6.12], [-9.39, -6.12], 0.62, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-9.39, 6.12], [-9.39, -6.12], 0.88, 1.5, 0.95, 3.95, mullions=1)  # other floor 1
    f.door([-9.39, -6.12], [9.39, -6.12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.39, -6.12], [9.39, -6.12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.39, 9.39, -6.12, 6.12, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h7.4 eave 4.5 ridge 7.4.'}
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
