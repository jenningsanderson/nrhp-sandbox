#!/usr/bin/env python3
"""Yuncker, John F., House — manual bespoke sculpt, pierce County WA.
Photo: Yuncker Queen Anne front gable round window 2-level porch. S7 cached.
Footprint (Overture 2026-12-16.0, GERS e24d4946-d619-491b-bdcd-65f73ec78417): 15.3x8.6 m in frame az 81.3,
area 131 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4466827, 47.2581443]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'e24d4946-d619-491b-bdcd-65f73ec78417','version':2,
  'outline':[[-122.4465928,47.2581931],[-122.4467913,47.2581723],[-122.4467725,47.2580955],[-122.4465741,47.2581162],[-122.4465928,47.2581931]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '85001807'; GERS = 'e24d4946-d619-491b-bdcd-65f73ec78417'; NAME = 'Yuncker, John F., House'
AZ = 81.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.64, 7.64, -4.31, 4.31  # footprint bounds in local frame, m
POLY = [[7.54, 4.31], [-7.64, 4.31], [-7.54, -4.31], [7.64, -4.31]]  # actual footprint ring in local frame (fill 0.74)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.4)
    f.gable_roof(-7.64, 7.64, -4.31, 4.31, 6.4, 10.2, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.33, 7.33, -6.9, -4.31, 0, 0.6)
    f.shed_roof(-7.33, 7.33, -6.9, -4.31, 3.4, 4.1, low_side='y0', over=0.25)
    f.column(-7.33, -6.65, 0.6, 3.4, r=0.11)
    f.column(-3.67, -6.65, 0.6, 3.4, r=0.11)
    f.column(0.0, -6.65, 0.6, 3.4, r=0.11)
    f.column(3.67, -6.65, 0.6, 3.4, r=0.11)
    f.column(7.33, -6.65, 0.6, 3.4, r=0.11)
    f.chimney(4.89, 0.0, 9.0, 11.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.82, 0.74, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 10.2,
             "heightNote": 'Eave 6.4m ridge 10.2m; Overture h 5.9m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4466827, 47.2581443], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m ridge 10.2m; Overture h 5.9m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
