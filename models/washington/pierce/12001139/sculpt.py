#!/usr/bin/env python3
"""Puyallup Fish Hatchery — manual bespoke sculpt, pierce County WA.
S7: hatchery 7316sf 2-story central core projecting 12ft, 1-story brick wings flat roof wide eaves multi-pane blue glass, concrete. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS db7538bf-920d-44f3-b9d9-f53d24af8cc1): 15.7x9.5 m in frame az 89.6,
area 148 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-122.3141157, 47.1821053]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'db7538bf-920d-44f3-b9d9-f53d24af8cc1','version':2,
  'outline':[[-122.3140123,47.1820627],[-122.3140127,47.1821484],[-122.3142192,47.1821479],[-122.3142188,47.1820623],[-122.3140123,47.1820627]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '12001139'; GERS = 'db7538bf-920d-44f3-b9d9-f53d24af8cc1'; NAME = 'Puyallup Fish Hatchery'
AZ = 89.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.83, 7.83, -4.75, 4.75  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.8)
    f.flat_roof(-7.83, 7.83, -4.75, 4.75, 3.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.25, 3.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.6, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.6, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.6, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.6, 1.14, 3.12, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -4.5, 4.5, Y0-3.6, Y0+1.0, 0, 7.4)  # 2-story central core projecting 12ft
    f.box("trim", -4.8, 4.8, Y0-3.9, Y0+1.2, 7.4, 7.9)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.48, 0.4, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.8, "totalHeightM": 3.8,
             "heightNote": 'Wings 3.8m core 7.9m; Overture h 4.9m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.3141157, 47.1821053], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Wings 3.8m core 7.9m; Overture h 4.9m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
