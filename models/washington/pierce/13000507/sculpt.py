#!/usr/bin/env python3
"""Wilkeson Community House — manual bespoke sculpt, pierce County WA.
S7: Craftsman stone community house gable metal/asphalt dormers veranda stone bases end chimneys gym wing weatherboard. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS b98f941a-6239-4a16-8f79-7d83323f9ec3): 26.0x16.0 m in frame az 90,
area 447 m2, fill 0.59; sculpt origin = footprint vertex-mean
anchor [-122.0462901, 47.1041645]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b98f941a-6239-4a16-8f79-7d83323f9ec3','version':2,
  'outline':[[-122.0461395,47.1042937],[-122.0464618,47.1042197],[-122.0464168,47.1041287],[-122.0463502,47.104144],[-122.0463141,47.1040712],[-122.0460584,47.1041299],[-122.0461395,47.1042937]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '13000507'; GERS = 'b98f941a-6239-4a16-8f79-7d83323f9ec3'; NAME = 'Wilkeson Community House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13, 13, -8, 8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.4)
    f.walls_rect(X0, X1, Y0, Y1, 1.8, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(-13.0, -4.68, 0.8, 12.0, 5.0)  # gymnasium wing S7
    f.gable_roof(-13.0, -4.68, 0.8, 12.0, 5.0, 7.6, axis='x', over=0.35)
    f.gable_roof(-13, 13, -8, 8, 5.4, 8.8, axis='x', over=0.35)
    # openings: front 6 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.62, 4.43, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.62, 4.43, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.62, 4.43, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.62, 4.43, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -2.08, 3.12, -12.16, -8.0, 0, 0.5)
    f.shed_roof(-2.08, 3.12, -12.16, -8.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-2.08, -11.91, 0.5, 3.2, r=0.11)
    f.column(0.52, -11.91, 0.5, 3.2, r=0.11)
    f.column(3.12, -11.91, 0.5, 3.2, r=0.11)
    f.chimney(-11.96, 0.0, 7.6, 9.6, w=0.75)
    f.chimney(11.96, 0.0, 7.6, 9.6, w=0.75)
    f.box("wall", -5.75, -4.65, -5.72, -4.52, 5.2, 6.55)  # dormer
    f.gable_roof(-5.75, -4.65, -5.72, -4.52, 6.55, 7.15, axis="y", over=0.15)
    f.rect([-5.75,-5.72], [-4.65,-5.72], 0.5, 0.65, 5.55, 6.4, mullions=1)
    f.box("wall", 4.65, 5.75, -5.72, -4.52, 5.2, 6.55)  # dormer
    f.gable_roof(4.65, 5.75, -5.72, -4.52, 6.55, 7.15, axis="y", over=0.15)
    f.rect([4.65,-5.72], [5.75,-5.72], 0.5, 0.65, 5.55, 6.4, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.55, 0.46, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.4, "totalHeightM": 8.8,
             "heightNote": 'Eave 5.4m ridge 8.8m; Overture h 5.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.0462901, 47.1041645], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.4m ridge 8.8m; Overture h 5.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
