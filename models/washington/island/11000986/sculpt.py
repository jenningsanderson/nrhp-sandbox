#!/usr/bin/env python3
"""Kristoferson Dairy — manual bespoke sculpt, island County WA.
S7 text-only: dairy barn, red horizontal drop siding, gable roof hay hoods both ends, gable monitor midline paired windows, hay doors gable ends, sliding doors ground, 6-lite hoppers, concrete foundation. Footprint long barn 46.7m.
Footprint (Overture 2026-12-16.0, GERS d51cce97-cad6-477a-b128-4f74e9f77bf7): 46.8x13.6 m in frame az 0.0,
area 636 m2, fill 1.0; sculpt origin = footprint vertex-mean
anchor [-122.4809764, 48.2240647]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d51cce97-cad6-477a-b128-4f74e9f77bf7','version':1,
  'outline':[[-122.4808847,48.2238533],[-122.4808846,48.2242762],[-122.4810682,48.2242762],[-122.4810682,48.2238533],[-122.4808847,48.2238533]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '11000986'; GERS = 'd51cce97-cad6-477a-b128-4f74e9f77bf7'; NAME = 'Kristoferson Dairy'
AZ = 0.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -23.4, 23.4, -6.8, 6.8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.2)
    f.walls_rect(X0, X1, Y0, Y1, 0.6, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-23.4, 23.4, -6.8, 6.8, 6.2, 9.6, axis='x', over=0.35)
    # openings: front 6 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.9, 0.93, 2.54, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.9, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.9, 0.93, 2.54, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.9, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.9, 0.93, 2.54, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.9, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.9, 0.93, 2.54, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.9, 4.03, 5.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -6.0, 6.0, -1.6, 1.6, 8.2, 10.4)  # monitor midline (S7)
    f.gable_roof(-6.0, 6.0, -1.6, 1.6, 10.4, 11.4, axis="x", over=0.25)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.26, 0.2, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 9.6,
             "heightNote": 'Eave 6.2m monitor 11.4m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4809764, 48.2240647], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m monitor 11.4m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
