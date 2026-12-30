#!/usr/bin/env python3
"""Olson, Mary, Farm (01001080), Kent — individual manual sculpt.
Evidence read/seen: S7: vernacular gabled-ell farmhouse, cedar shake/shingle, shiplap/clapboard siding; Photo p1 is farm landscape, house unclear. Match provisional dist 202m.
Footprint: Overture 2026-12-16.0 GERS d9495671-1564-4bef-aa21-3a80b13f0cd5, plan 11.3x9.2 m, fill 0.95, azimuth 120.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.6 m, total 7.6 m. 1.5 stories eave 4.6 ridge 7.6; Overture h5.6.
Gaps: Photo unclear; provisional match fit low; barns excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d9495671-1564-4bef-aa21-3a80b13f0cd5','version':2,
  'outline':[[-122.2039176,47.3440456],[-122.2038635,47.3441151],[-122.2039874,47.3441657],[-122.2040479,47.344093],[-122.2039176,47.3440456]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '01001080', 'd9495671-1564-4bef-aa21-3a80b13f0cd5', 'Olson, Mary, Farm'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.58, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.6, 7.6

def build():
    f = Frame(GERS, 120.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-5.59, 5.71, -4.74, 4.5, 4.6)  # main mass 11.3x9.2 m
    f.gable_roof(-5.59, 5.71, -4.74, 4.5, 4.6, 7.6, axis="x", over=0.35)
    f.walls_rect(-0.12, 5.88, -4.74, 4.5, 4.6)  # cross-gable wing
    f.gable_roof(-0.12, 5.88, -4.74, 4.5, 4.6, 7.8, axis="y", over=0.3)
    f.gable_roof(-5.64, 2.36, -6.74, -4.74, 3.2, 4.6, axis="y", over=0.25)  # porch roof
    f.column(-5.34, -6.44, 0, 2.8, r=0.14)  # porch column
    f.column(-1.64, -6.44, 0, 2.8, r=0.14)  # porch column
    f.column(2.06, -6.44, 0, 2.8, r=0.14)  # porch column
    f.chimney(-2.2, 1.27, 3.1, 8.4, w=0.85)
    f.rect([-5.59, -4.74], [5.71, -4.74], 0.12, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-5.59, -4.74], [5.71, -4.74], 0.88, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-5.59, -4.74], [5.71, -4.74], 0.12, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-5.59, -4.74], [5.71, -4.74], 0.38, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-5.59, -4.74], [5.71, -4.74], 0.62, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-5.59, -4.74], [5.71, -4.74], 0.88, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([5.71, -4.74], [5.71, 4.5], 0.17, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([5.71, -4.74], [5.71, 4.5], 0.5, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([5.71, -4.74], [5.71, 4.5], 0.83, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([5.71, -4.74], [5.71, 4.5], 0.17, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([5.71, -4.74], [5.71, 4.5], 0.5, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([5.71, -4.74], [5.71, 4.5], 0.83, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([5.71, 4.5], [-5.59, 4.5], 0.17, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([5.71, 4.5], [-5.59, 4.5], 0.5, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([5.71, 4.5], [-5.59, 4.5], 0.83, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([5.71, 4.5], [-5.59, 4.5], 0.17, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([5.71, 4.5], [-5.59, 4.5], 0.5, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([5.71, 4.5], [-5.59, 4.5], 0.83, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([-5.59, 4.5], [-5.59, -4.74], 0.17, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-5.59, 4.5], [-5.59, -4.74], 0.5, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-5.59, 4.5], [-5.59, -4.74], 0.83, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-5.59, 4.5], [-5.59, -4.74], 0.17, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-5.59, 4.5], [-5.59, -4.74], 0.5, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-5.59, 4.5], [-5.59, -4.74], 0.83, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.door([-5.59, -4.74], [5.71, -4.74], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-5.59, -4.74], [5.71, -4.74], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-5.59, 5.71, -4.74, 4.5, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories eave 4.6 ridge 7.6; Overture h5.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Photo unclear; provisional match fit low; barns excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
