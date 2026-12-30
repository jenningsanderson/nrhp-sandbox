#!/usr/bin/env python3
"""Colvos Store (00000970), Vashon — individual manual sculpt.
Evidence read/seen: S7: 1923 commercial vernacular store, weatherboard, rectangular 30x45ft, front gable, small porch north; Photo p1 viewed: low gabled white store in field.
Footprint: Overture 2026-12-16.0 GERS 4aa0d798-194e-4fb6-8438-4e4521cf8805, plan 17.7x12.6 m, fill 0.84, azimuth 94.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.8 m, total 6.8 m. 1 story+attic; Overture h8.0, eave 3.8 ridge 6.8.
Gaps: Match provisional/dist 72m in index, name matches; interior/storefront inferred."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'4aa0d798-194e-4fb6-8438-4e4521cf8805','version':1,
  'outline':[[-122.4928745,47.4645669],[-122.4928738,47.4644595],[-122.4926519,47.4644602],[-122.4926526,47.4645529],[-122.4927535,47.4645526],[-122.492759,47.4645672],[-122.4928745,47.4645669]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '00000970', '4aa0d798-194e-4fb6-8438-4e4521cf8805', 'Colvos Store'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.4, 0.38, 0.35, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 3.8, 6.8

def build():
    f = Frame(GERS, 94.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-4.61, 4.49, -8.65, 5.05, 3.8)  # main mass 9.1x13.7 m
    f.gable_roof(-4.61, 4.49, -8.65, 5.05, 3.8, 6.8, axis="y", over=0.35)
    f.shed_roof(-3.06, 2.94, -10.45, -8.65, 2.5, 3, low_side="y0", over=0.25)  # porch roof
    f.column(-2.76, -10.15, 0, 2.6, r=0.14)  # porch column
    f.column(-0.96, -10.15, 0, 2.6, r=0.14)  # porch column
    f.column(0.84, -10.15, 0, 2.6, r=0.14)  # porch column
    f.column(2.64, -10.15, 0, 2.6, r=0.14)  # porch column
    f.chimney(1.76, 1.63, 2.3, 7.4, w=0.85)
    f.rect([-4.61, -8.65], [4.49, -8.65], 0.17, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-4.61, -8.65], [4.49, -8.65], 0.83, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([4.49, -8.65], [4.49, 5.05], 0.12, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.49, -8.65], [4.49, 5.05], 0.38, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.49, -8.65], [4.49, 5.05], 0.62, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.49, -8.65], [4.49, 5.05], 0.88, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.49, 5.05], [-4.61, 5.05], 0.25, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([4.49, 5.05], [-4.61, 5.05], 0.75, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([-4.61, 5.05], [-4.61, -8.65], 0.12, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-4.61, 5.05], [-4.61, -8.65], 0.38, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-4.61, 5.05], [-4.61, -8.65], 0.62, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-4.61, 5.05], [-4.61, -8.65], 0.88, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.door([-4.61, -8.65], [4.49, -8.65], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-4.61, -8.65], [4.49, -8.65], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-4.61, 4.49, -8.65, 5.05, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story+attic; Overture h8.0, eave 3.8 ridge 6.8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional/dist 72m in index, name matches; interior/storefront inferred.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
