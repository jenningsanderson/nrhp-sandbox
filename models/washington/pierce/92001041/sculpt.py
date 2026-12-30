#!/usr/bin/env python3
"""Rialto Theater — manual bespoke sculpt, pierce County WA.
Photo: Rialto curved corner lobby marquee arched openings long auditorium wall. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 3dec943a-1bb0-4cd5-8e75-00c59fce8e48): 48.0x26.0 m in frame az 90,
area 1528 m2, fill 0.63; sculpt origin = footprint vertex-mean
anchor [-122.4408945, 47.2550368]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'3dec943a-1bb0-4cd5-8e75-00c59fce8e48','version':2,
  'outline':[[-122.4409229,47.2551572],[-122.4412094,47.2551339],[-122.4411075,47.254671],[-122.4406307,47.2547162],[-122.4406094,47.2547182],[-122.4408874,47.2550917],[-122.440882,47.2551079],[-122.4408823,47.2551302],[-122.4408881,47.2551423],[-122.4408934,47.2551479],[-122.4408995,47.2551519],[-122.4409051,47.2551543],[-122.4409113,47.255156],[-122.4409229,47.2551572]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '92001041'; GERS = '3dec943a-1bb0-4cd5-8e75-00c59fce8e48'; NAME = 'Rialto Theater'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -24, 24, -13, 13  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.4)
    f.flat_roof(-24, 24, -13, 13, 11.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.85, 11.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 3 bays x 2 floor(s), sides 9 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 2.8, 0.35, 4.84, mullions=3)  # storefront bay
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 7.41, 10.37)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 0.35, 4.84)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 7.41, 10.37)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 0.35, 4.84)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 7.41, 10.37)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 0.35, 4.84)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 7.41, 10.37)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(X0+1.0, 0, 0, 12.8, r=6.0, mat="wall", seg=14)  # curved corner lobby photo
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.74, 0.64, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.4, "totalHeightM": 11.4,
             "heightNote": 'Parapet 11.4m; Overture h 11.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4408945, 47.2550368], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.4m; Overture h 11.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
