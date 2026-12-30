#!/usr/bin/env python3
"""Steen, Helmer and Selma, House (00000976), Vashon — individual manual sculpt.
Evidence read/seen: S7: Bungalow/Craftsman weatherboard/stucco wood shingle roof clinker brick; Photo p1 distant house. Provisional dist 140m.
Footprint: Overture 2026-12-16.0 GERS d401b366-50af-49bd-bb39-8dae823c5a17, plan 26.2x10.0 m, fill 0.9, azimuth 94.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.2 m, total 7.5 m. 1.5 stories; Overture h3.8 eave 4.2 ridge 7.5.
Gaps: Provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d401b366-50af-49bd-bb39-8dae823c5a17','version':2,
  'outline':[[-122.47513,47.4551067],[-122.4751187,47.4551922],[-122.4754634,47.4552131],[-122.4754727,47.4551426],[-122.4753755,47.4551367],[-122.4753775,47.4551217],[-122.47513,47.4551067]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '00000976', 'd401b366-50af-49bd-bb39-8dae823c5a17', 'Steen, Helmer and Selma, House'
WALL, ROOF, ACCENT = (0.82, 0.76, 0.66, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.2, 7.5

def build():
    f = Frame(GERS, 94.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.17, 15.02, -3.97, 5.96, 4.2)  # main mass 26.2x9.9 m
    f.gable_roof(-11.17, 15.02, -3.97, 5.96, 4.2, 7.5, axis="x", over=0.35)
    f.gable_roof(-4.07, 7.93, -6.57, -3.97, 3.4, 4.8, axis="y", over=0.25)  # porch roof
    f.column(-3.77, -6.27, 0, 3, r=0.14)  # porch column
    f.column(-0.92, -6.27, 0, 3, r=0.14)  # porch column
    f.column(1.93, -6.27, 0, 3, r=0.14)  # porch column
    f.column(4.78, -6.27, 0, 3, r=0.14)  # porch column
    f.column(7.63, -6.27, 0, 3, r=0.14)  # porch column
    f.walls_rect(-5.32, -3.92, -2.99, -1.39, 5.7, h0=3.8)  # dormer
    f.gable_roof(-5.32, -3.92, -2.99, -1.39, 5.7, 6.5, axis="y", over=0.15)
    f.rect([-5.32, -2.99], [-3.92, -2.99], 0.5, 0.8, 4.3, 5.5)
    f.walls_rect(7.77, 9.17, -2.99, -1.39, 5.7, h0=3.8)  # dormer
    f.gable_roof(7.77, 9.17, -2.99, -1.39, 5.7, 6.5, axis="y", over=0.15)
    f.rect([7.77, -2.99], [9.17, -2.99], 0.5, 0.8, 4.3, 5.5)
    f.chimney(11.09, 0.99, 2.7, 8.5, w=0.85)
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.07, 1.1, 0.7, 1.55, mullions=1)  # front floor 1
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.21, 1.1, 0.7, 1.55, mullions=1)  # front floor 1
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.36, 1.1, 0.7, 1.55, mullions=1)  # front floor 1
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.64, 1.1, 0.7, 1.55, mullions=1)  # front floor 1
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.79, 1.1, 0.7, 1.55, mullions=1)  # front floor 1
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.93, 1.1, 0.7, 1.55, mullions=1)  # front floor 1
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.07, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.21, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.36, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.5, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.64, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.79, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([-11.17, -3.97], [15.02, -3.97], 0.93, 1.1, 2.8, 3.65, mullions=1)  # front floor 2
    f.rect([15.02, -3.97], [15.02, 5.96], 0.17, 1.1, 0.7, 1.55, mullions=1)  # side floor 1
    f.rect([15.02, -3.97], [15.02, 5.96], 0.5, 1.1, 0.7, 1.55, mullions=1)  # side floor 1
    f.rect([15.02, -3.97], [15.02, 5.96], 0.83, 1.1, 0.7, 1.55, mullions=1)  # side floor 1
    f.rect([15.02, -3.97], [15.02, 5.96], 0.17, 1.1, 2.8, 3.65, mullions=1)  # side floor 2
    f.rect([15.02, -3.97], [15.02, 5.96], 0.5, 1.1, 2.8, 3.65, mullions=1)  # side floor 2
    f.rect([15.02, -3.97], [15.02, 5.96], 0.83, 1.1, 2.8, 3.65, mullions=1)  # side floor 2
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.08, 1.1, 0.7, 1.55, mullions=1)  # back floor 1
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.25, 1.1, 0.7, 1.55, mullions=1)  # back floor 1
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.42, 1.1, 0.7, 1.55, mullions=1)  # back floor 1
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.58, 1.1, 0.7, 1.55, mullions=1)  # back floor 1
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.75, 1.1, 0.7, 1.55, mullions=1)  # back floor 1
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.92, 1.1, 0.7, 1.55, mullions=1)  # back floor 1
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.08, 1.1, 2.8, 3.65, mullions=1)  # back floor 2
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.25, 1.1, 2.8, 3.65, mullions=1)  # back floor 2
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.42, 1.1, 2.8, 3.65, mullions=1)  # back floor 2
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.58, 1.1, 2.8, 3.65, mullions=1)  # back floor 2
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.75, 1.1, 2.8, 3.65, mullions=1)  # back floor 2
    f.rect([15.02, 5.96], [-11.17, 5.96], 0.92, 1.1, 2.8, 3.65, mullions=1)  # back floor 2
    f.rect([-11.17, 5.96], [-11.17, -3.97], 0.17, 1.1, 0.7, 1.55, mullions=1)  # other floor 1
    f.rect([-11.17, 5.96], [-11.17, -3.97], 0.5, 1.1, 0.7, 1.55, mullions=1)  # other floor 1
    f.rect([-11.17, 5.96], [-11.17, -3.97], 0.83, 1.1, 0.7, 1.55, mullions=1)  # other floor 1
    f.rect([-11.17, 5.96], [-11.17, -3.97], 0.17, 1.1, 2.8, 3.65, mullions=1)  # other floor 2
    f.rect([-11.17, 5.96], [-11.17, -3.97], 0.5, 1.1, 2.8, 3.65, mullions=1)  # other floor 2
    f.rect([-11.17, 5.96], [-11.17, -3.97], 0.83, 1.1, 2.8, 3.65, mullions=1)  # other floor 2
    f.door([-11.17, -3.97], [15.02, -3.97], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.17, -3.97], [15.02, -3.97], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.17, 15.02, -3.97, 5.96, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h3.8 eave 4.2 ridge 7.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
