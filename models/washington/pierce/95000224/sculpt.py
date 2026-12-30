#!/usr/bin/env python3
"""House at 708--710 South 8th Street — manual bespoke sculpt, pierce County WA.
Photo: large 2-story duplex hip roof porch bays. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 6013485a-7b7f-4c85-82cd-19af9d34cd24): 26.0x14.0 m in frame az 90,
area 621 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4491642, 47.2551728]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'6013485a-7b7f-4c85-82cd-19af9d34cd24','version':2,
  'outline':[[-122.4489785,47.2552068],[-122.4490096,47.2553508],[-122.4493922,47.2553125],[-122.449361,47.2551679],[-122.4493029,47.2551737],[-122.4492938,47.2551317],[-122.4492835,47.2551328],[-122.4492795,47.2551141],[-122.4492606,47.255116],[-122.449259,47.2551084],[-122.4490345,47.2551309],[-122.4490357,47.2551365],[-122.4490122,47.2551388],[-122.4490197,47.2551735],[-122.4490491,47.2551706],[-122.4490552,47.2551991],[-122.4489785,47.2552068]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000224'; GERS = '6013485a-7b7f-4c85-82cd-19af9d34cd24'; NAME = 'House at 708--710 South 8th Street'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13, 13, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.0)
    f.hip_roof(-13, 13, -7, 7, 7.0, 9.2, inset=5.88, over=0.35)
    # openings: front 6 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.55, 6.37, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -11.7, 2.6, -10.36, -7.0, 0, 0.5)
    f.shed_roof(-11.7, 2.6, -10.36, -7.0, 3.4, 4.1, low_side='y0', over=0.25)
    f.column(-11.7, -10.11, 0.5, 3.4, r=0.11)
    f.column(-6.93, -10.11, 0.5, 3.4, r=0.11)
    f.column(-2.17, -10.11, 0.5, 3.4, r=0.11)
    f.column(2.6, -10.11, 0.5, 3.4, r=0.11)
    f.chimney(7.8, 0.0, 8.0, 10.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.54, 0.44, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.0, "totalHeightM": 9.2,
             "heightNote": 'Eave 7.0m ridge 9.2m; Overture h 9.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4491642, 47.2551728], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.0m ridge 9.2m; Overture h 9.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
