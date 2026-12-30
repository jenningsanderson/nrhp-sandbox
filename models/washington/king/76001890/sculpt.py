#!/usr/bin/env python3
"""Stimson-Green House (76001890), Seattle — individual manual sculpt.
Evidence read/seen: S7: brick ground stucco 2nd/3rd, steep gables verge boards overhanging bays stepped chimneys clustered flues; Photo p1 viewed Tudor mansion gables.
Footprint: Overture 2026-12-16.0 GERS 130ee8c6-486b-4339-81d4-d93c077c566d, plan 29.9x22.4 m, fill 0.71, azimuth 147.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 15 m. 3 stories; Overture h14 eave 11 ridge 15.
Gaps: Half-timber simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'130ee8c6-486b-4339-81d4-d93c077c566d','version':1,
  'outline':[[-122.3251431,47.6115654],[-122.3250708,47.6115956],[-122.3252016,47.6117382],[-122.3253185,47.6116894],[-122.3253229,47.6116943],[-122.3253381,47.611688],[-122.3253673,47.6117198],[-122.3254311,47.6116932],[-122.3253899,47.6116482],[-122.3253989,47.6116445],[-122.3253262,47.6115652],[-122.3253727,47.6115459],[-122.3253535,47.611525],[-122.3253343,47.6115041],[-122.3253188,47.6115105],[-122.3252617,47.6114482],[-122.3251234,47.6115059],[-122.3251372,47.611521],[-122.325112,47.6115316],[-122.3251431,47.6115654]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '76001890', '130ee8c6-486b-4339-81d4-d93c077c566d', 'Stimson-Green House'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 15

def build():
    f = Frame(GERS, 147.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.78, 12.45, -7.21, 11.7, 11)  # main mass 25.2x18.9 m
    f.gable_roof(-12.78, 12.45, -7.21, 11.7, 11, 15, axis="x", over=0.35)
    f.walls_rect(-13.23, -2.23, -7.21, 11.7, 11)  # cross-gable wing
    f.gable_roof(-13.23, -2.23, -7.21, 11.7, 11, 15.5, axis="y", over=0.3)
    f.walls_rect(0.64, 11.64, -7.21, 11.7, 11)  # cross-gable wing
    f.gable_roof(0.64, 11.64, -7.21, 11.7, 11, 15.5, axis="y", over=0.3)
    f.walls_rect(-2.66, 2.34, -8.61, -7.21, 9)  # projecting bay
    f.hip_roof(-2.66, 2.34, -8.61, -7.21, 9, 9.8, 0.42, over=0.15)
    f.rect([-2.66, -8.61], [2.34, -8.61], 0.5, 3, 1.0, 8.4, mullions=2)
    f.chimney(9.93, 6.03, 9.5, 16, w=1.1)
    f.gable_roof(-11.23, -4.23, -9.81, -7.21, 4, 5.4, axis="y", over=0.25)  # porch roof
    f.column(-10.93, -9.51, 0, 3.6, r=0.14)  # porch column
    f.column(-7.73, -9.51, 0, 3.6, r=0.14)  # porch column
    f.column(-4.53, -9.51, 0, 3.6, r=0.14)  # porch column
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.07, 1.1, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.21, 1.1, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.36, 1.1, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.64, 1.1, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.79, 1.1, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.93, 1.1, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.07, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.21, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.36, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.5, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.64, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.79, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.93, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.07, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.21, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.36, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.5, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.64, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.79, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-12.78, -7.21], [12.45, -7.21], 0.93, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([12.45, -7.21], [12.45, 11.7], 0.1, 1.1, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([12.45, -7.21], [12.45, 11.7], 0.3, 1.1, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([12.45, -7.21], [12.45, 11.7], 0.5, 1.1, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([12.45, -7.21], [12.45, 11.7], 0.7, 1.1, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([12.45, -7.21], [12.45, 11.7], 0.9, 1.1, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([12.45, -7.21], [12.45, 11.7], 0.1, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([12.45, -7.21], [12.45, 11.7], 0.3, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([12.45, -7.21], [12.45, 11.7], 0.5, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([12.45, -7.21], [12.45, 11.7], 0.7, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([12.45, -7.21], [12.45, 11.7], 0.9, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([12.45, -7.21], [12.45, 11.7], 0.1, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([12.45, -7.21], [12.45, 11.7], 0.3, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([12.45, -7.21], [12.45, 11.7], 0.5, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([12.45, -7.21], [12.45, 11.7], 0.7, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([12.45, -7.21], [12.45, 11.7], 0.9, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.08, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.25, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.42, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.58, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.75, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.92, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.08, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.25, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.42, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.58, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.75, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.92, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.08, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.25, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.42, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.58, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.75, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([12.45, 11.7], [-12.78, 11.7], 0.92, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.1, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.3, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.5, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.7, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.9, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.1, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.3, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.5, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.7, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.9, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.1, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.3, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.5, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.7, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-12.78, 11.7], [-12.78, -7.21], 0.9, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-12.78, -7.21], [12.45, -7.21], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.78, -7.21], [12.45, -7.21], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.78, 12.45, -7.21, 11.7, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories; Overture h14 eave 11 ridge 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Half-timber simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
