#!/usr/bin/env python3
"""Kennewick Fruit & Produce Company Building — manual bespoke sculpt, benton County WA.
NOT DIGITIZED. Footprint long warehouse 36x16m, brick commercial form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS bc5f0847-9bc4-48d8-86f7-30d5ca70bcf8): 36.3x15.5 m in frame az 0.3,
area 532 m2, fill 0.93; sculpt origin = footprint vertex-mean
anchor [-119.1208007, 46.2099014]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'bc5f0847-9bc4-48d8-86f7-30d5ca70bcf8','version':2,
  'outline':[[-119.1206979,46.210042],[-119.120899,46.2100734],[-119.120902,46.2097457],[-119.1207038,46.2097444],[-119.1206979,46.210042]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100011980'; GERS = 'bc5f0847-9bc4-48d8-86f7-30d5ca70bcf8'; NAME = 'Kennewick Fruit & Produce Company Building'
AZ = 0.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -17.36, 18.96, -7.81, 7.7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.flat_roof(-17.36, 18.96, -7.81, 7.7, 6.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.85, 6.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.4, 0.35, 5.44, mullions=3)  # storefront bay
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 5.44, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 5.44, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 5.44, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.44, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 6.4,
             "heightNote": 'Parapet 6.4m; Overture h 5.91m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.1208007, 46.2099014], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 6.4m; Overture h 5.91m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
