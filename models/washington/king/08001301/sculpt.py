#!/usr/bin/env python3
"""Hawthorne Square (08001301), Seattle — individual manual sculpt.
Evidence read/seen: S7: Tudor Revival residential buildings 2 stories+basement, rug-face dark red/brown brick, mill construction concrete foundations; Photos not digitized — text-only. Footprint long thin provisional dist 179m.
Footprint: Overture 2026-12-16.0 GERS 20a8277d-5298-4137-bd61-9387214323cc, plan 68.0x9.8 m, fill 1.0, azimuth 90.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 11 m. 2+basement eave 8 ridge 11 assumed; Overture h10.7.
Gaps: Text-only; footprint fit low; multiple buildings as one block."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'20a8277d-5298-4137-bd61-9387214323cc','version':1,
  'outline':[[-122.3498687,47.6641861],[-122.3498687,47.664097],[-122.3489621,47.6640971],[-122.3489621,47.6641862],[-122.3498687,47.6641861]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '08001301', '20a8277d-5298-4137-bd61-9387214323cc', 'Hawthorne Square'
WALL, ROOF, ACCENT = (0.5, 0.34, 0.28, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 11

def build():
    f = Frame(GERS, 90.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-33.98, 33.98, -4.93, 4.93, 8)  # main mass 68.0x9.9 m
    f.gable_roof(-33.98, 33.98, -4.93, 4.93, 8, 11, axis="x", over=0.35)
    f.walls_rect(-24.39, -16.39, -4.93, 4.93, 8)  # cross-gable wing
    f.gable_roof(-24.39, -16.39, -4.93, 4.93, 8, 11.5, axis="y", over=0.3)
    f.walls_rect(16.39, 24.39, -4.93, 4.93, 8)  # cross-gable wing
    f.gable_roof(16.39, 24.39, -4.93, 4.93, 8, 11.5, axis="y", over=0.3)
    f.chimney(0, 0, 6.5, 12, w=0.85)
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.04, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.11, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.18, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.25, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.32, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.39, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.61, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.68, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.75, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.82, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.89, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.96, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.04, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.11, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.18, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.25, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.32, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.39, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.46, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.54, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.61, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.68, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.75, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.82, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.89, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.96, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.04, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.11, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.18, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.25, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.32, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.39, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.46, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.54, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.61, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.68, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.75, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.82, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.89, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-33.98, -4.93], [33.98, -4.93], 0.96, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([33.98, -4.93], [33.98, 4.93], 0.25, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([33.98, -4.93], [33.98, 4.93], 0.75, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([33.98, -4.93], [33.98, 4.93], 0.25, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([33.98, -4.93], [33.98, 4.93], 0.75, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([33.98, -4.93], [33.98, 4.93], 0.25, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([33.98, -4.93], [33.98, 4.93], 0.75, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.04, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.12, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.19, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.27, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.35, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.42, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.5, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.58, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.65, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.73, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.81, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.88, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.96, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.04, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.12, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.19, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.27, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.35, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.42, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.5, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.58, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.65, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.73, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.81, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.88, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.96, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.04, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.12, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.19, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.27, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.35, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.42, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.5, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.58, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.65, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.73, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.81, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.88, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([33.98, 4.93], [-33.98, 4.93], 0.96, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([-33.98, 4.93], [-33.98, -4.93], 0.25, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-33.98, 4.93], [-33.98, -4.93], 0.75, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-33.98, 4.93], [-33.98, -4.93], 0.25, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-33.98, 4.93], [-33.98, -4.93], 0.75, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-33.98, 4.93], [-33.98, -4.93], 0.25, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-33.98, 4.93], [-33.98, -4.93], 0.75, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.door([-33.98, -4.93], [33.98, -4.93], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-33.98, -4.93], [33.98, -4.93], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-33.98, 33.98, -4.93, 4.93, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2+basement eave 8 ridge 11 assumed; Overture h10.7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint fit low; multiple buildings as one block.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
