#!/usr/bin/env python3
"""Naval Military Hangar--University Shell House (75001856), Seattle — individual manual sculpt.
Evidence read/seen: S7: simple rectangular enclosure 88x120ft concrete slab, shingle sheathing/roof, clerestory studio-garret; Photo p1 viewed long hangar/shell house gable.
Footprint: Overture 2026-12-16.0 GERS 954dce71-7d1e-4018-8732-80501339c27a, plan 39.6x28.0 m, fill 0.94, azimuth 166.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6 m, total 10 m. Hangar eave 6 ridge 10; Overture h5.8 low.
Gaps: Interior boats excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'954dce71-7d1e-4018-8732-80501339c27a','version':2,
  'outline':[[-122.3001556,47.6479555],[-122.3003092,47.6479279],[-122.3001747,47.6475881],[-122.3000525,47.64761],[-122.2998289,47.6476502],[-122.2999633,47.64799],[-122.3001556,47.6479555]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '75001856', '954dce71-7d1e-4018-8732-80501339c27a', 'Naval Military Hangar--University Shell House'
WALL, ROOF, ACCENT = (0.7, 0.64, 0.54, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6, 10

def build():
    f = Frame(GERS, 166.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.32, 18.28, -12.5, 14.3, 6)  # main mass 36.6x26.8 m
    f.gable_roof(-18.32, 18.28, -12.5, 14.3, 6, 10, axis="x", over=0.35)
    f.walls_rect(-14.66, 14.62, -2.31, 4.12, 9.6, mat="accent", h0=8.2)  # clerestory/glass band
    f.flat_roof(-14.66, 14.62, -2.31, 4.12, 9.72)
    f.door([-18.32, -12.5], [18.28, -12.5], 0.5, w=6, h0=0.0, h1=5, double=False)
    f.steps([-18.32, -12.5], [18.28, -12.5], 0.5, w=7, top=0.5, n=3)
    f.walls_rect(-18.32, 18.28, -12.5, 14.3, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Hangar eave 6 ridge 10; Overture h5.8 low.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Interior boats excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
