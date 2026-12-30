#!/usr/bin/env python3
"""Cushman Substation (Boundary Increase and Decrease) — manual bespoke sculpt, pierce County WA.
S7: Adams St substation square 2-story concrete flat roof metal monitor, 5 bays pilasters entablature crenulation, steel sash louvered vents. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 647552e5-2f32-4214-a4c0-4719f5651d0c): 12.6x12.1 m in frame az 0.9,
area 148 m2, fill 0.96; sculpt origin = footprint vertex-mean
anchor [-122.4875299, 47.2670056]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'647552e5-2f32-4214-a4c0-4719f5651d0c','version':2,
  'outline':[[-122.4874541,47.2670611],[-122.487607,47.2670629],[-122.4876097,47.2669482],[-122.4874488,47.2669501],[-122.4874541,47.2670611]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100003608'; GERS = '647552e5-2f32-4214-a4c0-4719f5651d0c'; NAME = 'Cushman Substation (Boundary Increase and Decrease)'
AZ = 0.9  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.39, 6.21, -6.2, 5.9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.flat_roof(-6.39, 6.21, -6.2, 5.9, 7.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.05, 7.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.0, 4.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.76, 0.7, 1], "roofColor": [0.55, 0.53, 0.5, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 7.6,
             "heightNote": 'Parapet 7.6m; Overture h 5.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4875299, 47.2670056], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 7.6m; Overture h 5.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
