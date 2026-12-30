#!/usr/bin/env python3
"""House at 1610 South G Street — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS f5f12803-12f2-4fe7-9bbc-468d63ddac41): 17.9x14.0 m in frame az 81.0,
area 213 m2, fill 0.68; sculpt origin = footprint vertex-mean
anchor [-122.4449895, 47.2470611]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f5f12803-12f2-4fe7-9bbc-468d63ddac41','version':2,
  'outline':[[-122.444901,47.2471367],[-122.445135,47.2471118],[-122.4451064,47.2469874],[-122.4449485,47.2470042],[-122.4449612,47.2470593],[-122.444885,47.2470674],[-122.444901,47.2471367]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000223'; GERS = 'f5f12803-12f2-4fe7-9bbc-468d63ddac41'; NAME = 'House at 1610 South G Street'
AZ = 81.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -9.99, 7.93, -6.72, 7.25  # footprint bounds in local frame, m
POLY = [[7.93, 7.25], [-9.99, 7.25], [-9.97, -6.72], [2.08, -6.71], [2.04, -0.53], [7.91, -0.54]]  # actual footprint ring in local frame (fill 0.68)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 3.8)
    f.gable_roof(-9.99, 7.93, -6.72, 7.25, 3.8, 6.2, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.14, 3.12, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -9.09, 7.03, -10.63, -6.72, 0, 0.5)
    f.shed_roof(-9.09, 7.03, -10.63, -6.72, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-9.09, -10.38, 0.5, 3.2, r=0.11)
    f.column(-5.06, -10.38, 0.5, 3.2, r=0.11)
    f.column(-1.03, -10.38, 0.5, 3.2, r=0.11)
    f.column(3.0, -10.38, 0.5, 3.2, r=0.11)
    f.column(7.03, -10.38, 0.5, 3.2, r=0.11)
    f.chimney(-1.03, 0.26, 5.0, 7.0, w=0.75)
    f.box("wall", -4.27, -3.17, -4.81, -3.61, 3.6, 4.95)  # dormer
    f.gable_roof(-4.27, -3.17, -4.81, -3.61, 4.95, 5.55, axis="y", over=0.15)
    f.rect([-4.27,-4.81], [-3.17,-4.81], 0.5, 0.65, 3.95, 4.8, mullions=1)
    f.box("wall", 2.9, 4.0, -4.81, -3.61, 3.6, 4.95)  # dormer
    f.gable_roof(2.9, 4.0, -4.81, -3.61, 4.95, 5.55, axis="y", over=0.15)
    f.rect([2.9,-4.81], [4.0,-4.81], 0.5, 0.65, 3.95, 4.8, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.48, 0.4, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.8, "totalHeightM": 6.2,
             "heightNote": 'Eave 3.8m ridge 6.2m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4449895, 47.2470611], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.8m ridge 6.2m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
