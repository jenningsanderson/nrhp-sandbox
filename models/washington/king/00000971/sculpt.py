#!/usr/bin/env python3
"""Vashon Hardware Store (00000971), Vashon — individual manual sculpt.
Evidence read/seen: S7: two connected wood-frame store structures concrete, 1.5-story principal 40x125ft gable, smaller 16x40ft south wing; Photo p1 street view low store.
Footprint: Overture 2026-12-16.0 GERS d2e8953e-2e9d-4e95-9031-f5872f612ed2, plan 13.3x11.1 m, fill 0.98, azimuth 90.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5 m, total 8.2 m. 1.5 stories; Overture h8.2 eave 5 ridge 8.2.
Gaps: Footprint smaller than S7 dims."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d2e8953e-2e9d-4e95-9031-f5872f612ed2','version':1,
  'outline':[[-122.4606315,47.4471475],[-122.4608077,47.4471472],[-122.4608077,47.447049],[-122.460633,47.4470468],[-122.4606315,47.4471475]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '00000971', 'd2e8953e-2e9d-4e95-9031-f5872f612ed2', 'Vashon Hardware Store'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 5, 8.2

def build():
    f = Frame(GERS, 90.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.68, 6.63, -5.53, 5.61, 5)  # main mass 13.3x11.1 m
    f.gable_roof(-6.68, 6.63, -5.53, 5.61, 5, 8.2, axis="x", over=0.35)
    f.box("roof", -5.53, 5.47, -8.53, -5.53, 3.8, 4.05)  # canopy/marquee
    f.walls_rect(-2.53, 2.47, -6.13, -3.03, 5)  # front gable projection
    f.gable_roof(-2.53, 2.47, -6.13, -3.03, 5, 8.6, axis="y", over=0.3)
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.12, 2.39, 0.35, 2.1, mullions=2)  # storefront front
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.38, 2.39, 0.35, 2.1, mullions=2)  # storefront front
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.62, 2.39, 0.35, 2.1, mullions=2)  # storefront front
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.88, 2.39, 0.35, 2.1, mullions=2)  # storefront front
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.12, 1.8, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.38, 1.8, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.62, 1.8, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.68, -5.53], [6.63, -5.53], 0.88, 1.8, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([6.63, -5.53], [6.63, 5.61], 0.17, 2.6, 0.35, 2.1, mullions=2)  # storefront side
    f.rect([6.63, -5.53], [6.63, 5.61], 0.5, 2.6, 0.35, 2.1, mullions=2)  # storefront side
    f.rect([6.63, -5.53], [6.63, 5.61], 0.83, 2.6, 0.35, 2.1, mullions=2)  # storefront side
    f.rect([6.63, -5.53], [6.63, 5.61], 0.17, 1.8, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.63, -5.53], [6.63, 5.61], 0.5, 1.8, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.63, -5.53], [6.63, 5.61], 0.83, 1.8, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.63, 5.61], [-6.68, 5.61], 0.17, 1.8, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.63, 5.61], [-6.68, 5.61], 0.5, 1.8, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.63, 5.61], [-6.68, 5.61], 0.83, 1.8, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.63, 5.61], [-6.68, 5.61], 0.17, 1.8, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([6.63, 5.61], [-6.68, 5.61], 0.5, 1.8, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([6.63, 5.61], [-6.68, 5.61], 0.83, 1.8, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([-6.68, 5.61], [-6.68, -5.53], 0.17, 1.8, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.68, 5.61], [-6.68, -5.53], 0.5, 1.8, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.68, 5.61], [-6.68, -5.53], 0.83, 1.8, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.68, 5.61], [-6.68, -5.53], 0.17, 1.8, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-6.68, 5.61], [-6.68, -5.53], 0.5, 1.8, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-6.68, 5.61], [-6.68, -5.53], 0.83, 1.8, 3.2, 4.45, mullions=1)  # other floor 2
    f.door([-6.68, -5.53], [6.63, -5.53], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.68, -5.53], [6.63, -5.53], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.68, 6.63, -5.53, 5.61, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h8.2 eave 5 ridge 8.2.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint smaller than S7 dims.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
