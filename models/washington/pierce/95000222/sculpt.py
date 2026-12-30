#!/usr/bin/env python3
"""Building at 1602 South G Street — manual bespoke sculpt, pierce County WA.
S7: 2-story wood Stick corner store+apartments, storefront large panes, overhanging box bays bracketed pent roof weatherboard. Photo matches.
Footprint (Overture 2026-12-16.0, GERS 328f3b37-4117-4120-b95f-9ec6bae8b992): 14.0x7.9 m in frame az 81.8,
area 110 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4450075, 47.24722]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'328f3b37-4117-4120-b95f-9ec6bae8b992','version':2,
  'outline':[[-122.4449243,47.2472646],[-122.4451065,47.2472458],[-122.4450906,47.2471753],[-122.4449085,47.2471941],[-122.4449243,47.2472646]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000222'; GERS = '328f3b37-4117-4120-b95f-9ec6bae8b992'; NAME = 'Building at 1602 South G Street'
AZ = 81.8  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.01, 7.01, -3.95, 3.95  # footprint bounds in local frame, m
POLY = [[6.94, 3.95], [-7.01, 3.95], [-6.94, -3.95], [7.01, -3.95]]  # actual footprint ring in local frame (fill 0.74)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.6)
    f.flat_roof(-7.01, 7.01, -3.95, 3.95, 6.6)
    # openings: front 4 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 0.35, 2.8, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 2.8, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 2.8, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 2.8, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for bx in (-5.5,5.5):
        f.box("wall", bx-1.0, bx+1.0, Y0-0.8, Y0+0.1, 3.6, 6.4)  # box bays
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.6, 3.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.78, 0.68, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.6, "totalHeightM": 6.6,
             "heightNote": 'Parapet 6.6m; Overture h 4.62m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4450075, 47.24722], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 6.6m; Overture h 4.62m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
