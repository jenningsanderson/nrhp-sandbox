#!/usr/bin/env python3
"""Turner-Koepf House (76001893), Seattle — individual manual sculpt.
Evidence read/seen: S7/photo: 2-story clapboard frame clubhouse/house; Photo p1 viewed Victorian house cupola tower porches dormers.
Footprint: Overture 2026-12-16.0 GERS 7b05412f-4bf0-48f5-a3fb-a4a4fc4fc2d1, plan 20.0x15.8 m, fill 0.64, azimuth 98.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 11.5 m. 2.5 stories; Overture h6.9 eave 8 ridge 11.5.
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
 {'gersId':'7b05412f-4bf0-48f5-a3fb-a4a4fc4fc2d1','version':1,
  'outline':[[-122.3131831,47.5833538],[-122.3129655,47.5833574],[-122.3129657,47.5833611],[-122.3129345,47.5833616],[-122.312937,47.5834298],[-122.3129633,47.5834294],[-122.312965,47.5834759],[-122.3130761,47.583474],[-122.3130749,47.5834412],[-122.3131862,47.5834394],[-122.3131831,47.5833538]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '76001893', '7b05412f-4bf0-48f5-a3fb-a4a4fc4fc2d1', 'Turner-Koepf House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 11.5

def build():
    f = Frame(GERS, 98.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.41, 5.58, -6.61, 6.04, 8)  # main mass 16.0x12.7 m
    f.hip_roof(-10.41, 5.58, -6.61, 6.04, 8, 11.5, 4.05, over=0.35)
    f.cylinder(-8.01, -4.08, 0, 10, 1.8, seg=16)  # round tower
    f.cylinder(-8.01, -4.08, 10, 14, 2.05, mat="roof", seg=16, r_top=0.12)  # conical cap
    f.hip_roof(-7.92, 3.08, -9.41, -6.61, 4, 5.1, 0.84, over=0.25)  # porch roof
    f.column(-7.62, -9.11, 0, 3.6, r=0.14)  # porch column
    f.column(-5.02, -9.11, 0, 3.6, r=0.14)  # porch column
    f.column(-2.42, -9.11, 0, 3.6, r=0.14)  # porch column
    f.column(0.18, -9.11, 0, 3.6, r=0.14)  # porch column
    f.column(2.78, -9.11, 0, 3.6, r=0.14)  # porch column
    f.walls_rect(-7.11, -5.71, -5.13, -3.53, 9.5, h0=7.6)  # dormer
    f.gable_roof(-7.11, -5.71, -5.13, -3.53, 9.5, 10.3, axis="y", over=0.15)
    f.rect([-7.11, -5.13], [-5.71, -5.13], 0.5, 0.8, 8.1, 9.3)
    f.walls_rect(0.88, 2.28, -5.13, -3.53, 9.5, h0=7.6)  # dormer
    f.gable_roof(0.88, 2.28, -5.13, -3.53, 9.5, 10.3, axis="y", over=0.15)
    f.rect([0.88, -5.13], [2.28, -5.13], 0.5, 0.8, 8.1, 9.3)
    f.chimney(2.38, 1.61, 6.5, 12.5, w=0.85)
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.1, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.3, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.7, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.9, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.1, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.3, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.5, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.7, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.9, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.1, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.3, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.5, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.7, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-10.41, -6.61], [5.58, -6.61], 0.9, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([5.58, -6.61], [5.58, 6.04], 0.12, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([5.58, -6.61], [5.58, 6.04], 0.38, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([5.58, -6.61], [5.58, 6.04], 0.62, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([5.58, -6.61], [5.58, 6.04], 0.88, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([5.58, -6.61], [5.58, 6.04], 0.12, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([5.58, -6.61], [5.58, 6.04], 0.38, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([5.58, -6.61], [5.58, 6.04], 0.62, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([5.58, -6.61], [5.58, 6.04], 0.88, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([5.58, -6.61], [5.58, 6.04], 0.12, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([5.58, -6.61], [5.58, 6.04], 0.38, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([5.58, -6.61], [5.58, 6.04], 0.62, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([5.58, -6.61], [5.58, 6.04], 0.88, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.12, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.38, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.62, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.88, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.12, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.38, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.62, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.88, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.12, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.38, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.62, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([5.58, 6.04], [-10.41, 6.04], 0.88, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.12, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.38, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.62, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.88, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.12, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.38, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.62, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.88, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.12, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.38, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.62, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-10.41, 6.04], [-10.41, -6.61], 0.88, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.door([-10.41, -6.61], [5.58, -6.61], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.41, -6.61], [5.58, -6.61], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.41, 5.58, -6.61, 6.04, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h6.9 eave 8 ridge 11.5.'}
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
