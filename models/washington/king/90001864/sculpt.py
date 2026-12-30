#!/usr/bin/env python3
"""Victorian Apartments (90001864), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story wood apartments patterned shingle bands gabled porches window bays west facade, low unfinished attic; Photo p1 viewed dark wood block.
Footprint: Overture 2026-12-16.0 GERS 56479ea8-82a2-4978-8f41-0f0026ec543b, plan 36.1x20.0 m, fill 0.86, azimuth 176.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 12.5 m. 2+attic; Overture h11.6/floors2 eave 9 ridge 12.5.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'56479ea8-82a2-4978-8f41-0f0026ec543b','version':1,
  'outline':[[-122.3157248,47.5987445],[-122.3157202,47.5984251],[-122.3155009,47.5984266],[-122.315501,47.5984323],[-122.3154794,47.5984324],[-122.3154807,47.5985268],[-122.3155402,47.5985264],[-122.3155406,47.5985477],[-122.3154798,47.598548],[-122.315481,47.5986318],[-122.3155437,47.5986314],[-122.3155439,47.598648],[-122.315481,47.5986484],[-122.3154824,47.5987461],[-122.3157248,47.5987445]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '90001864', '56479ea8-82a2-4978-8f41-0f0026ec543b', 'Victorian Apartments'
WALL, ROOF, ACCENT = (0.56, 0.46, 0.38, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 12.5

def build():
    f = Frame(GERS, 176.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-19.32, 14.16, -14.05, 4.49, 9)  # main mass 33.5x18.5 m
    f.gable_roof(-19.32, 14.16, -14.05, 4.49, 9, 12.5, axis="x", over=0.35)
    f.walls_rect(-14.87, -10.37, -15.35, -14.05, 8)  # projecting bay
    f.hip_roof(-14.87, -10.37, -15.35, -14.05, 8, 8.8, 0.39, over=0.15)
    f.rect([-14.87, -15.35], [-10.37, -15.35], 0.5, 2.7, 1.0, 7.4, mullions=2)
    f.walls_rect(-1.48, 3.02, -15.35, -14.05, 8)  # projecting bay
    f.hip_roof(-1.48, 3.02, -15.35, -14.05, 8, 8.8, 0.39, over=0.15)
    f.rect([-1.48, -15.35], [3.02, -15.35], 0.5, 2.7, 1.0, 7.4, mullions=2)
    f.gable_roof(5.64, 12.64, -16.65, -14.05, 4.5, 5.9, axis="y", over=0.25)  # porch roof
    f.column(5.94, -16.35, 0, 4.1, r=0.14)  # porch column
    f.column(9.14, -16.35, 0, 4.1, r=0.14)  # porch column
    f.column(12.34, -16.35, 0, 4.1, r=0.14)  # porch column
    f.walls_rect(-14.44, -13.04, -11.51, -9.91, 10.5, h0=8.6)  # dormer
    f.gable_roof(-14.44, -13.04, -11.51, -9.91, 10.5, 11.3, axis="y", over=0.15)
    f.rect([-14.44, -11.51], [-13.04, -11.51], 0.5, 0.8, 9.1, 10.3)
    f.walls_rect(-3.28, -1.88, -11.51, -9.91, 10.5, h0=8.6)  # dormer
    f.gable_roof(-3.28, -1.88, -11.51, -9.91, 10.5, 11.3, axis="y", over=0.15)
    f.rect([-3.28, -11.51], [-1.88, -11.51], 0.5, 0.8, 9.1, 10.3)
    f.walls_rect(7.88, 9.28, -11.51, -9.91, 10.5, h0=8.6)  # dormer
    f.gable_roof(7.88, 9.28, -11.51, -9.91, 10.5, 11.3, axis="y", over=0.15)
    f.rect([7.88, -11.51], [9.28, -11.51], 0.5, 0.8, 9.1, 10.3)
    f.chimney(-5.93, -2, 7.5, 13.5, w=0.85)
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.06, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.17, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.28, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.39, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.61, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.72, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.83, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.94, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.06, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.17, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.28, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.39, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.5, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.61, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.72, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.83, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.94, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.06, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.17, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.28, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.39, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.5, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.61, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.72, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.83, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-19.32, -14.05], [14.16, -14.05], 0.94, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([14.16, -14.05], [14.16, 4.49], 0.1, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([14.16, -14.05], [14.16, 4.49], 0.3, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([14.16, -14.05], [14.16, 4.49], 0.5, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([14.16, -14.05], [14.16, 4.49], 0.7, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([14.16, -14.05], [14.16, 4.49], 0.9, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([14.16, -14.05], [14.16, 4.49], 0.1, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([14.16, -14.05], [14.16, 4.49], 0.3, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([14.16, -14.05], [14.16, 4.49], 0.5, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([14.16, -14.05], [14.16, 4.49], 0.7, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([14.16, -14.05], [14.16, 4.49], 0.9, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([14.16, -14.05], [14.16, 4.49], 0.1, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([14.16, -14.05], [14.16, 4.49], 0.3, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([14.16, -14.05], [14.16, 4.49], 0.5, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([14.16, -14.05], [14.16, 4.49], 0.7, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([14.16, -14.05], [14.16, 4.49], 0.9, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.06, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.19, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.31, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.44, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.56, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.69, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.81, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.94, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.06, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.19, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.31, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.44, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.56, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.69, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.81, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.94, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.06, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.19, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.31, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.44, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.56, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.69, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.81, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([14.16, 4.49], [-19.32, 4.49], 0.94, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.1, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.3, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.5, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.7, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.9, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.1, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.3, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.5, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.7, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.9, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.1, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.3, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.5, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.7, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-19.32, 4.49], [-19.32, -14.05], 0.9, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.door([-19.32, -14.05], [14.16, -14.05], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-19.32, -14.05], [14.16, -14.05], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-19.32, 14.16, -14.05, 4.49, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2+attic; Overture h11.6/floors2 eave 9 ridge 12.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": '—'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
