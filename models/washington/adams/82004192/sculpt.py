#!/usr/bin/env python3
"""Ritzville Carnegie Library — manual bespoke sculpt, adams County WA.
S7: Carnegie symmetrical facade entry flanked Doric columns two large windows, false gable above flat roof parapet. Photo: 1-story brick library arched windows.
Footprint (Overture 2026-12-16.0, GERS 0e415fc8-7d45-4811-9d5c-2f2ae80e1c24): 14.0x12.0 m in frame az 90,
area 171 m2, fill 0.49; sculpt origin = footprint vertex-mean
anchor [-118.3820414, 47.1262865]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'0e415fc8-7d45-4811-9d5c-2f2ae80e1c24','version':3,
  'outline':[[-118.3821662,47.1262899],[-118.3820111,47.126204],[-118.3819166,47.126283],[-118.3820718,47.1263689],[-118.3821662,47.1262899]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004192'; GERS = '0e415fc8-7d45-4811-9d5c-2f2ae80e1c24'; NAME = 'Ritzville Carnegie Library'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.6)
    f.walls_rect(X0, X1, Y0, Y1, 0.8, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-7, 7, -6, 6, 5.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.05, 5.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 3 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.2, 1.68, 4.59)
    for t in [0.14, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.2, 1.68, 4.59)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.2, 1.68, 4.59)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.2, 1.68, 4.59)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.8, h1=3.2, double=False, transom=True)
    f.steps([X0,Y0], [X1,Y0], 0.5, w=2.0, top=0.8, n=3)
    f.box("wall", -2.2, 2.2, Y0-0.15, Y0+0.15, 5.6, 7.0)  # false gable above parapet
    for cx in (-1.6,1.6):
        f.column(cx, Y0-0.7, 0.8, 4.9, r=0.20)  # Doric columns
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.6, "totalHeightM": 5.6,
             "heightNote": 'Parapet 5.6m false gable 7.0m; Overture h 6.11m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.3820414, 47.1262865], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 5.6m false gable 7.0m; Overture h 6.11m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
