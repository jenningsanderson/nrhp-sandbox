#!/usr/bin/env python3
"""Garfield County Courthouse — manual bespoke sculpt, garfield County WA.
S7: two-story brick Victorian painted white, rusticated stone foundation, south front in thirds by two projecting towers, octagonal clock tower with arched windows/GARFIELD/convex pyramid roof/clock dormer, entrance porch 1901, belt courses, stepped medium hip roof, east gable dormer, chimney behind tower. Photo viewed.
Footprint (Overture 2026-12-16.0, GERS f14c5186-0e61-45ed-a938-9c22624d662e): 24.0x13.0 m in frame az 90,
area 205 m2, fill 0.59; sculpt origin = footprint vertex-mean
anchor [-117.6020477, 46.4749559]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f14c5186-0e61-45ed-a938-9c22624d662e','version':1,
  'outline':[[-117.6021212,46.474794],[-117.6020383,46.4747864],[-117.6019961,46.4750049],[-117.6019829,46.475073],[-117.6020658,46.4750806],[-117.6020821,46.4749964],[-117.6021212,46.474794]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '74001951'; GERS = 'f14c5186-0e61-45ed-a938-9c22624d662e'; NAME = 'Garfield County Courthouse'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12, 12, -6.5, 6.5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 8.6)
    f.walls_rect(X0, X1, Y0, Y1, 1.0, mat="accent")  # raised foundation/base (evidence)
    f.hip_roof(-12, 12, -6.5, 6.5, 8.6, 12.4, inset=5.46, over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.0, 1.29, 3.53, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.0, 5.59, 7.83, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.0, 1.29, 3.53, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.0, 5.59, 7.83, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.0, 1.29, 3.53, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.0, 5.59, 7.83, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.0, 1.29, 3.53, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.0, 5.59, 7.83, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): octagonal clock tower
    f.walls_rect(2.4, 6.24, -8.32, -3.9, 12.4)
    f.hip_roof(2.4, 6.24, -8.32, -3.9, 12.4, 15.6, inset=1.84, over=0.3)
    f.arch([2.4,-8.32], [6.24,-8.32], 0.5, 0.8, 10.2, 12.0)  # belfry opening
    f.chimney(4.32, 0.65, 11.2, 13.6, w=0.75)
    f.cylinder(-9.5, -6.0, 0, 9.6, r=1.7, mat="wall", seg=8)  # corner turret (photo)
    f.cylinder(-9.5, -6.0, 9.6, 12.8, r=1.95, mat="roof", seg=8, r_top=0.08)  # turret spire
    f.disc([X0,Y0],[X1,Y0],0.68,1.15,11.4,mat="trim",ring=True)  # clock face
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.4, 4.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.3, 0.28, 0.26, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 8.6, "totalHeightM": 12.4,
             "heightNote": 'Eave 8.6m, tower 15.6m photo proportion.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-117.6020477, 46.4749559], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 8.6m, tower 15.6m photo proportion.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
