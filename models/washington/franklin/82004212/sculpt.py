#!/usr/bin/env python3
"""Pasco Carnegie Library (82004212) — manual bespoke sculpt, franklin County WA.
S7: Mission style, gable roof with parapets at ends, principal facade west with projecting central bay also parapeted, stucco exterior, U-shaped tile roof. Photo viewed: stucco block, tile gable roof, arched entry up exterior stair, grouped windows, raised basement.
Footprint (Overture 2026-12-16.0, GERS efffaea0-eca7-4b38-b26e-e516328dba90): 19.1x14.0 m in frame az 161.4,
area 269 m2, fill 0.61; sculpt origin = footprint vertex-mean
anchor [-119.0930793, 46.2327974]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'efffaea0-eca7-4b38-b26e-e516328dba90','version':2,
  'outline':[[-119.0929528,46.2327358],[-119.0930328,46.2328995],[-119.0932058,46.232859],[-119.0931258,46.2326954],[-119.0929528,46.2327358]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004212'; GERS = 'efffaea0-eca7-4b38-b26e-e516328dba90'; NAME = 'Pasco Carnegie Library'
AZ = 161.4  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -9.56, 9.56, -7.02, 7.02  # footprint bounds in local frame, m
POLY = [[9.54, 7.02], [-9.56, 7.02], [-9.54, -7.02], [9.56, -7.02]]  # actual footprint ring in local frame (fill 0.61)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.0)
    f.walls_rect(-11.47, -8.41, -2.81, 2.81, 6.6)  # projecting central bay west with parapet (S7)
    f.flat_roof(-11.47, -8.41, -2.81, 2.81, 6.6)
    f.gable_roof(-9.56, 9.56, -7.02, 7.02, 6.0, 8.0, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 0.9, 2.46, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 0.9, 2.46, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 0.9, 2.46, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 0.9, 2.46, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 3.9, 5.46, mullions=2)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=1.2, h1=3.7, double=False, transom=True)
    f.steps([X0,Y1], [X0,Y0], 0.5, w=2.0, top=1.2, n=3)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.76, 0.64, 1], "roofColor": [0.5, 0.34, 0.24, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.0, "totalHeightM": 8.0,
             "heightNote": 'Eave 6.0m incl raised basement, ridge 8.0m photo; Overture height 5.14m near eave.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.0930793, 46.2327974], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.0m incl raised basement, ridge 8.0m photo; Overture height 5.14m near eave.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
