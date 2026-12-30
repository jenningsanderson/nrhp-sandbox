#!/usr/bin/env python3
"""FIREBOAT NO.1 — manual bespoke sculpt, pierce County WA.
Photo: fireboat vessel hull cabin mast monitors. Object not building.
Footprint (Overture 2026-12-16.0, GERS 5d959a44-df55-49a7-816f-1695192331e1): 22.0x6.4 m in frame az 90,
area 132 m2, fill 0.31; sculpt origin = footprint vertex-mean
anchor [-122.4806011, 47.2822889]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'5d959a44-df55-49a7-816f-1695192331e1','version':1,
  'outline':[[-122.4807046,47.2822124],[-122.4807054,47.2822034],[-122.4806989,47.2822028],[-122.4806773,47.2822086],[-122.480651,47.2822198],[-122.4806297,47.282231],[-122.4805987,47.2822492],[-122.4805276,47.2823055],[-122.4804609,47.2823721],[-122.480455,47.2823935],[-122.48047,47.2824048],[-122.4804883,47.2824048],[-122.4805573,47.2823603],[-122.4806123,47.2823199],[-122.480637,47.2822999],[-122.480658,47.2822796],[-122.4806871,47.2822435],[-122.4807046,47.2822124]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '83004254'; GERS = '5d959a44-df55-49a7-816f-1695192331e1'; NAME = 'FIREBOAT NO.1'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11, 11, -3.2, 3.2  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 2.6)
    f.flat_roof(-11, 11, -3.2, 3.2, 2.6)
    # openings: front 5 bays x 1 floor(s), sides 1 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.5]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.5]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.78, 2.13, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("trim", -7.0, -2.0, -2.4, 2.4, 2.6, 5.2)  # cabin/superstructure
    f.box("accent", 2.0, 2.5, -0.3, 0.3, 2.6, 10.5)  # mast
    f.box("trim", 8.0, 11.5, -1.2, 1.2, 0.4, 2.2)  # bow
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.3, 0.32, 0.34, 1], "roofColor": [0.25, 0.25, 0.25, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 2.6, "totalHeightM": 2.6,
             "heightNote": 'Hull/cabin/mast inferred photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4806011, 47.2822889], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Hull/cabin/mast inferred photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
