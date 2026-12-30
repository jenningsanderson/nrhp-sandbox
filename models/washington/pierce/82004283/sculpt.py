#!/usr/bin/env python3
"""Thornewood — manual bespoke sculpt, pierce County WA.
Photo: Thornewood Tudor stone manor long facade gables chimneys dormers. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 49e571fb-8b16-42ac-813f-ee2374dcab49): 60.0x22.0 m in frame az 90,
area 1007 m2, fill 0.31; sculpt origin = footprint vertex-mean
anchor [-122.5514845, 47.1302687]. Front = s edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004283'; GERS = '49e571fb-8b16-42ac-813f-ee2374dcab49'; NAME = 'Thornewood'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -30, 30, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 9.2)
    f.walls_rect(7.2, 21.0, -14.3, 4.4, 9.2)  # front gable photo
    f.gable_roof(7.2, 21.0, -14.3, 4.4, 9.2, 13.2, axis='y', over=0.35)
    f.gable_roof(-30, 30, -11, 11, 9.2, 13.8, axis='x', over=0.35)
    # openings: front 11 bays x 3 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.92, 2.51, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.99, 5.58, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 7.05, 8.65, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.92, 2.51, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.99, 5.58, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 7.05, 8.65, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.92, 2.51, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.99, 5.58, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 7.05, 8.65, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.92, 2.51, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.99, 5.58, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 7.05, 8.65, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-21.0, 0.0, 12.6, 14.8, w=0.75)
    f.chimney(3.0, 0.0, 12.6, 14.8, w=0.75)
    f.chimney(24.0, 0.0, 12.6, 14.8, w=0.75)
    f.box("wall", -18.55, -17.45, -7.64, -6.44, 9.0, 10.35)  # dormer
    f.gable_roof(-18.55, -17.45, -7.64, -6.44, 10.35, 10.95, axis="y", over=0.15)
    f.rect([-18.55,-7.64], [-17.45,-7.64], 0.5, 0.65, 9.35, 10.2, mullions=1)
    f.box("wall", -0.55, 0.55, -7.64, -6.44, 9.0, 10.35)  # dormer
    f.gable_roof(-0.55, 0.55, -7.64, -6.44, 10.35, 10.95, axis="y", over=0.15)
    f.rect([-0.55,-7.64], [0.55,-7.64], 0.5, 0.65, 9.35, 10.2, mullions=1)
    f.box("wall", 17.45, 18.55, -7.64, -6.44, 9.0, 10.35)  # dormer
    f.gable_roof(17.45, 18.55, -7.64, -6.44, 10.35, 10.95, axis="y", over=0.15)
    f.rect([17.45,-7.64], [18.55,-7.64], 0.5, 0.65, 9.35, 10.2, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.44, 0.36, 1], "roofColor": [0.42, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 9.2, "totalHeightM": 13.8,
             "heightNote": 'Eave 9.2m ridge 13.8m; Overture h 5.5m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5514845, 47.1302687], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 9.2m ridge 13.8m; Overture h 5.5m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
