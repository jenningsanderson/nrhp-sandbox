#!/usr/bin/env python3
"""Masonic Temple Building--Temple Theater — manual bespoke sculpt, pierce County WA.
S7 cached; photo interior only. Masonic Temple/theatre large masonry block inferred from name/footprint labelled.
Footprint (Overture 2026-12-16.0, GERS f35e719d-9abe-40dc-a02f-a207eff4e567): 50.0x32.0 m in frame az 90,
area 1935 m2, fill 0.57; sculpt origin = footprint vertex-mean
anchor [-122.4456556, 47.2626317]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f35e719d-9abe-40dc-a02f-a207eff4e567','version':1,
  'outline':[[-122.4452727,47.2626136],[-122.4455717,47.2630395],[-122.4458738,47.2629418],[-122.4458082,47.2628484],[-122.4459482,47.2628032],[-122.4458727,47.2626957],[-122.4458907,47.2626899],[-122.44582,47.2625892],[-122.445803,47.2625947],[-122.4457218,47.262479],[-122.4457678,47.2624366],[-122.4456891,47.2624325],[-122.4455299,47.262484],[-122.4455577,47.2625236],[-122.4455052,47.2625405],[-122.4454839,47.2625102],[-122.445332,47.2625594],[-122.4453521,47.2625879],[-122.4452727,47.2626136]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '93000357'; GERS = 'f35e719d-9abe-40dc-a02f-a207eff4e567'; NAME = 'Masonic Temple Building--Temple Theater'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -25, 25, -16, 16  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 16.5)
    f.flat_roof(-25, 25, -16, 16, 16.5)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.95, 16.5, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 4 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.6, 0.35, 3.51, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 5.36, 7.51, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 9.49, 11.63, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 13.61, 15.76, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 0.35, 3.51, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 5.36, 7.51, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 9.49, 11.63, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 13.61, 15.76, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 0.35, 3.51, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 5.36, 7.51, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 9.49, 11.63, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 13.61, 15.76, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 0.35, 3.51, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 5.36, 7.51, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 9.49, 11.63, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 13.61, 15.76, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.6, 8.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.6, 12.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.64, 0.54, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 16.5, "totalHeightM": 16.5,
             "heightNote": 'Parapet 16.5m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4456556, 47.2626317], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 16.5m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
