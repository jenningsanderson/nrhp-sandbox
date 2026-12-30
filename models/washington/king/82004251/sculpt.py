#!/usr/bin/env python3
"""Seattle Public Library (82004251), Seattle — individual manual sculpt.
Evidence read/seen: S7: Carnegie University 1 high story daylight basement, tall window sets attached columns arched transom, gable roof stucco; Photo p1 viewed arched centre.
Footprint: Overture 2026-12-16.0 GERS 1d4939ed-ffd5-4a42-a693-9b310b586ceb, plan 32.5x21.4 m, fill 0.79, azimuth 2.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 10 m. 1 high+basement; Overture h6.3 eave 7 ridge 10.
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
 {'gersId':'1d4939ed-ffd5-4a42-a693-9b310b586ceb','version':3,
  'outline':[[-122.3180732,47.6653129],[-122.3180729,47.6651775],[-122.318024,47.6651776],[-122.318024,47.665162],[-122.318024,47.6651338],[-122.3179568,47.6651339],[-122.3179568,47.6651033],[-122.3178019,47.6651033],[-122.3178018,47.6652481],[-122.3178021,47.6653924],[-122.3179542,47.6653922],[-122.3179541,47.6653588],[-122.3180236,47.6653588],[-122.3180235,47.665313],[-122.3180732,47.6653129]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004251', '1d4939ed-ffd5-4a42-a693-9b310b586ceb', 'Seattle Public Library'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 10

def build():
    f = Frame(GERS, 2.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.33, 15.51, -11.62, 7.37, 7)  # main mass 28.8x19.0 m
    f.gable_roof(-13.33, 15.51, -11.62, 7.37, 7, 10, axis="x", over=0.35)
    f.gable_roof(-3.41, 5.59, -14.22, -11.62, 7, 8.4, axis="y", over=0.25)  # porch roof
    f.column(-3.11, -13.92, 0, 6.6, r=0.14)  # porch column
    f.column(-0.31, -13.92, 0, 6.6, r=0.14)  # porch column
    f.column(2.49, -13.92, 0, 6.6, r=0.14)  # porch column
    f.column(5.29, -13.92, 0, 6.6, r=0.14)  # porch column
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.06, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.17, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.28, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.39, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.61, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.72, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.83, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.94, 1.5, 0.95, 2.95)  # front floor 1
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.06, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.17, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.28, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.39, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.5, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.61, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.72, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.83, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([-13.33, -11.62], [15.51, -11.62], 0.94, 1.5, 4.45, 6.45)  # front floor 2
    f.arch([15.51, -11.62], [15.51, 7.37], 0.1, 1.5, 0.95, 2.95)  # side floor 1
    f.arch([15.51, -11.62], [15.51, 7.37], 0.3, 1.5, 0.95, 2.95)  # side floor 1
    f.arch([15.51, -11.62], [15.51, 7.37], 0.5, 1.5, 0.95, 2.95)  # side floor 1
    f.arch([15.51, -11.62], [15.51, 7.37], 0.7, 1.5, 0.95, 2.95)  # side floor 1
    f.arch([15.51, -11.62], [15.51, 7.37], 0.9, 1.5, 0.95, 2.95)  # side floor 1
    f.arch([15.51, -11.62], [15.51, 7.37], 0.1, 1.5, 4.45, 6.45)  # side floor 2
    f.arch([15.51, -11.62], [15.51, 7.37], 0.3, 1.5, 4.45, 6.45)  # side floor 2
    f.arch([15.51, -11.62], [15.51, 7.37], 0.5, 1.5, 4.45, 6.45)  # side floor 2
    f.arch([15.51, -11.62], [15.51, 7.37], 0.7, 1.5, 4.45, 6.45)  # side floor 2
    f.arch([15.51, -11.62], [15.51, 7.37], 0.9, 1.5, 4.45, 6.45)  # side floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.06, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.19, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.31, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.44, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.56, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.69, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.81, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.94, 1.5, 0.95, 2.95)  # back floor 1
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.06, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.19, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.31, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.44, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.56, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.69, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.81, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([15.51, 7.37], [-13.33, 7.37], 0.94, 1.5, 4.45, 6.45)  # back floor 2
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.1, 1.5, 0.95, 2.95)  # other floor 1
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.3, 1.5, 0.95, 2.95)  # other floor 1
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.5, 1.5, 0.95, 2.95)  # other floor 1
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.7, 1.5, 0.95, 2.95)  # other floor 1
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.9, 1.5, 0.95, 2.95)  # other floor 1
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.1, 1.5, 4.45, 6.45)  # other floor 2
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.3, 1.5, 4.45, 6.45)  # other floor 2
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.5, 1.5, 4.45, 6.45)  # other floor 2
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.7, 1.5, 4.45, 6.45)  # other floor 2
    f.arch([-13.33, 7.37], [-13.33, -11.62], 0.9, 1.5, 4.45, 6.45)  # other floor 2
    f.door([-13.33, -11.62], [15.51, -11.62], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.33, -11.62], [15.51, -11.62], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.33, 15.51, -11.62, 7.37, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 high+basement; Overture h6.3 eave 7 ridge 10.'}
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
