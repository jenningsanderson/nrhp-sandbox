#!/usr/bin/env python3
"""Simpson Logging Company Locomotive No. 7 and Peninsular Railway Caboose No. 700 (84003532) — manual bespoke sculpt, mason County WA.
Object (locomotive No.7 + caboose No.700), not a building. Photo viewed: locomotive+caboose displayed beside street/building. Model is simplified locomotive (boiler, cab, stack, dome, drivers) + caboose (body, gable roof, cupola) centred on anchor; matched footprint is adjacent building/parcel.
Footprint (Overture 2026-12-16.0, GERS 2ecae1ab-20df-4874-8e3d-9468f6c8a3bb): 22.0x4.4 m in frame az 90,
area 878 m2, fill 0.8; sculpt origin = footprint vertex-mean
anchor [-123.1022519, 47.2127552]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'2ecae1ab-20df-4874-8e3d-9468f6c8a3bb','version':2,
  'outline':[[-123.1020353,47.2128737],[-123.1024163,47.2129076],[-123.1024685,47.2126367],[-123.1020875,47.2126028],[-123.1020353,47.2128737]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '84003532'; GERS = '2ecae1ab-20df-4874-8e3d-9468f6c8a3bb'; NAME = 'Simpson Logging Company Locomotive No. 7 and Peninsular Railway Caboose No. 700'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11, 11, -2.2, 2.2  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 0.6)
    f.flat_roof(-11, 11, -2.2, 2.2, 0.6)
    # openings: front 1 bays x 1 floor(s), sides 1 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.18, 0.35, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.18, 0.35, mullions=2)
    for t in [0.5]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.18, 0.35, mullions=2)
    for t in [0.5]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.18, 0.35, mullions=2)
    f.box("accent", -10.5, -1.0, -1.4, 1.4, 0.6, 1.5)  # locomotive frame
    f.cylinder(-6.5, 0, 2.4, 2.4, r=0.01, mat="wall", seg=4)  # placeholder removed below
    f.box("wall", -10.5, -3.5, -1.25, 1.25, 1.5, 3.1)  # boiler (boxed read)
    f.box("wall", -3.5, -1.0, -1.45, 1.45, 1.5, 4.3)  # cab
    f.box("roof", -3.8, -0.7, -1.7, 1.7, 4.3, 4.55)  # cab roof
    f.cylinder(-9.6, 0, 3.1, 4.6, r=0.34, mat="wall", seg=10)  # stack
    f.cylinder(-6.8, 0, 3.1, 3.9, r=0.5, mat="accent", seg=10)  # steam dome
    for wx in (-9.5,-7.5,-5.5,-2.2):
        f.cylinder(wx, -1.45, 0.15, 1.35, r=0.6, mat="accent", seg=12)
    f.box("wall", 0.5, 9.5, -1.5, 1.5, 0.8, 3.6)  # caboose body
    f.gable_roof(0.5, 9.5, -1.5, 1.5, 3.6, 4.15, axis="x", over=0.25)  # caboose roof
    f.box("wall", 3.6, 6.4, -1.1, 1.1, 4.0, 4.9)  # cupola
    for wx in (1.6, 8.4):
        f.cylinder(wx, -1.55, 0.1, 1.0, r=0.45, mat="accent", seg=12)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.22, 0.22, 0.22, 1], "roofColor": [0.3, 0.28, 0.26, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 0.6, "totalHeightM": 5.2,
             "heightNote": 'Caboose cupola 4.9m, stack 4.6m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-123.1022519, 47.2127552], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Caboose cupola 4.9m, stack 4.6m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
