#!/usr/bin/env python3
"""Asberry, Nettie J. and Henry J., House — manual bespoke sculpt, pierce County WA.
NOT DIGITIZED. 2-story house inferred footprint/name labelled.
Footprint (Overture 2026-12-16.0, GERS 35a94451-1507-465f-a68d-98c172753ab3): 14.5x10.7 m in frame az 170.0,
area 144 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4538649, 47.2498704]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'35a94451-1507-465f-a68d-98c172753ab3','version':2,
  'outline':[[-122.4539794,47.2499238],[-122.4539461,47.2497949],[-122.453832,47.2498085],[-122.4538349,47.2498197],[-122.4538139,47.2498222],[-122.4538169,47.2498339],[-122.453812,47.2498345],[-122.4538308,47.2499071],[-122.4538538,47.2499044],[-122.4538614,47.2499336],[-122.4538985,47.2499291],[-122.4538996,47.2499333],[-122.4539794,47.2499238]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100010930'; GERS = '35a94451-1507-465f-a68d-98c172753ab3'; NAME = 'Asberry, Nettie J. and Henry J., House'
AZ = 170.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.34, 7.13, -7.45, 3.27  # footprint bounds in local frame, m
POLY = [[-7.3, -7.45], [7.12, -7.45], [7.13, 1.28], [5.91, 1.29], [5.9, 2.92], [4.56, 2.85], [4.63, 3.25], [-3.59, 3.27], [-3.6, 1.45], [-6.84, 1.51], [-6.84, -1.34], [-7.34, -1.35]]  # actual footprint ring in local frame (fill 0.74)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 5.8)
    f.gable_roof(-7.34, 7.13, -7.45, 3.27, 5.8, 8.2, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.77, 5.28, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.77, 5.28, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.77, 5.28, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.77, 5.28, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -6.62, 6.41, -10.24, -7.45, 0, 0.5)
    f.shed_roof(-6.62, 6.41, -10.24, -7.45, 3.1, 3.8, low_side='y0', over=0.25)
    f.column(-6.62, -9.99, 0.5, 3.1, r=0.11)
    f.column(-3.36, -9.99, 0.5, 3.1, r=0.11)
    f.column(-0.1, -9.99, 0.5, 3.1, r=0.11)
    f.column(3.15, -9.99, 0.5, 3.1, r=0.11)
    f.column(6.41, -9.99, 0.5, 3.1, r=0.11)
    f.chimney(-0.11, -2.09, 7.0, 9.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.8, "totalHeightM": 8.2,
             "heightNote": 'Eave 5.8m; Overture h 5.94m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4538649, 47.2498704], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.8m; Overture h 5.94m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
