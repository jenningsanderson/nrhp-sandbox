#!/usr/bin/env python3
"""Douglas County Courthouse — manual bespoke sculpt, douglas County WA.
S7: 2-story brick stone foundation daylight basement, bellcast hip roof, stepped parapet gable wings, square entrance tower Romanesque arch, tower shaft corbeling elliptical windows open balcony octagonal spire flagpole. Photo: tower/spire behind trees + annex.
Footprint (Overture 2026-12-16.0, GERS a2abb754-9f35-4c36-a9ff-9983548d4b87): 28.0x22.0 m in frame az 90,
area 1716 m2, fill 0.67; sculpt origin = footprint vertex-mean
anchor [-120.0678997, 47.6460524]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a2abb754-9f35-4c36-a9ff-9983548d4b87','version':2,
  'outline':[[-120.0678488,47.64625],[-120.0681589,47.6462494],[-120.0681581,47.6460304],[-120.0680538,47.6460306],[-120.0680536,47.6459815],[-120.0681473,47.6459814],[-120.0681464,47.6457402],[-120.067817,47.6457408],[-120.0678179,47.6459926],[-120.0679362,47.6459924],[-120.0679363,47.6460272],[-120.0677865,47.6460275],[-120.0677866,47.6460564],[-120.0675536,47.6460568],[-120.0675543,47.6462461],[-120.0677961,47.6462457],[-120.0677957,47.6461474],[-120.0678484,47.6461473],[-120.0678488,47.64625]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '75001849'; GERS = 'a2abb754-9f35-4c36-a9ff-9983548d4b87'; NAME = 'Douglas County Courthouse'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14, 14, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 9.6)
    f.walls_rect(X0, X1, Y0, Y1, 2.2, mat="accent")  # raised foundation/base (evidence)
    f.hip_roof(-14, 14, -11, 11, 9.6, 13.4, inset=9.24, over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 1.44, 3.94)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 6.24, 8.74)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 1.44, 3.94)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 6.24, 8.74)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 1.44, 3.94)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 6.24, 8.74)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 1.44, 3.94)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 6.24, 8.74)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): square entrance tower octagonal bellcast spire balcony
    f.walls_rect(-2.24, 2.24, -14.08, -9.24, 14.8)
    f.cylinder(0.0, -11.66, 14.8, 19.6, r=1.88, mat="roof", seg=8, r_top=0.05)
    f.arch([-2.24,-14.08], [2.24,-14.08], 0.5, 0.8, 12.6, 14.4)  # belfry opening
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.8, 6.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.34, 0.32, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 9.6, "totalHeightM": 13.4,
             "heightNote": 'Eave 9.6m spire 19.6m photo; Overture h 6.34m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-120.0678997, 47.6460524], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 9.6m spire 19.6m photo; Overture h 6.34m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
