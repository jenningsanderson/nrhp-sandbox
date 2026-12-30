#!/usr/bin/env python3
"""Haller, Colonel Granville & Henrietta, House — manual bespoke sculpt, island County WA.
NOT DIGITIZED text/photos. Footprint 13.8x6.1m 2-story house form inferred, labelled.
Footprint (Overture 2026-12-16.0, GERS 96f258d9-feb5-4f2b-b493-a9bf66324605): 13.8x5.9 m in frame az 90.4,
area 81 m2, fill 0.97; sculpt origin = footprint vertex-mean
anchor [-122.6858007, 48.2206728]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'96f258d9-feb5-4f2b-b493-a9bf66324605','version':1,
  'outline':[[-122.6858926,48.2207002],[-122.6858934,48.2206467],[-122.6857087,48.2206454],[-122.6857079,48.2206989],[-122.6858926,48.2207002]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100008426'; GERS = '96f258d9-feb5-4f2b-b493-a9bf66324605'; NAME = 'Haller, Colonel Granville & Henrietta, House'
AZ = 90.4  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.88, 6.88, -2.95, 2.95  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.6)
    f.gable_roof(-6.88, 6.88, -2.95, 2.95, 5.6, 8.2, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -6.19, 6.19, -4.72, -2.95, 0, 0.5)
    f.shed_roof(-6.19, 6.19, -4.72, -2.95, 3.1, 3.8, low_side='y0', over=0.25)
    f.column(-6.19, -4.47, 0.5, 3.1, r=0.11)
    f.column(-3.1, -4.47, 0.5, 3.1, r=0.11)
    f.column(0.0, -4.47, 0.5, 3.1, r=0.11)
    f.column(3.09, -4.47, 0.5, 3.1, r=0.11)
    f.column(6.19, -4.47, 0.5, 3.1, r=0.11)
    f.chimney(0.0, 0.0, 7.0, 9.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.82, 0.74, 1], "roofColor": [0.36, 0.33, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.6, "totalHeightM": 8.2,
             "heightNote": 'Eave 5.6m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.6858007, 48.2206728], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.6m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
