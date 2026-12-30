#!/usr/bin/env python3
"""Haddaway Hall — manual bespoke sculpt, pierce County WA.
S7: Jacobethan brick manor buttresses sandstone caps half-timber gables, flanking 3-story south gables, 3 dormers, tile roof, arched entry/loggia arcade. Photo: brick gable oriel arched entry.
Footprint (Overture 2026-12-16.0, GERS 978484ad-c262-46fe-846f-d76fd88a4176): 36.0x18.0 m in frame az 90,
area 973 m2, fill 0.29; sculpt origin = footprint vertex-mean
anchor [-122.4949986, 47.2886249]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'978484ad-c262-46fe-846f-d76fd88a4176','version':1,
  'outline':[[-122.4952388,47.2888375],[-122.4952685,47.2888168],[-122.4952817,47.2888241],[-122.4953514,47.2887778],[-122.4952334,47.2886979],[-122.4952584,47.2886803],[-122.4950966,47.2885708],[-122.4950691,47.2885875],[-122.4950259,47.2885603],[-122.4949956,47.2885803],[-122.4949568,47.2885548],[-122.4948982,47.2885954],[-122.4948579,47.2885708],[-122.4949716,47.2884893],[-122.4948982,47.2884395],[-122.4948552,47.2884678],[-122.4946487,47.288334],[-122.4945468,47.2884053],[-122.4947561,47.2885439],[-122.4947184,47.2885703],[-122.4948552,47.2886628],[-122.494874,47.2886512],[-122.4950292,47.2887531],[-122.4950484,47.28874],[-122.4951047,47.2887752],[-122.4951261,47.2887604],[-122.4952388,47.2888375]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '83003349'; GERS = '978484ad-c262-46fe-846f-d76fd88a4176'; NAME = 'Haddaway Hall'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -18, 18, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 9.6)
    f.walls_rect(-18.0, -10.08, -12.24, 0.9, 9.6)  # south gabled end
    f.gable_roof(-18.0, -10.08, -12.24, 0.9, 9.6, 13.0, axis='y', over=0.35)
    f.walls_rect(10.08, 18.0, -12.24, 0.9, 9.6)  # south gabled end
    f.gable_roof(10.08, 18.0, -12.24, 0.9, 9.6, 13.0, axis='y', over=0.35)
    f.gable_roof(-18, 18, -9, 9, 9.6, 13.8, axis='x', over=0.35)
    # openings: front 7 bays x 3 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 0.96, 2.62, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 4.16, 5.82, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 7.36, 9.02, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 0.96, 2.62, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 4.16, 5.82, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 7.36, 9.02, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 0.96, 2.62, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 4.16, 5.82, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 7.36, 9.02, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 0.96, 2.62, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 4.16, 5.82, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 7.36, 9.02, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-15.84, 0.0, 12.6, 15.0, w=0.75)
    f.chimney(15.84, 0.0, 12.6, 15.0, w=0.75)
    f.box("wall", -11.35, -10.25, -6.36, -5.16, 9.4, 10.75)  # dormer
    f.gable_roof(-11.35, -10.25, -6.36, -5.16, 10.75, 11.35, axis="y", over=0.15)
    f.rect([-11.35,-6.36], [-10.25,-6.36], 0.5, 0.65, 9.75, 10.6, mullions=1)
    f.box("wall", -0.55, 0.55, -6.36, -5.16, 9.4, 10.75)  # dormer
    f.gable_roof(-0.55, 0.55, -6.36, -5.16, 10.75, 11.35, axis="y", over=0.15)
    f.rect([-0.55,-6.36], [0.55,-6.36], 0.5, 0.65, 9.75, 10.6, mullions=1)
    f.box("wall", 10.25, 11.35, -6.36, -5.16, 9.4, 10.75)  # dormer
    f.gable_roof(10.25, 11.35, -6.36, -5.16, 10.75, 11.35, axis="y", over=0.15)
    f.rect([10.25,-6.36], [11.35,-6.36], 0.5, 0.65, 9.75, 10.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.4, 0.32, 1], "roofColor": [0.42, 0.36, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 9.6, "totalHeightM": 13.8,
             "heightNote": 'Eave 9.6m ridge 13.8m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4949986, 47.2886249], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 9.6m ridge 13.8m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
