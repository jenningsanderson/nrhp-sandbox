#!/usr/bin/env python3
"""Dockton Hotel (83003337), Dockton — individual manual sculpt.
Evidence read/seen: S7: 2.5-story wood hotel 33x90ft, hipped roof black asphalt shingles, deep brown, open porch across central facade on 4 pillars with hipped/gabled porch roof; Photo p1 viewed.
Footprint: Overture 2026-12-16.0 GERS ae95cb37-63e0-4326-8299-cab09336628e, plan 13.8x12.2 m, fill 0.7, azimuth 101.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 10.5 m. 2.5 stories; Overture h7.9, eave 7.5 ridge 10.5.
Gaps: Match provisional dist 105m; dormers simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ae95cb37-63e0-4326-8299-cab09336628e','version':1,
  'outline':[[-122.4615272,47.3716807],[-122.4616801,47.3717243],[-122.461727,47.3716362],[-122.4615916,47.3715999],[-122.4615607,47.3716553],[-122.461542,47.3716507],[-122.4615272,47.3716807]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003337', 'ae95cb37-63e0-4326-8299-cab09336628e', 'Dockton Hotel'
WALL, ROOF, ACCENT = (0.5, 0.38, 0.28, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 10.5

def build():
    f = Frame(GERS, 101.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-15.16, 11.84, -4.99, 5.01, 7.5)  # main mass 27.0x10.0 m
    f.hip_roof(-15.16, 11.84, -4.99, 5.01, 7.5, 10.5, 3.2, over=0.35)
    f.hip_roof(-9.66, 6.34, -7.49, -4.99, 4.2, 5.3, 0.75, over=0.25)  # porch roof
    f.column(-9.36, -7.19, 0, 3.8, r=0.14)  # porch column
    f.column(-4.23, -7.19, 0, 3.8, r=0.14)  # porch column
    f.column(0.9, -7.19, 0, 3.8, r=0.14)  # porch column
    f.column(6.04, -7.19, 0, 3.8, r=0.14)  # porch column
    f.walls_rect(-11.36, -9.96, -3.99, -2.39, 9, h0=7.1)  # dormer
    f.gable_roof(-11.36, -9.96, -3.99, -2.39, 9, 9.8, axis="y", over=0.15)
    f.rect([-11.36, -3.99], [-9.96, -3.99], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(-2.36, -0.96, -3.99, -2.39, 9, h0=7.1)  # dormer
    f.gable_roof(-2.36, -0.96, -3.99, -2.39, 9, 9.8, axis="y", over=0.15)
    f.rect([-2.36, -3.99], [-0.96, -3.99], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(6.64, 8.04, -3.99, -2.39, 9, h0=7.1)  # dormer
    f.gable_roof(6.64, 8.04, -3.99, -2.39, 9, 9.8, axis="y", over=0.15)
    f.rect([6.64, -3.99], [8.04, -3.99], 0.5, 0.8, 7.6, 8.8)
    f.chimney(6.44, 0.01, 6, 11.2, w=0.85)
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.06, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.17, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.28, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.39, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.61, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.72, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.83, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.94, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.06, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.17, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.28, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.39, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.5, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.61, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.72, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.83, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.94, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.06, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.17, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.28, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.39, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.5, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.61, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.72, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.83, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-15.16, -4.99], [11.84, -4.99], 0.94, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([11.84, -4.99], [11.84, 5.01], 0.17, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([11.84, -4.99], [11.84, 5.01], 0.5, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([11.84, -4.99], [11.84, 5.01], 0.83, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([11.84, -4.99], [11.84, 5.01], 0.17, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([11.84, -4.99], [11.84, 5.01], 0.5, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([11.84, -4.99], [11.84, 5.01], 0.83, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([11.84, -4.99], [11.84, 5.01], 0.17, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([11.84, -4.99], [11.84, 5.01], 0.5, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([11.84, -4.99], [11.84, 5.01], 0.83, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.06, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.19, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.31, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.44, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.56, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.69, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.81, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.94, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.06, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.19, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.31, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.44, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.56, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.69, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.81, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.94, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.06, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.19, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.31, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.44, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.56, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.69, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.81, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([11.84, 5.01], [-15.16, 5.01], 0.94, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.17, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.5, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.83, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.17, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.5, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.83, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.17, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.5, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-15.16, 5.01], [-15.16, -4.99], 0.83, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.door([-15.16, -4.99], [11.84, -4.99], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-15.16, -4.99], [11.84, -4.99], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-15.16, 11.84, -4.99, 5.01, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h7.9, eave 7.5 ridge 10.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional dist 105m; dormers simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
