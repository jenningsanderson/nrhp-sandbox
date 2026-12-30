#!/usr/bin/env python3
"""Mary Queen of Heaven Roman Catholic Church — manual bespoke sculpt, lincoln County WA.
S7: masonry Gothic Revival brick, arched fenestration, stout buttresses, engaged steeple wooden spire well above, stone foundation. Photo: brick nave, white spire tower, arched side windows, buttresses.
Footprint (Overture 2026-12-16.0, GERS e877aaf6-83aa-4aa8-aa95-a4365dbfe733): 26.0x9.6 m in frame az 90,
area 339 m2, fill 0.81; sculpt origin = footprint vertex-mean
anchor [-117.9759709, 47.3024711]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'e877aaf6-83aa-4aa8-aa95-a4365dbfe733','version':4,
  'outline':[[-117.9759232,47.3023507],[-117.9759253,47.3023706],[-117.9758709,47.3023733],[-117.9758963,47.3026085],[-117.9760297,47.3026019],[-117.9760252,47.3025603],[-117.9760599,47.3025585],[-117.9760369,47.302345],[-117.9759232,47.3023507]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '90000675'; GERS = 'e877aaf6-83aa-4aa8-aa95-a4365dbfe733'; NAME = 'Mary Queen of Heaven Roman Catholic Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13, 13, -4.8, 4.8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.walls_rect(X0, X1, Y0, Y1, 1.0, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-13, 13, -4.8, 4.8, 6.4, 10.2, axis='x', over=0.35)
    # openings: front 1 bays x 1 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.arch([X1,Y0], [X1,Y1], t, 1.0, 1.92, 5.25)
    for t in [0.14, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.0, 1.92, 5.25)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.0, 1.92, 5.25)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.0, 1.92, 5.25)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): engaged steeple wooden spire
    f.walls_rect(9.36, 14.04, -2.11, 2.11, 11.6)
    f.cylinder(11.7, 0.0, 11.6, 17.2, r=1.77, mat="roof", seg=8, r_top=0.05)
    f.arch([14.04,-2.11], [14.04,2.11], 0.5, 0.8, 9.4, 11.2)  # belfry opening
    f.chimney(-9.88, 0.0, 9.0, 11.0, w=0.75)
    for bx in (-10.5,-6.5,-2.5,1.5,5.5,9.5):
        f.box("wall", bx-0.35, bx+0.35, Y0-0.55, Y0+0.05, 0, 5.2)  # buttresses (S7/photo)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.52, 0.34, 0.28, 1], "roofColor": [0.3, 0.3, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 10.2,
             "heightNote": 'Eave 6.4m spire 17.2m photo; Overture h 6.38m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-117.9759709, 47.3024711], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m spire 17.2m photo; Overture h 6.38m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
