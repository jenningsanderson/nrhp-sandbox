#!/usr/bin/env python3
"""Pioneer Church — manual bespoke sculpt, wahkiakum County WA.
S7: shingled roof full of pitches/angles, tower fish-scale shingles louvered+stained glass, large stained windows, nave stairs+peaked porch, basement door street level. Photo: white church steep spire, pointed windows, entry porch.
Footprint (Overture 2026-12-16.0, GERS 854a2d38-3578-4500-a762-47223388695b): 16.0x8.4 m in frame az 90,
area 208 m2, fill 0.77; sculpt origin = footprint vertex-mean
anchor [-123.3837087, 46.2013982]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'854a2d38-3578-4500-a762-47223388695b','version':3,
  'outline':[[-123.3836468,46.2014725],[-123.3838608,46.2014658],[-123.3838538,46.201357],[-123.3836828,46.2013623],[-123.3836639,46.2013469],[-123.3836102,46.2013785],[-123.3836425,46.2014047],[-123.3836468,46.2014725]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '73001893'; GERS = '854a2d38-3578-4500-a762-47223388695b'; NAME = 'Pioneer Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -4.2, 4.2  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.0)
    f.walls_rect(X0, X1, Y0, Y1, 1.2, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-8, 8, -4.2, 4.2, 5.0, 8.4, axis='x', over=0.35)
    # openings: front 2 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.2, 1.5, 4.1)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.2, 1.5, 4.1)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.2, 1.5, 4.1)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.2, 1.5, 4.1)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -12.16, -9.28, -1.51, 1.51, 0, 0.6)
    f.shed_roof(-12.16, -9.28, -1.51, 1.51, 3.2, 3.9, low_side='x0', over=0.25)
    f.column(-11.91, -1.51, 0.6, 3.2, r=0.11)
    f.column(-11.91, 1.51, 0.6, 3.2, r=0.11)
    # tower/belfry (evidence): fish-scale shingle tower, louvered/stained glass
    f.walls_rect(-9.28, -6.4, -1.68, 1.68, 9.0)
    f.cylinder(-7.84, 0.0, 9.0, 14.2, r=1.21, mat="roof", seg=8, r_top=0.05)
    f.arch([-9.28,1.68], [-9.28,-1.68], 0.5, 0.8, 6.8, 8.6)  # belfry opening
    f.chimney(5.6, 0.0, 7.2, 9.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.34, 0.32, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.0, "totalHeightM": 8.4,
             "heightNote": 'Eave 5.0m spire 14.2m photo; Overture h 6.22m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-123.3837087, 46.2013982], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.0m spire 14.2m photo; Overture h 6.22m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
