#!/usr/bin/env python3
"""Munson, Herbert and Barbara House — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; mid-century house form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS 2d0baa5a-7ba6-45fe-8614-b92825392cb0): 20.0x14.0 m in frame az 90,
area 412 m2, fill 0.48; sculpt origin = footprint vertex-mean
anchor [-122.5329727, 47.1433271]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'2d0baa5a-7ba6-45fe-8614-b92825392cb0','version':2,
  'outline':[[-122.5329796,47.1433265],[-122.5328625,47.1432601],[-122.5327516,47.1433512],[-122.5329748,47.1434777],[-122.5331869,47.1433035],[-122.5330808,47.1432434],[-122.5329796,47.1433265]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100004345'; GERS = '2d0baa5a-7ba6-45fe-8614-b92825392cb0'; NAME = 'Munson, Herbert and Barbara House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10, 10, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.6)
    f.hip_roof(-10, 10, -7, 7, 3.6, 6.0, inset=5.88, over=0.35)
    # openings: front 5 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.5, 1.08, 2.95, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.5, 1.08, 2.95, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.5, 1.08, 2.95, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.5, 1.08, 2.95, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(0.0, 0.0, 4.8, 6.8, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.64, 0.54, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.6, "totalHeightM": 6.0,
             "heightNote": 'Eave 3.6m; Overture h 4.3m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5329727, 47.1433271], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.6m; Overture h 4.3m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
