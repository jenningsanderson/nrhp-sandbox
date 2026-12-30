#!/usr/bin/env python3
"""Van Arsdol, C. C., House (75001839) — manual bespoke sculpt, asotin County WA.
S7: complex assembly — 1880s one-story cottage with shed porch + 1.5-story nearly square house, medium gable ridge parallel, gable porch centred front, bay window west, clapboard to eaves, fancy shingle gable bands, corbelled chimney mid-ridge, tall double-hung windows; c.1900 east wing gable at right angles with dormer + shed porch. Photo viewed: gable-front house, entry porch, side wing.
Footprint (Overture 2026-12-16.0, GERS 0ba6d062-ab9c-4582-821d-b01f75658674): 11.9x8.7 m in frame az 89.5,
area 103 m2, fill 0.98; sculpt origin = footprint vertex-mean
anchor [-117.0687277, 46.4105898]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'0ba6d062-ab9c-4582-821d-b01f75658674','version':2,
  'outline':[[-117.068806,46.4106285],[-117.0688049,46.4105501],[-117.0686494,46.4105511],[-117.0686504,46.4106295],[-117.068806,46.4106285]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '75001839'; GERS = '0ba6d062-ab9c-4582-821d-b01f75658674'; NAME = 'Van Arsdol, C. C., House'
AZ = 89.5  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -5.96, 5.96, -4.35, 4.35  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.4)
    f.walls_rect(2.62, 6.2, -3.04, 3.91, 3.6)  # east wing c.1900, gable at right angles (S7)
    f.gable_roof(2.62, 6.2, -3.04, 3.91, 3.6, 5.6, axis='y', over=0.35)
    f.gable_roof(-5.96, 5.96, -4.35, 4.35, 4.4, 6.9, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.86, 4.0, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.86, 4.0, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.86, 4.0, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.86, 4.0, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed/hip cap
    f.box("trim", -1.67, 1.67, -6.96, -4.35, 0, 0.4)
    f.shed_roof(-1.67, 1.67, -6.96, -4.35, 2.8, 3.5, low_side='y0', over=0.25)
    f.column(-1.67, -6.71, 0.4, 2.8, r=0.11)
    f.column(1.67, -6.71, 0.4, 2.8, r=0.11)
    f.chimney(0.0, 0.0, 5.7, 7.7, w=0.75)
    f.chimney(4.17, 0.0, 5.7, 7.4, w=0.75)
    f.box("wall", 3.03, 4.13, -3.38, -2.18, 4.2, 5.55)  # dormer
    f.gable_roof(3.03, 4.13, -3.38, -2.18, 5.55, 6.15, axis="y", over=0.15)
    f.rect([3.03,-3.38], [4.13,-3.38], 0.5, 0.65, 4.55, 5.4, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.8, 0.72, 1], "roofColor": [0.36, 0.33, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.4, "totalHeightM": 6.9,
             "heightNote": 'Eave 4.4m 1.5-story, ridge 6.9m photo; Overture height 2.56m rejected (too low).'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-117.0687277, 46.4105898], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.4m 1.5-story, ridge 6.9m photo; Overture height 2.56m rejected (too low).',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
