#!/usr/bin/env python3
"""Carey, J. W., House — manual bespoke sculpt, benton County WA.
S7: 2-story Queen Anne cross plan intersecting gables, square tower pyramidal flared roof, clapboard, cedar shingles, tall narrow sash, two chimneys, wrap porch tower base, cutaway bays balconies. Photo: tower house porch.
Footprint (Overture 2026-12-16.0, GERS 6c956e03-6ac7-42df-9ed8-65854e7409b0): 12.0x10.0 m in frame az 90,
area 105 m2, fill 0.9; sculpt origin = footprint vertex-mean
anchor [-119.8025258, 46.1956192]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'6c956e03-6ac7-42df-9ed8-65854e7409b0','version':4,
  'outline':[[-119.8024839,46.1955394],[-119.8024916,46.1957008],[-119.8025677,46.195699],[-119.8025599,46.1955377],[-119.8024839,46.1955394]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '89002096'; GERS = '6c956e03-6ac7-42df-9ed8-65854e7409b0'; NAME = 'Carey, J. W., House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6, 6, -5, 5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.2)
    f.walls_rect(-6.0, -1.92, -3.0, 4.0, 5.4)  # cross gable wing
    f.gable_roof(-6.0, -1.92, -3.0, 4.0, 5.4, 7.8, axis='y', over=0.35)
    f.gable_roof(-6, 6, -5, 5, 6.2, 9.0, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -2.4, 5.4, -8.2, -5.0, 0, 0.5)
    f.shed_roof(-2.4, 5.4, -8.2, -5.0, 3.1, 3.8, low_side='y0', over=0.25)
    f.column(-2.4, -7.95, 0.5, 3.1, r=0.11)
    f.column(0.2, -7.95, 0.5, 3.1, r=0.11)
    f.column(2.8, -7.95, 0.5, 3.1, r=0.11)
    f.column(5.4, -7.95, 0.5, 3.1, r=0.11)
    # tower/belfry (evidence): square tower pyramidal flared eaves
    f.walls_rect(1.44, 4.32, -6.0, -2.0, 7.4)
    f.hip_roof(1.44, 4.32, -6.0, -2.0, 7.4, 11.2, inset=1.38, over=0.3)
    f.arch([1.44,-6.0], [4.32,-6.0], 0.5, 0.8, 5.2, 7.0)  # belfry opening
    f.chimney(-0.6, 0.0, 7.8, 9.8, w=0.75)
    f.chimney(-4.2, 1.0, 7.8, 9.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.4, 0.36, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 9.0,
             "heightNote": 'Eave 6.2m tower 11.2m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.8025258, 46.1956192], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m tower 11.2m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
