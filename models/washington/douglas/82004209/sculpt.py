#!/usr/bin/env python3
"""Lutheran St. Paul's Kirche — manual bespoke sculpt, douglas County WA.
S7: frame church projecting central bell tower/steeple, longitudinal plan steep gable returned eaves wood shingles. Photo: white church tall tiered steeple cross, arched windows, entry stairs.
Footprint (Overture 2026-12-16.0, GERS 12a6f574-a54c-4c56-9c11-1aab8e1c95c4): 22.0x9.2 m in frame az 90,
area 236 m2, fill 0.51; sculpt origin = footprint vertex-mean
anchor [-120.0048115, 47.6224009]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'12a6f574-a54c-4c56-9c11-1aab8e1c95c4','version':2,
  'outline':[[-120.0049108,47.6224871],[-120.0049733,47.6223983],[-120.0047121,47.6223148],[-120.0046496,47.6224036],[-120.0049108,47.6224871]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004209'; GERS = '12a6f574-a54c-4c56-9c11-1aab8e1c95c4'; NAME = "Lutheran St. Paul's Kirche"
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11, 11, -4.6, 4.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.2)
    f.gable_roof(-11, 11, -4.6, 4.6, 5.2, 8.8, axis='x', over=0.35)
    # openings: front 1 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.56, 4.26)
    for t in [0.14, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.56, 4.26)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.56, 4.26)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.56, 4.26)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=1.0, h1=3.4, double=False, transom=True)
    f.steps([X1,Y0], [X1,Y1], 0.5, w=2.0, top=1.0, n=3)
    # tower/belfry (evidence): projecting central bell tower steeple cross
    f.walls_rect(8.36, 12.32, -1.84, 1.84, 10.6)
    f.cylinder(10.34, 0.0, 10.6, 15.4, r=1.55, mat="roof", seg=8, r_top=0.05)
    f.arch([12.32,-1.84], [12.32,1.84], 0.5, 0.8, 8.4, 10.2)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.2, "totalHeightM": 8.8,
             "heightNote": 'Eave 5.2m steeple 15.4m photo; Overture h 4.99m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-120.0048115, 47.6224009], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.2m steeple 15.4m photo; Overture h 4.99m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
