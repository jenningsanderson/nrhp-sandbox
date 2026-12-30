#!/usr/bin/env python3
"""Paradise Inn — manual bespoke sculpt, pierce County WA.
Photo: Paradise Inn long rustic lodge steep roof dormers log buttresses. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 3c6111c2-2520-414b-a81c-c532cb7d770d): 68.0x22.0 m in frame az 90,
area 2229 m2, fill 0.41; sculpt origin = footprint vertex-mean
anchor [-121.7337999, 46.7867898]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'3c6111c2-2520-414b-a81c-c532cb7d770d','version':2,
  'outline':[[-121.7336724,46.7872366],[-121.7339988,46.7869275],[-121.7340555,46.7869556],[-121.7343751,46.7866529],[-121.734131,46.7865321],[-121.7339247,46.7867276],[-121.7336005,46.7865671],[-121.73357,46.786596],[-121.7335346,46.7866296],[-121.7334792,46.786682],[-121.7337876,46.7868347],[-121.7334693,46.7871361],[-121.7336724,46.7872366]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '87001336'; GERS = '3c6111c2-2520-414b-a81c-c532cb7d770d'; NAME = 'Paradise Inn'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -34, 34, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.8)
    f.gable_roof(-34, 34, -11, 11, 6.8, 11.8, axis='x', over=0.35)
    # openings: front 13 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.2, 0.26, 0.32, 0.38, 0.44, 0.5, 0.56, 0.62, 0.68, 0.74, 0.8, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 1.02, 2.79, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 4.42, 6.19, mullions=2)
    for t in [0.14, 0.205, 0.271, 0.336, 0.402, 0.467, 0.533, 0.598, 0.664, 0.729, 0.795, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 1.02, 2.79, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 4.42, 6.19, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 1.02, 2.79, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 4.42, 6.19, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 1.02, 2.79, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 4.42, 6.19, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-13.6, 0.0, 10.6, 12.6, w=0.75)
    f.chimney(13.6, 0.0, 10.6, 12.6, w=0.75)
    f.box("wall", -24.35, -23.25, -7.64, -6.44, 6.6, 7.95)  # dormer
    f.gable_roof(-24.35, -23.25, -7.64, -6.44, 7.95, 8.55, axis="y", over=0.15)
    f.rect([-24.35,-7.64], [-23.25,-7.64], 0.5, 0.65, 6.95, 7.8, mullions=1)
    f.box("wall", -10.75, -9.65, -7.64, -6.44, 6.6, 7.95)  # dormer
    f.gable_roof(-10.75, -9.65, -7.64, -6.44, 7.95, 8.55, axis="y", over=0.15)
    f.rect([-10.75,-7.64], [-9.65,-7.64], 0.5, 0.65, 6.95, 7.8, mullions=1)
    f.box("wall", 2.85, 3.95, -7.64, -6.44, 6.6, 7.95)  # dormer
    f.gable_roof(2.85, 3.95, -7.64, -6.44, 7.95, 8.55, axis="y", over=0.15)
    f.rect([2.85,-7.64], [3.95,-7.64], 0.5, 0.65, 6.95, 7.8, mullions=1)
    f.box("wall", 16.45, 17.55, -7.64, -6.44, 6.6, 7.95)  # dormer
    f.gable_roof(16.45, 17.55, -7.64, -6.44, 7.95, 8.55, axis="y", over=0.15)
    f.rect([16.45,-7.64], [17.55,-7.64], 0.5, 0.65, 6.95, 7.8, mullions=1)
    f.box("wall", 26.65, 27.75, -7.64, -6.44, 6.6, 7.95)  # dormer
    f.gable_roof(26.65, 27.75, -7.64, -6.44, 7.95, 8.55, axis="y", over=0.15)
    f.rect([26.65,-7.64], [27.75,-7.64], 0.5, 0.65, 6.95, 7.8, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.48, 0.38, 1], "roofColor": [0.42, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.8, "totalHeightM": 11.8,
             "heightNote": 'Eave 6.8m ridge 11.8m; Overture h 6.6m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.7337999, 46.7867898], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.8m ridge 11.8m; Overture h 6.6m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
