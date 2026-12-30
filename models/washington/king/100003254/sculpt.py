#!/usr/bin/env python3
"""Highland Apartments (100003254), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1924 4-story Jacobethan Revival apartments, red brick/cast stone, unreinforced masonry, flat built-up roof, palatial brick block 3 stories+; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 1e5ff786-3bc1-4765-8403-2d99f6b0d86a, plan 33.3x21.9 m, fill 0.66, azimuth 9.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 13.3 m, total 15 m. 4 stories; Overture h13.3 eave 13.3 total 15.
Gaps: Text-only; garage excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1e5ff786-3bc1-4765-8403-2d99f6b0d86a','version':1,
  'outline':[[-122.3184547,47.6278767],[-122.318455,47.6276967],[-122.3183754,47.6276966],[-122.3183754,47.6276714],[-122.3184563,47.6276714],[-122.3184564,47.6275931],[-122.3182656,47.6275929],[-122.3182656,47.6276175],[-122.3182361,47.6276175],[-122.3182188,47.6276276],[-122.3182188,47.6276516],[-122.3182338,47.6276607],[-122.3182621,47.6276607],[-122.318262,47.6277119],[-122.3182257,47.6277118],[-122.3182192,47.6277171],[-122.3182191,47.6277441],[-122.3182293,47.6277543],[-122.3182602,47.6277543],[-122.3182601,47.6278052],[-122.3182242,47.6278051],[-122.3182136,47.6278109],[-122.3182136,47.6278373],[-122.3182294,47.627847],[-122.3182607,47.627847],[-122.3182606,47.6278765],[-122.3184547,47.6278767]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100003254', '1e5ff786-3bc1-4765-8403-2d99f6b0d86a', 'Highland Apartments'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 13.3, 15

def build():
    f = Frame(GERS, 9.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.42, 13.64, -4.44, 13.4, 13.3)  # main mass 27.1x17.8 m
    f.flat_roof(-13.42, 13.64, -4.44, 13.4, 13.42)
    f.walls_rect(-9.15, -4.15, -5.64, -4.44, 10)  # projecting bay
    f.hip_roof(-9.15, -4.15, -5.64, -4.44, 10, 10.8, 0.36, over=0.15)
    f.rect([-9.15, -5.64], [-4.15, -5.64], 0.5, 3, 1.0, 9.4, mullions=2)
    f.walls_rect(4.38, 9.38, -5.64, -4.44, 10)  # projecting bay
    f.hip_roof(4.38, 9.38, -5.64, -4.44, 10, 10.8, 0.36, over=0.15)
    f.rect([4.38, -5.64], [9.38, -5.64], 0.5, 3, 1.0, 9.4, mullions=2)
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.07, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.21, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.36, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.64, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.79, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.93, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.07, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.21, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.36, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.5, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.64, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.79, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.93, 1.1, 4.28, 6.1, mullions=1)  # front floor 2
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.07, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.21, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.36, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.5, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.64, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.79, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.93, 1.1, 7.6, 9.43, mullions=1)  # front floor 3
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.07, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.21, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.36, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.5, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.64, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.79, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([-13.42, -4.44], [13.64, -4.44], 0.93, 1.1, 10.93, 12.75, mullions=1)  # front floor 4
    f.rect([13.64, -4.44], [13.64, 13.4], 0.1, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([13.64, -4.44], [13.64, 13.4], 0.3, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([13.64, -4.44], [13.64, 13.4], 0.5, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([13.64, -4.44], [13.64, 13.4], 0.7, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([13.64, -4.44], [13.64, 13.4], 0.9, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([13.64, -4.44], [13.64, 13.4], 0.1, 1.1, 4.28, 6.1, mullions=1)  # side floor 2
    f.rect([13.64, -4.44], [13.64, 13.4], 0.3, 1.1, 4.28, 6.1, mullions=1)  # side floor 2
    f.rect([13.64, -4.44], [13.64, 13.4], 0.5, 1.1, 4.28, 6.1, mullions=1)  # side floor 2
    f.rect([13.64, -4.44], [13.64, 13.4], 0.7, 1.1, 4.28, 6.1, mullions=1)  # side floor 2
    f.rect([13.64, -4.44], [13.64, 13.4], 0.9, 1.1, 4.28, 6.1, mullions=1)  # side floor 2
    f.rect([13.64, -4.44], [13.64, 13.4], 0.1, 1.1, 7.6, 9.43, mullions=1)  # side floor 3
    f.rect([13.64, -4.44], [13.64, 13.4], 0.3, 1.1, 7.6, 9.43, mullions=1)  # side floor 3
    f.rect([13.64, -4.44], [13.64, 13.4], 0.5, 1.1, 7.6, 9.43, mullions=1)  # side floor 3
    f.rect([13.64, -4.44], [13.64, 13.4], 0.7, 1.1, 7.6, 9.43, mullions=1)  # side floor 3
    f.rect([13.64, -4.44], [13.64, 13.4], 0.9, 1.1, 7.6, 9.43, mullions=1)  # side floor 3
    f.rect([13.64, -4.44], [13.64, 13.4], 0.1, 1.1, 10.93, 12.75, mullions=1)  # side floor 4
    f.rect([13.64, -4.44], [13.64, 13.4], 0.3, 1.1, 10.93, 12.75, mullions=1)  # side floor 4
    f.rect([13.64, -4.44], [13.64, 13.4], 0.5, 1.1, 10.93, 12.75, mullions=1)  # side floor 4
    f.rect([13.64, -4.44], [13.64, 13.4], 0.7, 1.1, 10.93, 12.75, mullions=1)  # side floor 4
    f.rect([13.64, -4.44], [13.64, 13.4], 0.9, 1.1, 10.93, 12.75, mullions=1)  # side floor 4
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.08, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.25, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.42, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.58, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.75, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.92, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.08, 1.1, 4.28, 6.1, mullions=1)  # back floor 2
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.25, 1.1, 4.28, 6.1, mullions=1)  # back floor 2
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.42, 1.1, 4.28, 6.1, mullions=1)  # back floor 2
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.58, 1.1, 4.28, 6.1, mullions=1)  # back floor 2
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.75, 1.1, 4.28, 6.1, mullions=1)  # back floor 2
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.92, 1.1, 4.28, 6.1, mullions=1)  # back floor 2
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.08, 1.1, 7.6, 9.43, mullions=1)  # back floor 3
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.25, 1.1, 7.6, 9.43, mullions=1)  # back floor 3
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.42, 1.1, 7.6, 9.43, mullions=1)  # back floor 3
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.58, 1.1, 7.6, 9.43, mullions=1)  # back floor 3
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.75, 1.1, 7.6, 9.43, mullions=1)  # back floor 3
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.92, 1.1, 7.6, 9.43, mullions=1)  # back floor 3
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.08, 1.1, 10.93, 12.75, mullions=1)  # back floor 4
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.25, 1.1, 10.93, 12.75, mullions=1)  # back floor 4
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.42, 1.1, 10.93, 12.75, mullions=1)  # back floor 4
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.58, 1.1, 10.93, 12.75, mullions=1)  # back floor 4
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.75, 1.1, 10.93, 12.75, mullions=1)  # back floor 4
    f.rect([13.64, 13.4], [-13.42, 13.4], 0.92, 1.1, 10.93, 12.75, mullions=1)  # back floor 4
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.1, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.3, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.5, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.7, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.9, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.1, 1.1, 4.28, 6.1, mullions=1)  # other floor 2
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.3, 1.1, 4.28, 6.1, mullions=1)  # other floor 2
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.5, 1.1, 4.28, 6.1, mullions=1)  # other floor 2
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.7, 1.1, 4.28, 6.1, mullions=1)  # other floor 2
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.9, 1.1, 4.28, 6.1, mullions=1)  # other floor 2
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.1, 1.1, 7.6, 9.43, mullions=1)  # other floor 3
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.3, 1.1, 7.6, 9.43, mullions=1)  # other floor 3
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.5, 1.1, 7.6, 9.43, mullions=1)  # other floor 3
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.7, 1.1, 7.6, 9.43, mullions=1)  # other floor 3
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.9, 1.1, 7.6, 9.43, mullions=1)  # other floor 3
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.1, 1.1, 10.93, 12.75, mullions=1)  # other floor 4
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.3, 1.1, 10.93, 12.75, mullions=1)  # other floor 4
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.5, 1.1, 10.93, 12.75, mullions=1)  # other floor 4
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.7, 1.1, 10.93, 12.75, mullions=1)  # other floor 4
    f.rect([-13.42, 13.4], [-13.42, -4.44], 0.9, 1.1, 10.93, 12.75, mullions=1)  # other floor 4
    f.door([-13.42, -4.44], [13.64, -4.44], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.42, -4.44], [13.64, -4.44], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.42, 13.64, -4.44, 13.4, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-13.6, 13.82, -4.62, 13.58, 13.3, mat="trim", h0=12.7)  # cornice band
    f.box("wall", -13.42, 13.64, -4.44, -4.14, 13.3, 15)  # parapet front
    f.box("wall", -13.42, 13.64, 13.1, 13.4, 13.3, 15)  # parapet back
    f.box("wall", -13.42, -13.12, -4.44, 13.4, 13.3, 15)  # parapet side
    f.box("wall", 13.34, 13.64, -4.44, 13.4, 13.3, 15)  # parapet side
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
             "heightNote": '4 stories; Overture h13.3 eave 13.3 total 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; garage excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
