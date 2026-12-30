#!/usr/bin/env python3
"""Ferry County Courthouse — manual bespoke sculpt, ferry County WA.
S7 text-only: PWA Art Moderne poured concrete 2-story raised basement, projecting entry pilasters transom, three window bands, recessed panels, winged-sun motifs, 1973 rear addition.
Footprint (Overture 2026-12-16.0, GERS a5d9e823-3785-4e9d-8cbb-6221f07b042a): 26.0x18.0 m in frame az 90,
area 576 m2, fill 0.8; sculpt origin = footprint vertex-mean
anchor [-118.7343001, 48.6493544]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a5d9e823-3785-4e9d-8cbb-6221f07b042a','version':2,
  'outline':[[-118.7343224,48.6493493],[-118.7344068,48.6493435],[-118.734385,48.6492052],[-118.7340877,48.6492255],[-118.7341284,48.6494846],[-118.7343784,48.6494675],[-118.7343644,48.6493785],[-118.7343274,48.649381],[-118.7343224,48.6493493]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100002404'; GERS = 'a5d9e823-3785-4e9d-8cbb-6221f07b042a'; NAME = 'Ferry County Courthouse'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13, 13, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 10.6)
    f.walls_rect(X0, X1, Y0, Y1, 2.6, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(-11.7, 11.7, 8.64, 14.4, 6.0)  # 1973 rear addition
    f.flat_roof(-11.7, 11.7, 8.64, 14.4, 6.0)
    f.flat_roof(-13, 13, -9, 9, 10.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.05, 10.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 3 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.06, 2.9, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.59, 6.43, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.13, 9.96, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.06, 2.9, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.59, 6.43, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.13, 9.96, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.06, 2.9, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.59, 6.43, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.13, 9.96, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.06, 2.9, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.59, 6.43, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.13, 9.96, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=1.4, h1=4.4, double=True, transom=True)
    f.steps([X0,Y0], [X1,Y0], 0.5, w=2.0, top=1.4, n=3)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.4, 5.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.6, 8.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.74, 0.66, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 10.6, "totalHeightM": 10.6,
             "heightNote": 'Parapet 10.6m; Overture h 6.73m rejected low.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.7343001, 48.6493544], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 10.6m; Overture h 6.73m rejected low.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
