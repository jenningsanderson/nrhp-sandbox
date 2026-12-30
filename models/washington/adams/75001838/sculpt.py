#!/usr/bin/env python3
"""Burroughs, Dr. Frank R., House — manual bespoke sculpt, adams County WA.
S7: 2-story frame 40x30ft, clapboard lower shingle upper, veranda two sides Tuscan columns pedestals boxed cornice, gables three sides hip fourth bellcast cross gable, bay window. Photo: veranda gabled house.
Footprint (Overture 2026-12-16.0, GERS 1e004af9-dcb4-4ddf-9fc4-f822634442af): 12.2x9.2 m in frame az 90,
area 127 m2, fill 0.51; sculpt origin = footprint vertex-mean
anchor [-118.384069, 47.1245065]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'1e004af9-dcb4-4ddf-9fc4-f822634442af','version':2,
  'outline':[[-118.3839711,47.1245224],[-118.3840927,47.1245924],[-118.3841868,47.1245167],[-118.3840802,47.1244554],[-118.3840511,47.1244788],[-118.3840321,47.1244732],[-118.3839711,47.1245224]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '75001838'; GERS = '1e004af9-dcb4-4ddf-9fc4-f822634442af'; NAME = 'Burroughs, Dr. Frank R., House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.1, 6.1, -4.6, 4.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.gable_roof(-6.1, 6.1, -4.6, 4.6, 6.4, 9.6, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -5.86, 5.86, -7.36, -4.6, 0, 0.6)
    f.shed_roof(-5.86, 5.86, -7.36, -4.6, 3.6, 4.3, low_side='y0', over=0.25)
    f.column(-5.86, -7.11, 0.6, 3.6, r=0.11)
    f.column(-3.52, -7.11, 0.6, 3.6, r=0.11)
    f.column(-1.17, -7.11, 0.6, 3.6, r=0.11)
    f.column(1.17, -7.11, 0.6, 3.6, r=0.11)
    f.column(3.52, -7.11, 0.6, 3.6, r=0.11)
    f.column(5.86, -7.11, 0.6, 3.6, r=0.11)
    f.box("wall", -2.99, -1.89, -3.54, -2.34, 6.2, 7.55)  # dormer
    f.gable_roof(-2.99, -1.89, -3.54, -2.34, 7.55, 8.15, axis="y", over=0.15)
    f.rect([-2.99,-3.54], [-1.89,-3.54], 0.5, 0.65, 6.55, 7.4, mullions=1)
    f.box("wall", 1.89, 2.99, -3.54, -2.34, 6.2, 7.55)  # dormer
    f.gable_roof(1.89, 2.99, -3.54, -2.34, 7.55, 8.15, axis="y", over=0.15)
    f.rect([1.89,-3.54], [2.99,-3.54], 0.5, 0.65, 6.55, 7.4, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.52, 0.42, 0.34, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 9.6,
             "heightNote": 'Eave 6.4m ridge 9.6m photo; Overture h 4.27m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.384069, 47.1245065], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m ridge 9.6m photo; Overture h 4.27m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
