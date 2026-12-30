#!/usr/bin/env python3
"""Ansorge Hotel — manual bespoke sculpt, ferry County WA.
S7: rectangular 2-story wood hotel, corner window bays + central balcony projecting from parapet shed roof, entablature at 2nd floor, rubble foundation. Photo: pale block corner bays balcony storefronts.
Footprint (Overture 2026-12-16.0, GERS c724f84a-3386-45e2-a8fe-9a2a82c20c51): 16.0x12.0 m in frame az 90,
area 245 m2, fill 0.59; sculpt origin = footprint vertex-mean
anchor [-118.5987556, 48.8836993]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'c724f84a-3386-45e2-a8fe-9a2a82c20c51','version':4,
  'outline':[[-118.5987978,48.8837972],[-118.5988868,48.8836455],[-118.5987134,48.8836015],[-118.5986244,48.8837531],[-118.5987978,48.8837972]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '79002530'; GERS = 'c724f84a-3386-45e2-a8fe-9a2a82c20c51'; NAME = 'Ansorge Hotel'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.4)
    f.flat_roof(-8, 8, -6, 6, 7.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 6.85, 7.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 4 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 0.35, 3.15, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.15, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.15, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.15, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.81, 6.73, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for bx in (-6.8, 6.8):
        f.box("wall", bx-1.1, bx+1.1, Y0-0.9, Y0+0.2, 3.8, 7.4)  # corner window bays
    f.box("trim", -1.8, 1.8, Y0-1.0, Y0, 3.7, 3.95)  # central balcony
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.8, 4.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.78, 0.72, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.4, "totalHeightM": 7.4,
             "heightNote": 'Parapet 7.4m photo; Overture h 3.47m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.5987556, 48.8836993], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 7.4m photo; Overture h 3.47m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
