#!/usr/bin/env python3
"""House at 1510 Tacoma Avenue South — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS a676336a-c3bf-4f55-b6f4-62ce41f3f9d7): 17.2x10.2 m in frame az 81.5,
area 155 m2, fill 0.72; sculpt origin = footprint vertex-mean
anchor [-122.4438524, 47.2481782]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a676336a-c3bf-4f55-b6f4-62ce41f3f9d7','version':2,
  'outline':[[-122.4437326,47.248241],[-122.4438822,47.2482253],[-122.443877,47.2482025],[-122.443952,47.2481947],[-122.4439384,47.2481352],[-122.4438635,47.2481431],[-122.4438614,47.2481339],[-122.4437118,47.2481496],[-122.4437326,47.248241]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000230'; GERS = 'a676336a-c3bf-4f55-b6f4-62ce41f3f9d7'; NAME = 'House at 1510 Tacoma Avenue South'
AZ = 81.5  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.15, 10.02, -4.74, 5.48  # footprint bounds in local frame, m
POLY = [[10.02, 5.48], [-1.51, 5.48], [-1.48, 2.95], [-7.15, 2.89], [-7.12, -3.69], [-1.37, -3.74], [-1.42, -4.74], [10.01, -4.73]]  # actual footprint ring in local frame (fill 0.72)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.4)
    f.gable_roof(-7.15, 10.02, -4.74, 5.48, 6.4, 10.2, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -6.29, 9.16, -7.6, -4.74, 0, 0.5)
    f.shed_roof(-6.29, 9.16, -7.6, -4.74, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-6.29, -7.35, 0.5, 3.2, r=0.11)
    f.column(-2.43, -7.35, 0.5, 3.2, r=0.11)
    f.column(1.43, -7.35, 0.5, 3.2, r=0.11)
    f.column(5.3, -7.35, 0.5, 3.2, r=0.11)
    f.column(9.16, -7.35, 0.5, 3.2, r=0.11)
    f.chimney(1.44, 0.37, 9.0, 11.0, w=0.75)
    f.box("wall", 0.89, 1.99, -3.5, -2.3, 6.2, 7.55)  # dormer
    f.gable_roof(0.89, 1.99, -3.5, -2.3, 7.55, 8.15, axis="y", over=0.15)
    f.rect([0.89,-3.5], [1.99,-3.5], 0.5, 0.65, 6.55, 7.4, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.66, 0.58, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 10.2,
             "heightNote": 'Eave 6.4m ridge 10.2m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4438524, 47.2481782], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m ridge 10.2m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
