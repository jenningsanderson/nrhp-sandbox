#!/usr/bin/env python3
"""Curran, Charles and Mary Louise, House — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; small house footprint 7.9x7.0m form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS 7c2cfd6e-80ca-4bce-8d72-7486f144fbb0): 7.5x6.2 m in frame az 98.5,
area 39 m2, fill 0.71; sculpt origin = footprint vertex-mean
anchor [-122.5608882, 47.2215985]. Front = s edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'7c2cfd6e-80ca-4bce-8d72-7486f144fbb0','version':1,
  'outline':[[-122.5609377,47.2215995],[-122.5609447,47.2215699],[-122.5608472,47.2215592],[-122.5608401,47.2215892],[-122.5608518,47.2215905],[-122.5608488,47.2216029],[-122.5608614,47.2216043],[-122.5608584,47.2216167],[-122.5609074,47.2216221],[-122.5609094,47.2216139],[-122.5609235,47.2216155],[-122.5609275,47.2215984],[-122.5609377,47.2215995]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '12000088'; GERS = '7c2cfd6e-80ca-4bce-8d72-7486f144fbb0'; NAME = 'Curran, Charles and Mary Louise, House'
AZ = 98.5  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -3.78, 3.71, -3.8, 2.35  # footprint bounds in local frame, m
POLY = [[-3.67, -0.45], [-3.78, -3.8], [3.7, -3.8], [3.71, -0.46], [2.8, -0.49], [2.89, 0.94], [1.89, 0.89], [1.88, 2.3], [-1.87, 2.35], [-1.83, 1.45], [-2.95, 1.48], [-2.97, -0.44]]  # actual footprint ring in local frame (fill 0.71)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 3.9)
    f.gable_roof(-3.78, 3.71, -3.8, 2.35, 3.9, 6.2, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -3.41, 3.34, -5.89, -3.8, 0, 0.4)
    f.shed_roof(-3.41, 3.34, -5.89, -3.8, 2.9, 3.6, low_side='y0', over=0.25)
    f.column(-3.41, -5.64, 0.4, 2.9, r=0.11)
    f.column(-1.16, -5.64, 0.4, 2.9, r=0.11)
    f.column(1.09, -5.64, 0.4, 2.9, r=0.11)
    f.column(3.34, -5.64, 0.4, 2.9, r=0.11)
    f.chimney(-0.03, -0.72, 5.0, 7.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.9, "totalHeightM": 6.2,
             "heightNote": 'Eave 3.9m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5608882, 47.2215985], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.9m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
