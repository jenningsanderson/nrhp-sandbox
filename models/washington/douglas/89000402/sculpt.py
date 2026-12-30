#!/usr/bin/env python3
"""Smith Hospital and Douglas County Press Building — manual bespoke sculpt, douglas County WA.
S7: 1-story three-part brick complex; hospital 30x30ft hip roof arched windows round-arch entry 1913 corbelled cornice; press storefront display bays; annex arched windows. Photo: brick hospital arch entry + storefront.
Footprint (Overture 2026-12-16.0, GERS 3077609b-42b6-46ca-9d52-998c5ee45390): 36.2x15.3 m in frame az 90.6,
area 474 m2, fill 0.84; sculpt origin = footprint vertex-mean
anchor [-120.0710344, 47.6480965]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'3077609b-42b6-46ca-9d52-998c5ee45390','version':2,
  'outline':[[-120.0712988,47.6480345],[-120.0709916,47.6480321],[-120.0709907,47.6480863],[-120.0708152,47.648085],[-120.0708138,47.6481688],[-120.0712965,47.6481725],[-120.0712988,47.6480345]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '89000402'; GERS = '3077609b-42b6-46ca-9d52-998c5ee45390'; NAME = 'Smith Hospital and Douglas County Press Building'
AZ = 90.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -19.79, 16.41, -7.12, 8.18  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.8)
    f.hip_roof(-19.79, 16.41, -7.12, 8.18, 4.8, 6.4, inset=6.43, over=0.35)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.25, 4.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.0, 1.44, 3.94)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.0, 1.44, 3.94)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.0, 1.44, 3.94)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.0, 1.44, 3.94)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("trim", 4.0, 15.0, Y0-0.15, Y0+0.15, 0.3, 3.4)  # press storefront panel read
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.38, 0.3, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.8, "totalHeightM": 6.4,
             "heightNote": 'Eave 4.8m hip 6.4m; Overture h 4.58m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-120.0710344, 47.6480965], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.8m hip 6.4m; Overture h 4.58m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
