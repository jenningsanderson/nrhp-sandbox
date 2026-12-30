#!/usr/bin/env python3
"""Pacific Coast Company House No. 75 (79002534), Renton — individual manual sculpt.
Evidence read/seen: S7: Pioneer Style 1-story wood-frame box house, front/back porches full length open posts/railing; Photo p1 viewed. Match provisional dist 237m.
Footprint: Overture 2026-12-16.0 GERS a02c9662-0f2c-4f1d-af7e-bf82e3d53824, plan 23.0x17.9 m, fill 0.52, azimuth 135.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.4 m, total 5.8 m. 1 story eave 3.4 ridge 5.8; Overture h5.9.
Gaps: Provisional match fit low."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'a02c9662-0f2c-4f1d-af7e-bf82e3d53824','version':2,
  'outline':[[-122.1552242,47.5361876],[-122.1553844,47.5361622],[-122.1553409,47.5360369],[-122.1552875,47.5360454],[-122.1552756,47.536011],[-122.155207,47.5360219],[-122.1552111,47.5360339],[-122.1551171,47.5360488],[-122.155126,47.5360745],[-122.1551819,47.5360657],[-122.1552242,47.5361876]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002534', 'a02c9662-0f2c-4f1d-af7e-bf82e3d53824', 'Pacific Coast Company House No. 75'
WALL, ROOF, ACCENT = (0.8, 0.74, 0.64, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 3.4, 5.8

def build():
    f = Frame(GERS, 135.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.99, 4.61, -5.61, 7.33, 3.4)  # main mass 16.6x12.9 m
    f.gable_roof(-11.99, 4.61, -5.61, 7.33, 3.4, 5.8, axis="x", over=0.35)
    f.shed_roof(-10.69, 3.31, -7.61, -5.61, 2.5, 3, low_side="y0", over=0.25)  # porch roof
    f.column(-10.39, -7.31, 0, 2.6, r=0.14)  # porch column
    f.column(-7.04, -7.31, 0, 2.6, r=0.14)  # porch column
    f.column(-3.69, -7.31, 0, 2.6, r=0.14)  # porch column
    f.column(-0.34, -7.31, 0, 2.6, r=0.14)  # porch column
    f.column(3.01, -7.31, 0, 2.6, r=0.14)  # porch column
    f.shed_roof(-10.69, 3.31, 7.33, 9.33, 2.5, 3, low_side="y0", over=0.25)  # porch roof
    f.column(-10.39, 9.03, 0, 2.6, r=0.14)  # porch column
    f.column(-7.04, 9.03, 0, 2.6, r=0.14)  # porch column
    f.column(-3.69, 9.03, 0, 2.6, r=0.14)  # porch column
    f.column(-0.34, 9.03, 0, 2.6, r=0.14)  # porch column
    f.column(3.01, 9.03, 0, 2.6, r=0.14)  # porch column
    f.chimney(-0.37, 2.15, 1.9, 6.6, w=0.85)
    f.rect([-11.99, -5.61], [4.61, -5.61], 0.12, 1.1, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-11.99, -5.61], [4.61, -5.61], 0.88, 1.1, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([4.61, -5.61], [4.61, 7.33], 0.17, 1.1, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([4.61, -5.61], [4.61, 7.33], 0.5, 1.1, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([4.61, -5.61], [4.61, 7.33], 0.83, 1.1, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([4.61, 7.33], [-11.99, 7.33], 0.17, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([4.61, 7.33], [-11.99, 7.33], 0.5, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([4.61, 7.33], [-11.99, 7.33], 0.83, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([-11.99, 7.33], [-11.99, -5.61], 0.17, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-11.99, 7.33], [-11.99, -5.61], 0.5, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-11.99, 7.33], [-11.99, -5.61], 0.83, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.door([-11.99, -5.61], [4.61, -5.61], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.99, -5.61], [4.61, -5.61], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.99, 4.61, -5.61, 7.33, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story eave 3.4 ridge 5.8; Overture h5.9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match fit low.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
