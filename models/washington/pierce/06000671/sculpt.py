#!/usr/bin/env python3
"""National Bank of Tacoma — manual bespoke sculpt, pierce County WA.
S7: Italian Renaissance bank 3 stories+basement 50x120ft granite base Wilkeson sandstone concrete. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 8e40b71d-e12d-45d8-a69c-54de2c61b2ba): 36.6x15.2 m in frame az 90,
area 3408 m2, fill 0.71; sculpt origin = footprint vertex-mean
anchor [-122.4380892, 47.2529103]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'8e40b71d-e12d-45d8-a69c-54de2c61b2ba','version':2,
  'outline':[[-122.4379331,47.2533494],[-122.4384164,47.2532969],[-122.4382454,47.2524711],[-122.4377621,47.2525237],[-122.4379331,47.2533494]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '06000671'; GERS = '8e40b71d-e12d-45d8-a69c-54de2c61b2ba'; NAME = 'National Bank of Tacoma'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -18.3, 18.3, -7.6, 7.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 13.4)
    f.walls_rect(X0, X1, Y0, Y1, 2.4, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-18.3, 18.3, -7.6, 7.6, 13.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.85, 13.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 3 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.4, 0.35, 3.8, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 1.3, 5.81, 8.13, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.3, 10.27, 12.6, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.3, 0.35, 3.8, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.3, 5.81, 8.13, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.3, 10.27, 12.6, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.3, 0.35, 3.8, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.3, 5.81, 8.13, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.3, 10.27, 12.6, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.3, 0.35, 3.8, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.3, 5.81, 8.13, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.3, 10.27, 12.6, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 6.4, 6.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.0, 10.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.74, 0.64, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 13.4, "totalHeightM": 13.4,
             "heightNote": 'Parapet 13.4m; Overture h 18.8m merged.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4380892, 47.2529103], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 13.4m; Overture h 18.8m merged.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
