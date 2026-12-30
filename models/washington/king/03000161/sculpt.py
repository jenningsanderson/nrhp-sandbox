#!/usr/bin/env python3
"""Cooper, Frank B., Elementary School (03000161), Seattle — individual manual sculpt.
Evidence read/seen: S7: Beaux Arts brick/concrete school, main 3-story rectangular block gable-on-hip roof, 1917+1929+1947 sections; Photo p1 viewed: long brick school, hip roof, regular windows, ivy.
Footprint: Overture 2026-12-16.0 GERS 30e48326-173e-46d4-ac5f-e1f35d9a6ecd, plan 98.8x50.1 m, fill 0.57, azimuth 13.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 12 m, total 16 m. 3 stories; Overture h8.7 low (slope), eave 12 ridge 16.
Gaps: Later sections simplified into main block; footprint fill 0.57."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'30e48326-173e-46d4-ac5f-e1f35d9a6ecd','version':4,
  'outline':[[-122.3630589,47.5640365],[-122.3631797,47.5640371],[-122.3631865,47.5634561],[-122.3632118,47.5634563],[-122.3632148,47.5632015],[-122.3632106,47.5632015],[-122.3631337,47.5632004],[-122.362906,47.5631998],[-122.3629032,47.5634383],[-122.3628878,47.5634383],[-122.3628845,47.5637147],[-122.3626429,47.5637134],[-122.3626084,47.5637132],[-122.3626048,47.5640208],[-122.3626393,47.564021],[-122.3626738,47.5640211],[-122.3628809,47.5640222],[-122.3628808,47.5640355],[-122.3630269,47.5640363],[-122.3630589,47.5640365]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '03000161', '30e48326-173e-46d4-ac5f-e1f35d9a6ecd', 'Cooper, Frank B., Elementary School'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.42, 0.36, 0.3, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 12, 16

def build():
    f = Frame(GERS, 13.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-36.23, 21.77, -11.86, 16.14, 12)  # main mass 58.0x28.0 m
    f.hip_roof(-36.23, 21.77, -11.86, 16.14, 12, 16, 8.96, over=0.35)
    f.gable_roof(-12.23, -2.23, -14.86, -11.86, 5.5, 6.9, axis="y", over=0.25)  # porch roof
    f.column(-11.93, -14.56, 0, 5.1, r=0.14)  # porch column
    f.column(-8.8, -14.56, 0, 5.1, r=0.14)  # porch column
    f.column(-5.66, -14.56, 0, 5.1, r=0.14)  # porch column
    f.column(-2.53, -14.56, 0, 5.1, r=0.14)  # porch column
    f.chimney(-27.53, 2.14, 10.5, 17, w=0.85)
    f.chimney(13.07, 2.14, 10.5, 17, w=0.85)
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.04, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.12, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.21, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.29, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.38, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.62, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.71, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.79, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.88, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.96, 1.3, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.04, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.12, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.21, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.29, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.38, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.46, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.54, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.62, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.71, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.79, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.88, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.96, 1.3, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.04, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.12, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.21, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.29, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.38, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.46, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.54, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.62, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.71, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.79, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.88, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-36.23, -11.86], [21.77, -11.86], 0.96, 1.3, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([21.77, -11.86], [21.77, 16.14], 0.1, 1.3, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([21.77, -11.86], [21.77, 16.14], 0.3, 1.3, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([21.77, -11.86], [21.77, 16.14], 0.5, 1.3, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([21.77, -11.86], [21.77, 16.14], 0.7, 1.3, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([21.77, -11.86], [21.77, 16.14], 0.9, 1.3, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([21.77, -11.86], [21.77, 16.14], 0.1, 1.3, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21.77, -11.86], [21.77, 16.14], 0.3, 1.3, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21.77, -11.86], [21.77, 16.14], 0.5, 1.3, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21.77, -11.86], [21.77, 16.14], 0.7, 1.3, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21.77, -11.86], [21.77, 16.14], 0.9, 1.3, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21.77, -11.86], [21.77, 16.14], 0.1, 1.3, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21.77, -11.86], [21.77, 16.14], 0.3, 1.3, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21.77, -11.86], [21.77, 16.14], 0.5, 1.3, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21.77, -11.86], [21.77, 16.14], 0.7, 1.3, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21.77, -11.86], [21.77, 16.14], 0.9, 1.3, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.05, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.14, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.23, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.32, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.41, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.5, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.59, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.68, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.77, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.86, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.95, 1.3, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.05, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.14, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.23, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.32, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.41, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.5, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.59, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.68, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.77, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.86, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.95, 1.3, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.05, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.14, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.23, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.32, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.41, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.5, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.59, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.68, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.77, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.86, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21.77, 16.14], [-36.23, 16.14], 0.95, 1.3, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.1, 1.3, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.3, 1.3, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.5, 1.3, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.7, 1.3, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.9, 1.3, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.1, 1.3, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.3, 1.3, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.5, 1.3, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.7, 1.3, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.9, 1.3, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.1, 1.3, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.3, 1.3, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.5, 1.3, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.7, 1.3, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-36.23, 16.14], [-36.23, -11.86], 0.9, 1.3, 8.95, 11.45, mullions=1)  # other floor 3
    f.door([-36.23, -11.86], [21.77, -11.86], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-36.23, -11.86], [21.77, -11.86], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-36.23, 21.77, -11.86, 16.14, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories; Overture h8.7 low (slope), eave 12 ridge 16.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Later sections simplified into main block; footprint fill 0.57.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
