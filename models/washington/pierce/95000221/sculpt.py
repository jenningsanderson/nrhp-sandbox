#!/usr/bin/env python3
"""House at 605 South G Street — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS 20c9e378-c88e-4caf-863c-f2bc98891755): 17.3x8.9 m in frame az 81.3,
area 154 m2, fill 0.73; sculpt origin = footprint vertex-mean
anchor [-122.4466824, 47.257516]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'20c9e378-c88e-4caf-863c-f2bc98891755','version':2,
  'outline':[[-122.4468045,47.2575438],[-122.446786,47.257464],[-122.4465602,47.2574882],[-122.4465787,47.2575679],[-122.4468045,47.2575438]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000221'; GERS = '20c9e378-c88e-4caf-863c-f2bc98891755'; NAME = 'House at 605 South G Street'
AZ = 81.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.63, 8.63, -4.46, 4.46  # footprint bounds in local frame, m
POLY = [[-8.63, 4.46], [-8.57, -4.46], [8.63, -4.46], [8.57, 4.46]]  # actual footprint ring in local frame (fill 0.73)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.6)
    f.gable_roof(-8.63, 8.63, -4.46, 4.46, 6.6, 10.6, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.77, 7.77, -6.96, -4.46, 0, 0.5)
    f.shed_roof(-7.77, 7.77, -6.96, -4.46, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-7.77, -6.71, 0.5, 3.2, r=0.11)
    f.column(-3.88, -6.71, 0.5, 3.2, r=0.11)
    f.column(0.0, -6.71, 0.5, 3.2, r=0.11)
    f.column(3.88, -6.71, 0.5, 3.2, r=0.11)
    f.column(7.77, -6.71, 0.5, 3.2, r=0.11)
    # tower/belfry (evidence): bay tower photo
    f.walls_rect(4.14, 8.63, -5.35, -2.68, 8.6)
    f.hip_roof(4.14, 8.63, -5.35, -2.68, 8.6, 11.2, inset=1.28, over=0.3)
    f.arch([4.14,-5.35], [8.63,-5.35], 0.5, 0.8, 6.4, 8.2)  # belfry opening
    f.chimney(0.0, 0.0, 9.4, 11.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.46, 0.38, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.6, "totalHeightM": 10.6,
             "heightNote": 'Eave 6.6m ridge 10.6m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4466824, 47.257516], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.6m ridge 10.6m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
