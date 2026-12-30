#!/usr/bin/env python3
"""Washington Building — manual bespoke sculpt, pierce County WA.
S7: 17-story Beaux Arts Washington Building 75x120ft granite base cream terra cotta penthouse. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 49552723-5c67-48c5-b6c2-e76bbf225c92): 36.6x22.8 m in frame az 90,
area 846 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4382477, 47.2536482]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'49552723-5c67-48c5-b6c2-e76bbf225c92','version':1,
  'outline':[[-122.4380259,47.2537755],[-122.4385172,47.2537218],[-122.4384696,47.2535209],[-122.4379782,47.2535745],[-122.4380259,47.2537755]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '09000508'; GERS = '49552723-5c67-48c5-b6c2-e76bbf225c92'; NAME = 'Washington Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -18.3, 18.3, -11.4, 11.4  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 54.0)
    f.walls_rect(X0, X1, Y0, Y1, 7.0, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-18.3, 18.3, -11.4, 11.4, 54.0)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 53.45, 54.0, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 17 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 51.78, 53.43, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 51.78, 53.43, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 51.78, 53.43, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 51.78, 53.43, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -10.0, 10.0, -7.0, 7.0, 54.0, 58.0)  # penthouse S7
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 14.0, 14.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 28.0, 28.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 42.0, 42.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.78, 0.68, 1], "roofColor": [0.45, 0.43, 0.4, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 54.0, "totalHeightM": 54.0,
             "heightNote": 'Parapet 54m penthouse 58m 17 stories S7.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4382477, 47.2536482], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 54m penthouse 58m 17 stories S7.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
