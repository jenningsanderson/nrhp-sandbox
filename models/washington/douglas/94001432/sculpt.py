#!/usr/bin/env python3
"""Schmidt, Christian, House — manual bespoke sculpt, douglas County WA.
S7: farmhouse 30x40ft 2-story Bungalow full basement, intersecting gables deep soffits dormers, east front gabled wrap porch wood/brick/stucco, Craftsman details. Photo distant snow. Other farm buildings excluded.
Footprint (Overture 2026-12-16.0, GERS 2ddd0d67-935d-4de4-9424-1ff7c72851b5): 12.2x9.2 m in frame az 90,
area 208 m2, fill 0.95; sculpt origin = footprint vertex-mean
anchor [-120.008188, 47.6710488]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'2ddd0d67-935d-4de4-9424-1ff7c72851b5','version':1,
  'outline':[[-120.008328,47.671098],[-120.00833,47.670983],[-120.008106,47.670981],[-120.008105,47.671067],[-120.00813,47.671067],[-120.008129,47.671097],[-120.008328,47.671098]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '94001432'; GERS = '2ddd0d67-935d-4de4-9424-1ff7c72851b5'; NAME = 'Schmidt, Christian, House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.1, 6.1, -4.6, 4.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.0)
    f.walls_rect(X0, X1, Y0, Y1, 1.0, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-6.1, 6.1, -4.6, 4.6, 6.0, 8.8, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.9, 5.46, mullions=2)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", 0.61, 6.71, -5.06, 4.14, 0, 0.6)
    f.shed_roof(0.61, 6.71, -5.06, 4.14, 3.2, 3.9, low_side='x1', over=0.25)
    f.column(6.46, -5.06, 0.6, 3.2, r=0.11)
    f.column(6.46, -0.46, 0.6, 3.2, r=0.11)
    f.column(6.46, 4.14, 0.6, 3.2, r=0.11)
    f.chimney(0.61, 0.0, 7.6, 9.6, w=0.75)
    f.box("wall", -2.38, -1.28, -3.54, -2.34, 5.8, 7.15)  # dormer
    f.gable_roof(-2.38, -1.28, -3.54, -2.34, 7.15, 7.75, axis="y", over=0.15)
    f.rect([-2.38,-3.54], [-1.28,-3.54], 0.5, 0.65, 6.15, 7.0, mullions=1)
    f.box("wall", 1.28, 2.38, -3.54, -2.34, 5.8, 7.15)  # dormer
    f.gable_roof(1.28, 2.38, -3.54, -2.34, 7.15, 7.75, axis="y", over=0.15)
    f.rect([1.28,-3.54], [2.38,-3.54], 0.5, 0.65, 6.15, 7.0, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.42, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.0, "totalHeightM": 8.8,
             "heightNote": 'Eave 6.0m ridge 8.8m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-120.008188, 47.6710488], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.0m ridge 8.8m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
