#!/usr/bin/env python3
"""House at 2326 South L Street — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS 989fcf53-98f9-4e49-babf-233a77389309): 16.1x10.7 m in frame az 82.8,
area 159 m2, fill 0.8; sculpt origin = footprint vertex-mean
anchor [-122.4504587, 47.2384946]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'989fcf53-98f9-4e49-babf-233a77389309','version':2,
  'outline':[[-122.4504451,47.2385515],[-122.4506014,47.238538],[-122.4505844,47.2384463],[-122.4505224,47.2384516],[-122.4505217,47.2384478],[-122.4504612,47.238453],[-122.450462,47.2384574],[-122.4503983,47.2384629],[-122.4504001,47.2384725],[-122.4503749,47.2384746],[-122.4503873,47.2385415],[-122.4504089,47.2385397],[-122.45041,47.2385454],[-122.4504434,47.2385425],[-122.4504451,47.2385515]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000225'; GERS = '989fcf53-98f9-4e49-babf-233a77389309'; NAME = 'House at 2326 South L Street'
AZ = 82.8  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10.11, 6.01, -4.55, 6.12  # footprint bounds in local frame, m
POLY = [[1.79, 6.12], [-10.11, 6.12], [-10.09, -4.06], [-5.37, -4.16], [-5.42, -4.55], [-0.78, -4.54], [-0.81, -4.03], [4.12, -4.05], [4.06, -2.94], [5.97, -2.98], [6.01, 4.48], [4.4, 4.48], [4.38, 5.09], [1.86, 5.11]]  # actual footprint ring in local frame (fill 0.8)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.2)
    f.gable_roof(-10.11, 6.01, -4.55, 6.12, 6.2, 10.0, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -9.3, 5.2, -7.54, -4.55, 0, 0.5)
    f.shed_roof(-9.3, 5.2, -7.54, -4.55, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-9.3, -7.29, 0.5, 3.2, r=0.11)
    f.column(-5.68, -7.29, 0.5, 3.2, r=0.11)
    f.column(-2.05, -7.29, 0.5, 3.2, r=0.11)
    f.column(1.57, -7.29, 0.5, 3.2, r=0.11)
    f.column(5.2, -7.29, 0.5, 3.2, r=0.11)
    f.chimney(-2.05, 0.79, 8.8, 10.8, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.5, 0.44, 0.38, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 10.0,
             "heightNote": 'Eave 6.2m ridge 10.0m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4504587, 47.2384946], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m ridge 10.0m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
