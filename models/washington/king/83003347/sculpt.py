#!/usr/bin/env python3
"""Wallingford Fire and Police Station (83003347), Seattle — individual manual sculpt.
Evidence read/seen: S7: shingled wood frame 62x85ft 2 stories partial basement transverse gable boxed cornice, hose tower square hip roof chimney shed dormer; Photo p1 viewed.
Footprint: Overture 2026-12-16.0 GERS 9c38fed4-f3e9-4aa5-8da1-7688042df797, plan 27.8x21.2 m, fill 0.9, azimuth 3.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 12 m. 2 stories; Overture h8.2 eave 8 ridge 12.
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
 {'gersId':'9c38fed4-f3e9-4aa5-8da1-7688042df797','version':3,
  'outline':[[-122.3377722,47.66125],[-122.3378587,47.6612502],[-122.337862,47.6610133],[-122.3375957,47.6610117],[-122.3375957,47.66125],[-122.3376529,47.66125],[-122.3376529,47.6612577],[-122.3377722,47.6612579],[-122.3377722,47.66125]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003347', '9c38fed4-f3e9-4aa5-8da1-7688042df797', 'Wallingford Fire and Police Station'
WALL, ROOF, ACCENT = (0.76, 0.68, 0.58, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 12

def build():
    f = Frame(GERS, 3.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-20.38, 7.47, -10.44, 10.72, 8)  # main mass 27.8x21.2 m
    f.gable_roof(-20.38, 7.47, -10.44, 10.72, 8, 12, axis="x", over=0.35)
    f.walls_rect(-2, 3, 2.93, 7.93, 13)  # tower
    f.hip_roof(-2, 3, 2.93, 7.93, 13, 16, 2.4, over=0.3)
    f.walls_rect(-16.44, -15.04, -7.43, -5.83, 9.5, h0=7.6)  # dormer
    f.gable_roof(-16.44, -15.04, -7.43, -5.83, 9.5, 10.3, axis="y", over=0.15)
    f.rect([-16.44, -7.43], [-15.04, -7.43], 0.5, 0.8, 8.1, 9.3)
    f.walls_rect(-7.16, -5.76, -7.43, -5.83, 9.5, h0=7.6)  # dormer
    f.gable_roof(-7.16, -5.76, -7.43, -5.83, 9.5, 10.3, axis="y", over=0.15)
    f.rect([-7.16, -7.43], [-5.76, -7.43], 0.5, 0.8, 8.1, 9.3)
    f.walls_rect(2.13, 3.53, -7.43, -5.83, 9.5, h0=7.6)  # dormer
    f.gable_roof(2.13, 3.53, -7.43, -5.83, 9.5, 10.3, axis="y", over=0.15)
    f.rect([2.13, -7.43], [3.53, -7.43], 0.5, 0.8, 8.1, 9.3)
    f.gable_roof(-16.53, -7.53, -13.04, -10.44, 4, 5.4, axis="y", over=0.25)  # porch roof
    f.column(-16.23, -12.74, 0, 3.6, r=0.14)  # porch column
    f.column(-12.03, -12.74, 0, 3.6, r=0.14)  # porch column
    f.column(-7.83, -12.74, 0, 3.6, r=0.14)  # porch column
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.06, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.19, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.31, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.44, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.56, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.69, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.81, 2.09, 0.1, 3.7)  # ground arch front
    f.arch([-20.38, -10.44], [7.47, -10.44], 0.94, 2.09, 0.1, 3.7)  # ground arch front
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.06, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.19, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.31, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.44, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.56, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.69, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.81, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.38, -10.44], [7.47, -10.44], 0.94, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([7.47, -10.44], [7.47, 10.72], 0.08, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([7.47, -10.44], [7.47, 10.72], 0.25, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([7.47, -10.44], [7.47, 10.72], 0.42, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([7.47, -10.44], [7.47, 10.72], 0.58, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([7.47, -10.44], [7.47, 10.72], 0.75, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([7.47, -10.44], [7.47, 10.72], 0.92, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([7.47, -10.44], [7.47, 10.72], 0.08, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([7.47, -10.44], [7.47, 10.72], 0.25, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([7.47, -10.44], [7.47, 10.72], 0.42, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([7.47, -10.44], [7.47, 10.72], 0.58, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([7.47, -10.44], [7.47, 10.72], 0.75, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([7.47, -10.44], [7.47, 10.72], 0.92, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.07, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.21, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.36, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.5, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.64, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.79, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.93, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.07, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.21, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.36, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.5, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.64, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.79, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([7.47, 10.72], [-20.38, 10.72], 0.93, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.08, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.25, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.42, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.58, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.75, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.92, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.08, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.25, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.42, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.58, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.75, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.38, 10.72], [-20.38, -10.44], 0.92, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.door([-20.38, -10.44], [7.47, -10.44], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-20.38, -10.44], [7.47, -10.44], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-20.38, 7.47, -10.44, 10.72, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h8.2 eave 8 ridge 12.'}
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
