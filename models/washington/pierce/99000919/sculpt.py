#!/usr/bin/env python3
"""Annobee Apartments — manual bespoke sculpt, pierce County WA.
S7: Italianate brick veneer apartments 3 stories+basement, stucco base brick quoins sheet-metal cornice, symmetrical facade double-hung. Photo: long brick block.
Footprint (Overture 2026-12-16.0, GERS f9555165-082f-4582-b150-7b2c89f951e5): 40.0x22.0 m in frame az 90,
area 987 m2, fill 0.55; sculpt origin = footprint vertex-mean
anchor [-122.4540652, 47.2633682]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f9555165-082f-4582-b150-7b2c89f951e5','version':2,
  'outline':[[-122.4543293,47.2632663],[-122.4540108,47.2631654],[-122.4538012,47.2634702],[-122.4541197,47.2635711],[-122.4543293,47.2632663]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '99000919'; GERS = 'f9555165-082f-4582-b150-7b2c89f951e5'; NAME = 'Annobee Apartments'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.8)
    f.walls_rect(X0, X1, Y0, Y1, 1.8, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-20, 20, -11, 11, 11.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.25, 11.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.18, 3.23, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.11, 7.16, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 9.05, 11.09, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.18, 3.23, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.11, 7.16, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 9.05, 11.09, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.18, 3.23, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.11, 7.16, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 9.05, 11.09, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.18, 3.23, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.11, 7.16, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 9.05, 11.09, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.8, 5.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.4, 8.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.8, "totalHeightM": 11.8,
             "heightNote": 'Parapet 11.8m; Overture h 10.15m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4540652, 47.2633682], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.8m; Overture h 10.15m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
