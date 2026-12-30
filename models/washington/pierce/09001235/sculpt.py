#!/usr/bin/env python3
"""Blue Mouse Theatre — manual bespoke sculpt, pierce County WA.
S7: brick theatre hip/flat auditorium, bracketed hip 2-story lobby front, red brick stucco half-timber accent, concrete foundation. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 193f80bd-9bf0-427a-ad87-d475718dd9b8): 31.6x13.5 m in frame az 90.2,
area 427 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-122.4885311, 47.2716285]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'193f80bd-9bf0-427a-ad87-d475718dd9b8','version':1,
  'outline':[[-122.4883229,47.2715668],[-122.4883224,47.2716894],[-122.4887393,47.2716901],[-122.4887398,47.2715675],[-122.4883229,47.2715668]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '09001235'; GERS = '193f80bd-9bf0-427a-ad87-d475718dd9b8'; NAME = 'Blue Mouse Theatre'
AZ = 90.2  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -15.78, 15.78, -6.75, 6.75  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.hip_roof(-15.78, 15.78, -6.75, 6.75, 7.6, 10.2, inset=5.67, over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 2.4, 0.35, 3.23, mullions=3)  # storefront bay
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(13.26, 5.4, 9.0, 11.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 10.2,
             "heightNote": 'Eave 7.6m ridge 10.2m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4885311, 47.2716285], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.6m ridge 10.2m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
