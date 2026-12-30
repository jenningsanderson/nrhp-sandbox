#!/usr/bin/env python3
"""Ebenezer Congregational Church (100002940) — manual bespoke sculpt, mason County WA.
S7 (photos not digitized): single-story wood frame Gothic Revival church 30x22 ft, concrete foundation, drop shiplap siding, cedar-shingle gable roof flared eaves, SE corner steeple with shingle courses, open belfry dentil frieze + pyramidal roof, ten cottage 3-over-1 windows, decorative gable truss. Text-only label.
Footprint (Overture 2026-12-16.0, GERS 5d6aed33-8391-438d-9143-a20797b96a6a): 9.2x6.8 m in frame az 90,
area 132 m2, fill 0.59; sculpt origin = footprint vertex-mean
anchor [-122.8285068, 47.3840182]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'5d6aed33-8391-438d-9143-a20797b96a6a','version':2,
  'outline':[[-122.8285303,47.384023],[-122.8285536,47.3839741],[-122.8284356,47.3839466],[-122.8283861,47.3840452],[-122.8285562,47.3840844],[-122.8285793,47.3840358],[-122.8285303,47.384023]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100002940'; GERS = '5d6aed33-8391-438d-9143-a20797b96a6a'; NAME = 'Ebenezer Congregational Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -4.6, 4.6, -3.4, 3.4  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 0.9, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-4.6, 4.6, -3.4, 3.4, 4.2, 6.8, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.9, 1.26, 3.44, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.9, 1.26, 3.44, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.9, 1.26, 3.44, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.9, 1.26, 3.44, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): SE corner steeple, open belfry, pyramidal roof (S7)
    f.walls_rect(2.76, 4.78, -5.03, -2.86, 7.6)
    f.hip_roof(2.76, 4.78, -5.03, -2.86, 7.6, 10.4, inset=0.97, over=0.3)
    f.arch([2.76,-5.03], [4.78,-5.03], 0.5, 0.8, 5.4, 7.2)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.4, 0.34, 0.28, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.2, "totalHeightM": 6.8,
             "heightNote": 'Eave 4.2m, ridge 6.8m, steeple 10.4m inferred; Overture height 3.73m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.8285068, 47.3840182], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.2m, ridge 6.8m, steeple 10.4m inferred; Overture height 3.73m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
