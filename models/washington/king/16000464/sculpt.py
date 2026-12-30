#!/usr/bin/env python3
"""University of Washington Faculty Club (16000464), Seattle — individual manual sculpt.
Evidence read/seen: S7: International Style faculty club concrete brick/steel/stucco/wood; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 1e78895b-d7be-4895-ab94-88d6befe9e11, plan 42.6x35.6 m, fill 0.69, azimuth 168.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 8 m. 2 stories; Overture h6.5/floors2 eave 7 total 8.
Gaps: Text-only."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1e78895b-d7be-4895-ab94-88d6befe9e11','version':2,
  'outline':[[-122.3039539,47.6554532],[-122.3038968,47.6554527],[-122.3038896,47.6557764],[-122.3039523,47.655777],[-122.3041013,47.6557785],[-122.3041007,47.6558053],[-122.3041939,47.6558062],[-122.3041944,47.6557875],[-122.304208,47.6557877],[-122.3042213,47.6557878],[-122.3042214,47.6557793],[-122.3042733,47.6557798],[-122.3042769,47.6556184],[-122.3042774,47.6555966],[-122.3042778,47.6555773],[-122.3042805,47.6554557],[-122.3040883,47.6554538],[-122.3040881,47.6554654],[-122.3040368,47.6554648],[-122.304037,47.6554541],[-122.3039539,47.6554532]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '16000464', '1e78895b-d7be-4895-ab94-88d6befe9e11', 'University of Washington Faculty Club'
WALL, ROOF, ACCENT = (0.84, 0.8, 0.74, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 8

def build():
    f = Frame(GERS, 168.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-15.05, 20.36, -12.16, 17.41, 7)  # main mass 35.4x29.6 m
    f.flat_roof(-15.05, 20.36, -12.16, 17.41, 7.12)
    f.box("roof", -6.34, 11.66, -16.16, -12.16, 5.5, 5.75)  # canopy/marquee
    f.walls_rect(-12.22, 17.53, -10.68, -9.2, 6.5, mat="accent", h0=3)  # clerestory/glass band
    f.flat_roof(-12.22, 17.53, -10.68, -9.2, 6.62)
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.05, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.14, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.23, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.32, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.41, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.59, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.68, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.77, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.86, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.95, 2.2, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.05, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.14, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.23, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.32, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.41, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.5, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.59, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.68, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.77, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.86, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-15.05, -12.16], [20.36, -12.16], 0.95, 2.2, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.06, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.19, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.31, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.44, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.56, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.69, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.81, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.94, 2.2, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([20.36, -12.16], [20.36, 17.41], 0.06, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.19, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.31, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.44, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.56, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.69, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.81, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, -12.16], [20.36, 17.41], 0.94, 2.2, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.05, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.15, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.25, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.35, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.45, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.55, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.65, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.75, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.85, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.95, 2.2, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.05, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.15, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.25, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.35, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.45, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.55, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.65, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.75, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.85, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([20.36, 17.41], [-15.05, 17.41], 0.95, 2.2, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.06, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.19, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.31, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.44, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.56, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.69, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.81, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.94, 2.2, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.06, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.19, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.31, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.44, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.56, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.69, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.81, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-15.05, 17.41], [-15.05, -12.16], 0.94, 2.2, 4.45, 6.45, mullions=1)  # other floor 2
    f.door([-15.05, -12.16], [20.36, -12.16], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-15.05, -12.16], [20.36, -12.16], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-15.05, 20.36, -12.16, 17.41, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -15.05, 20.36, -12.16, -11.86, 7, 8)  # parapet front
    f.box("wall", -15.05, 20.36, 17.11, 17.41, 7, 8)  # parapet back
    f.box("wall", -15.05, -14.75, -12.16, 17.41, 7, 8)  # parapet side
    f.box("wall", 20.06, 20.36, -12.16, 17.41, 7, 8)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('concrete')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories; Overture h6.5/floors2 eave 7 total 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
