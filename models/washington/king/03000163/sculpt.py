#!/usr/bin/env python3
"""Gaffney's Lake Wilderness Lodge (03000163), Maple Valley — individual manual sculpt.
Evidence read/seen: S7: Pacific Northwest Regional lodge, white cement stucco/wood, long canopy, central 2-story gabled projecting section; Photo p1 viewed distant across lake.
Footprint: Overture 2026-12-16.0 GERS 6ce19d0a-7787-408a-932c-02dd0f4ba012, plan 72.1x29.3 m, fill 0.53, azimuth 30.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 15.1 m. 3 floors Overture h15.1, eave 11 ridge 15.1.
Gaps: Lake setting excluded; wings simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'6ce19d0a-7787-408a-932c-02dd0f4ba012','version':1,
  'outline':[[-122.0388607,47.3790422],[-122.0388825,47.3790216],[-122.0388384,47.3790002],[-122.0390088,47.3788391],[-122.0388888,47.3787809],[-122.0387728,47.3788905],[-122.0386295,47.378821],[-122.0385648,47.3788822],[-122.0384954,47.3789478],[-122.0386017,47.3789993],[-122.0385533,47.3790451],[-122.0385687,47.3790526],[-122.0383111,47.3792962],[-122.0384313,47.3793544],[-122.0384687,47.379319],[-122.0385427,47.379249],[-122.0385627,47.3792301],[-122.0386086,47.3791868],[-122.0386888,47.3791109],[-122.0387406,47.379136],[-122.0387598,47.3791179],[-122.0387736,47.3791246],[-122.0388136,47.3790867],[-122.0388607,47.3790422]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '03000163', '6ce19d0a-7787-408a-932c-02dd0f4ba012', "Gaffney's Lake Wilderness Lodge"
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.42, 0.38, 0.32, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 15.1

def build():
    f = Frame(GERS, 30.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-25.85, 26.65, -13.92, 7.39, 11)  # main mass 52.5x21.3 m
    f.gable_roof(-25.85, 26.65, -13.92, 7.39, 11, 15.1, axis="x", over=0.35)
    f.walls_rect(-5.6, 6.4, -14.52, -11.42, 11)  # front gable projection
    f.gable_roof(-5.6, 6.4, -14.52, -11.42, 11, 15.5, axis="y", over=0.3)
    f.box("roof", -14.6, 15.4, -16.92, -13.92, 4.5, 4.75)  # canopy/marquee
    f.chimney(16.15, -1.13, 9.5, 16, w=1.1)
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.04, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.12, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.21, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.29, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.38, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.62, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.71, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.79, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.88, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.96, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.04, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.12, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.21, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.29, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.38, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.46, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.54, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.62, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.71, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.79, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.88, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.96, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.04, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.12, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.21, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.29, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.38, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.46, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.54, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.62, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.71, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.79, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.88, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-25.85, -13.92], [26.65, -13.92], 0.96, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([26.65, -13.92], [26.65, 7.39], 0.12, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([26.65, -13.92], [26.65, 7.39], 0.38, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([26.65, -13.92], [26.65, 7.39], 0.62, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([26.65, -13.92], [26.65, 7.39], 0.88, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([26.65, -13.92], [26.65, 7.39], 0.12, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([26.65, -13.92], [26.65, 7.39], 0.38, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([26.65, -13.92], [26.65, 7.39], 0.62, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([26.65, -13.92], [26.65, 7.39], 0.88, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([26.65, -13.92], [26.65, 7.39], 0.12, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([26.65, -13.92], [26.65, 7.39], 0.38, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([26.65, -13.92], [26.65, 7.39], 0.62, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([26.65, -13.92], [26.65, 7.39], 0.88, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.05, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.14, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.23, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.32, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.41, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.5, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.59, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.68, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.77, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.86, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.95, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.05, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.14, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.23, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.32, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.41, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.5, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.59, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.68, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.77, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.86, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.95, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.05, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.14, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.23, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.32, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.41, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.5, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.59, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.68, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.77, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.86, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([26.65, 7.39], [-25.85, 7.39], 0.95, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.12, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.38, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.62, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.88, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.12, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.38, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.62, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.88, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.12, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.38, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.62, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-25.85, 7.39], [-25.85, -13.92], 0.88, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-25.85, -13.92], [26.65, -13.92], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-25.85, -13.92], [26.65, -13.92], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-25.85, 26.65, -13.92, 7.39, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 floors Overture h15.1, eave 11 ridge 15.1.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Lake setting excluded; wings simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
