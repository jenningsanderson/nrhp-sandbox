#!/usr/bin/env python3
"""Queen Anne Public School (75001858), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story brick school high basement+attic timber floors, boiler room/portable excluded; Photo p1 viewed steep hip roof brick school.
Footprint: Overture 2026-12-16.0 GERS 403dc1e2-9a6f-4dfb-a9ca-861a69a45874, plan 78.8x45.2 m, fill 0.54, azimuth 3.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 16 m. 2+basement+attic; Overture h11 eave 11 ridge 16.
Gaps: Boiler/portable excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'403dc1e2-9a6f-4dfb-a9ca-861a69a45874','version':2,
  'outline':[[-122.3639386,47.6321036],[-122.3640542,47.6321046],[-122.3640627,47.6316749],[-122.3639481,47.6316739],[-122.3639486,47.6316475],[-122.3641727,47.6316496],[-122.3641747,47.6315463],[-122.3639566,47.6315444],[-122.3639581,47.6314693],[-122.3639498,47.6314692],[-122.3639502,47.6314489],[-122.3637692,47.6314473],[-122.3637673,47.6315418],[-122.3635785,47.63154],[-122.3635763,47.6316491],[-122.3637795,47.631651],[-122.3637791,47.6316746],[-122.3636985,47.6316738],[-122.3636952,47.6318381],[-122.3638287,47.6318393],[-122.3638259,47.6319776],[-122.3636897,47.6319764],[-122.3636873,47.6321001],[-122.3638019,47.6321012],[-122.3638008,47.6321572],[-122.3639375,47.6321585],[-122.3639386,47.6321036]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '75001858', '403dc1e2-9a6f-4dfb-a9ca-861a69a45874', 'Queen Anne Public School'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 16

def build():
    f = Frame(GERS, 3.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-23.85, 34.07, -16.38, 16.84, 11)  # main mass 57.9x33.2 m
    f.hip_roof(-23.85, 34.07, -16.38, 16.84, 11, 16, 10.63, over=0.35)
    f.gable_roof(-0.89, 11.11, -19.38, -16.38, 6, 7.4, axis="y", over=0.25)  # porch roof
    f.column(-0.59, -19.08, 0, 5.6, r=0.14)  # porch column
    f.column(3.21, -19.08, 0, 5.6, r=0.14)  # porch column
    f.column(7.01, -19.08, 0, 5.6, r=0.14)  # porch column
    f.column(10.81, -19.08, 0, 5.6, r=0.14)  # porch column
    f.walls_rect(-17.31, -15.91, -11.2, -9.6, 12.5, h0=10.6)  # dormer
    f.gable_roof(-17.31, -15.91, -11.2, -9.6, 12.5, 13.3, axis="y", over=0.15)
    f.rect([-17.31, -11.2], [-15.91, -11.2], 0.5, 0.8, 11.1, 12.3)
    f.walls_rect(-2.83, -1.43, -11.2, -9.6, 12.5, h0=10.6)  # dormer
    f.gable_roof(-2.83, -1.43, -11.2, -9.6, 12.5, 13.3, axis="y", over=0.15)
    f.rect([-2.83, -11.2], [-1.43, -11.2], 0.5, 0.8, 11.1, 12.3)
    f.walls_rect(11.65, 13.05, -11.2, -9.6, 12.5, h0=10.6)  # dormer
    f.gable_roof(11.65, 13.05, -11.2, -9.6, 12.5, 13.3, axis="y", over=0.15)
    f.rect([11.65, -11.2], [13.05, -11.2], 0.5, 0.8, 11.1, 12.3)
    f.walls_rect(26.13, 27.53, -11.2, -9.6, 12.5, h0=10.6)  # dormer
    f.gable_roof(26.13, 27.53, -11.2, -9.6, 12.5, 13.3, axis="y", over=0.15)
    f.rect([26.13, -11.2], [27.53, -11.2], 0.5, 0.8, 11.1, 12.3)
    f.chimney(-15.16, 3.55, 9.5, 17, w=0.85)
    f.chimney(25.38, 3.55, 9.5, 17, w=0.85)
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.04, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.12, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.21, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.29, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.38, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.62, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.71, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.79, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.88, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.96, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.04, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.12, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.21, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.29, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.38, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.46, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.54, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.62, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.71, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.79, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.88, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.96, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.04, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.12, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.21, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.29, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.38, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.46, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.54, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.62, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.71, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.79, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.88, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-23.85, -16.38], [34.07, -16.38], 0.96, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([34.07, -16.38], [34.07, 16.84], 0.08, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([34.07, -16.38], [34.07, 16.84], 0.25, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([34.07, -16.38], [34.07, 16.84], 0.42, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([34.07, -16.38], [34.07, 16.84], 0.58, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([34.07, -16.38], [34.07, 16.84], 0.75, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([34.07, -16.38], [34.07, 16.84], 0.92, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([34.07, -16.38], [34.07, 16.84], 0.08, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([34.07, -16.38], [34.07, 16.84], 0.25, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([34.07, -16.38], [34.07, 16.84], 0.42, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([34.07, -16.38], [34.07, 16.84], 0.58, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([34.07, -16.38], [34.07, 16.84], 0.75, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([34.07, -16.38], [34.07, 16.84], 0.92, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([34.07, -16.38], [34.07, 16.84], 0.08, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([34.07, -16.38], [34.07, 16.84], 0.25, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([34.07, -16.38], [34.07, 16.84], 0.42, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([34.07, -16.38], [34.07, 16.84], 0.58, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([34.07, -16.38], [34.07, 16.84], 0.75, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([34.07, -16.38], [34.07, 16.84], 0.92, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.05, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.14, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.23, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.32, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.41, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.5, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.59, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.68, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.77, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.86, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.95, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.05, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.14, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.23, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.32, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.41, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.5, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.59, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.68, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.77, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.86, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.95, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.05, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.14, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.23, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.32, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.41, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.5, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.59, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.68, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.77, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.86, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([34.07, 16.84], [-23.85, 16.84], 0.95, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.08, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.25, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.42, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.58, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.75, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.92, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.08, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.25, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.42, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.58, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.75, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.92, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.08, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.25, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.42, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.58, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.75, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-23.85, 16.84], [-23.85, -16.38], 0.92, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-23.85, -16.38], [34.07, -16.38], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-23.85, -16.38], [34.07, -16.38], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-23.85, 34.07, -16.38, 16.84, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2+basement+attic; Overture h11 eave 11 ridge 16.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Boiler/portable excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
