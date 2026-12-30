#!/usr/bin/env python3
"""Balfour Dock Building — manual bespoke sculpt, pierce County WA.
S7: single-story timber wharf warehouse 143x300ft, horizontal wood siding, brick firewall north end, asphalt gable clerestory band, multi-pane bay windows, broad eaves brackets. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 1d4169a1-00a1-493d-8c08-c413b4be3ede): 90.0x43.6 m in frame az 90,
area 5264 m2, fill 0.45; sculpt origin = footprint vertex-mean
anchor [-122.4384862, 47.259956]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'1d4169a1-00a1-493d-8c08-c413b4be3ede','version':2,
  'outline':[[-122.4385728,47.2605392],[-122.4390889,47.2603758],[-122.4383995,47.2593728],[-122.4378834,47.2595362],[-122.4385728,47.2605392]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '06001214'; GERS = '1d4169a1-00a1-493d-8c08-c413b4be3ede'; NAME = 'Balfour Dock Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -45, 45, -21.8, 21.8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.4)
    f.gable_roof(-45, 45, -21.8, 21.8, 7.4, 12.6, axis='x', over=0.35)
    # openings: front 12 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.205, 0.271, 0.336, 0.402, 0.467, 0.533, 0.598, 0.664, 0.729, 0.795, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.6, 2.22, 6.07, mullions=2)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.6, 2.22, 6.07, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.6, 2.22, 6.07, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.6, 2.22, 6.07, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.55, 0.46, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.4, "totalHeightM": 12.6,
             "heightNote": 'Eave 7.4m ridge 12.6m; Overture h 7.22m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4384862, 47.259956], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.4m ridge 12.6m; Overture h 7.22m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
