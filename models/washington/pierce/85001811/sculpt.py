#!/usr/bin/env python3
"""Pythian Temple — manual bespoke sculpt, pierce County WA.
Photo: Pythian Temple ornate 4-story masonry arched windows storefront. S7 cached.
Footprint (Overture 2026-12-16.0, GERS c7fac7cb-e59c-464f-948f-38128b6bafce): 28.0x18.0 m in frame az 90,
area 545 m2, fill 0.7; sculpt origin = footprint vertex-mean
anchor [-122.4407758, 47.2543583]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'c7fac7cb-e59c-464f-948f-38128b6bafce','version':1,
  'outline':[[-122.4410243,47.254402],[-122.4409927,47.2542651],[-122.4405273,47.2543146],[-122.4405589,47.2544515],[-122.4410243,47.254402]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '85001811'; GERS = 'c7fac7cb-e59c-464f-948f-38128b6bafce'; NAME = 'Pythian Temple'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14, 14, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 15.6)
    f.flat_roof(-14, 14, -9, 9, 15.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.05, 15.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 4 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.6, 0.35, 3.31, mullions=3)  # storefront bay
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 5.07, 7.1)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 8.97, 11.0)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 12.87, 14.9)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.31)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 5.07, 7.1)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 8.97, 11.0)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 12.87, 14.9)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.31)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 5.07, 7.1)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 8.97, 11.0)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 12.87, 14.9)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.31)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 5.07, 7.1)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 8.97, 11.0)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 12.87, 14.9)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.4, 8.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.0, 12.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.62, 0.5, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 15.6, "totalHeightM": 15.6,
             "heightNote": 'Parapet 15.6m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4407758, 47.2543583], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 15.6m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
