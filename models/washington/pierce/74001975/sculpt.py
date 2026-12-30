#!/usr/bin/env python3
"""Union Passenger Station — manual bespoke sculpt, pierce County WA.
Photo: Union Station brick Beaux Arts great copper dome arched entry/wings. S7 cached.
Footprint (Overture 2026-12-16.0, GERS c2cd9dfa-fe53-49d5-8175-dfb8037afe62): 72.0x40.0 m in frame az 90,
area 6233 m2, fill 0.65; sculpt origin = footprint vertex-mean
anchor [-122.4361372, 47.2462006]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'c2cd9dfa-fe53-49d5-8175-dfb8037afe62','version':2,
  'outline':[[-122.4361,47.2458485],[-122.4361169,47.2459202],[-122.4359854,47.2459347],[-122.4359691,47.2459388],[-122.4359405,47.2459521],[-122.4359194,47.2459708],[-122.4359124,47.2459816],[-122.4359062,47.2460048],[-122.4359111,47.2460282],[-122.4359264,47.2460493],[-122.4359375,47.2460584],[-122.4359654,47.2460724],[-122.4359814,47.246077],[-122.4360157,47.2460808],[-122.436033,47.2460799],[-122.4360887,47.2463016],[-122.4360011,47.2463148],[-122.4359675,47.2463263],[-122.4359379,47.246342],[-122.4359134,47.2463614],[-122.435895,47.2463837],[-122.4358835,47.246408],[-122.4358791,47.2464333],[-122.4359016,47.2465455],[-122.4358583,47.2465502],[-122.4359594,47.2469803],[-122.4364903,47.2469228],[-122.4364872,47.2469096],[-122.4367299,47.2468832],[-122.4366234,47.2464305],[-122.4362267,47.2464735],[-122.4361776,47.2462649],[-122.4366667,47.2462118],[-122.4366378,47.2460887],[-122.4366663,47.2460856],[-122.4365968,47.2457903],[-122.4365546,47.2457949],[-122.4365239,47.2456648],[-122.4360847,47.2457124],[-122.4361163,47.2458467],[-122.4361,47.2458485]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '74001975'; GERS = 'c2cd9dfa-fe53-49d5-8175-dfb8037afe62'; NAME = 'Union Passenger Station'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -36, 36, -20, 20  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.6)
    f.flat_roof(-36, 36, -20, 20, 11.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.05, 11.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 2 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.5, 1.74, 4.76)
        f.arch([X0,Y0], [X1,Y0], t, 1.5, 7.54, 10.56)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.5, 1.74, 4.76)
        f.arch([X1,Y1], [X0,Y1], t, 1.5, 7.54, 10.56)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.5, 1.74, 4.76)
        f.arch([X1,Y0], [X1,Y1], t, 1.5, 7.54, 10.56)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.5, 1.74, 4.76)
        f.arch([X0,Y1], [X0,Y0], t, 1.5, 7.54, 10.56)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(0, 0, 11.6, 19.5, r=13.0, mat="roof", seg=20, r_top=1.2)  # copper dome photo
    f.cylinder(-30.0, 0, 0, 13.5, r=7.0, mat="wall", seg=14)  # arched entry rotunda
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 6.0, 6.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.48, 0.4, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.6, "totalHeightM": 11.6,
             "heightNote": 'Eave 11.6m dome 19.5m; Overture h 10.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4361372, 47.2462006], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 11.6m dome 19.5m; Overture h 10.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
