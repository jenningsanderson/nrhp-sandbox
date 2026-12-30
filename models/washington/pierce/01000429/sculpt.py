#!/usr/bin/env python3
"""Nisqually Power Substation — manual bespoke sculpt, pierce County WA.
Photo: brick substation 2 stories stone base large industrial sash flat roof cornice. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 51e68213-e7f4-4b5c-8d75-7079d71cc6df): 40.0x18.0 m in frame az 90,
area 1218 m2, fill 0.7; sculpt origin = footprint vertex-mean
anchor [-122.4371992, 47.2391304]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'51e68213-e7f4-4b5c-8d75-7079d71cc6df','version':2,
  'outline':[[-122.4369963,47.2389044],[-122.4371077,47.2393877],[-122.437402,47.2393565],[-122.4372908,47.2388731],[-122.4369963,47.2389044]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '01000429'; GERS = '51e68213-e7f4-4b5c-8d75-7079d71cc6df'; NAME = 'Nisqually Power Substation'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 9.8)
    f.walls_rect(X0, X1, Y0, Y1, 2.6, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-20, 20, -9, 9, 9.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 9.25, 9.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 8 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.8, 1.47, 4.02, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.8, 6.37, 8.92, mullions=2)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.8, 1.47, 4.02, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.8, 6.37, 8.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.8, 1.47, 4.02, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.8, 6.37, 8.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.8, 1.47, 4.02, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.8, 6.37, 8.92, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.6, 5.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.44, 0.36, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 9.8, "totalHeightM": 9.8,
             "heightNote": 'Parapet 9.8m; Overture h 8.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4371992, 47.2391304], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 9.8m; Overture h 8.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
