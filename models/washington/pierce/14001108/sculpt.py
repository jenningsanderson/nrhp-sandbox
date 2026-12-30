#!/usr/bin/env python3
"""Cushman Substation — manual bespoke sculpt, pierce County WA.
S7: board-formed concrete Classical substation 3 stories+basement 7x4 bays shallow gable behind parapet, entablature pilasters, metal sash 24-light banks, temple entry south. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 28985b79-a1c7-453f-939d-4b5c2d179da7): 39.5x23.1 m in frame az 89.9,
area 911 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-122.4867486, 47.2666763]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'28985b79-a1c7-453f-939d-4b5c2d179da7','version':2,
  'outline':[[-122.4864877,47.2667813],[-122.4870107,47.26678],[-122.4870096,47.2665714],[-122.4864866,47.2665726],[-122.4864877,47.2667813]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '14001108'; GERS = '28985b79-a1c7-453f-939d-4b5c2d179da7'; NAME = 'Cushman Substation'
AZ = 89.9  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -19.77, 19.77, -11.55, 11.55  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.4)
    f.gable_roof(-19.77, 19.77, -11.55, 11.55, 11.4, 12.6, axis='x', over=0.35)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.85, 11.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 3 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 4.94, 6.92, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 2.2, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 2.2, 4.94, 6.92, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 2.2, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 2.2, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 2.2, 4.94, 6.92, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 2.2, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 2.2, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 2.2, 4.94, 6.92, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 2.2, 8.74, 10.72, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.0, 4.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.8, 8.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.76, 0.7, 1], "roofColor": [0.55, 0.53, 0.5, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.4, "totalHeightM": 12.6,
             "heightNote": 'Eave 11.4m; Overture h 8.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4867486, 47.2666763], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 11.4m; Overture h 8.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
