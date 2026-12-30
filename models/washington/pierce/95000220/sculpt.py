#!/usr/bin/env python3
"""House at 2314 South Ainsworth Avenue — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS fe8d595e-cf44-4b30-89ce-ba3492a2568f): 12.9x10.2 m in frame az 80.6,
area 131 m2, fill 0.75; sculpt origin = footprint vertex-mean
anchor [-122.4562865, 47.2383157]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'fe8d595e-cf44-4b30-89ce-ba3492a2568f','version':2,
  'outline':[[-122.4563815,47.2383517],[-122.4563596,47.2382609],[-122.4561916,47.2382796],[-122.4562134,47.2383705],[-122.4563815,47.2383517]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000220'; GERS = 'fe8d595e-cf44-4b30-89ce-ba3492a2568f'; NAME = 'House at 2314 South Ainsworth Avenue'
AZ = 80.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.45, 6.45, -5.12, 5.12  # footprint bounds in local frame, m
POLY = [[-6.45, 5.12], [-6.42, -5.12], [6.45, -5.12], [6.42, 5.12]]  # actual footprint ring in local frame (fill 0.75)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 3.9)
    f.gable_roof(-6.45, 6.45, -5.12, 5.12, 3.9, 6.6, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -5.8, 5.8, -7.99, -5.12, 0, 0.5)
    f.shed_roof(-5.8, 5.8, -7.99, -5.12, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-5.8, -7.74, 0.5, 3.2, r=0.11)
    f.column(-2.9, -7.74, 0.5, 3.2, r=0.11)
    f.column(0.0, -7.74, 0.5, 3.2, r=0.11)
    f.column(2.9, -7.74, 0.5, 3.2, r=0.11)
    f.column(5.8, -7.74, 0.5, 3.2, r=0.11)
    f.chimney(0.0, 0.0, 5.4, 7.3999999999999995, w=0.75)
    f.box("wall", -0.55, 0.55, -3.88, -2.68, 3.7, 5.05)  # dormer
    f.gable_roof(-0.55, 0.55, -3.88, -2.68, 5.05, 5.65, axis="y", over=0.15)
    f.rect([-0.55,-3.88], [0.55,-3.88], 0.5, 0.65, 4.05, 4.9, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.76, 0.68, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.9, "totalHeightM": 6.6,
             "heightNote": 'Eave 3.9m ridge 6.6m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4562865, 47.2383157], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.9m ridge 6.6m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
