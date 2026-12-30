#!/usr/bin/env python3
"""Creaser Hotel — manual bespoke sculpt, ferry County WA.
S7: 2-story gable frame shiplap, hip porch two sides bracketed posts pierced bargeboards, 1-story gable addition east, brick chimney, 2/2 sash. Photo: gable front porch.
Footprint (Overture 2026-12-16.0, GERS a9dc6e34-7efc-4003-bc38-ca920d231fab): 14.4x8.5 m in frame az 84.8,
area 122 m2, fill 0.83; sculpt origin = footprint vertex-mean
anchor [-118.7353831, 48.6472865]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a9dc6e34-7efc-4003-bc38-ca920d231fab','version':2,
  'outline':[[-118.7354856,48.6473188],[-118.7354751,48.6472424],[-118.7352806,48.6472541],[-118.7352911,48.6473305],[-118.7354856,48.6473188]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004211'; GERS = 'a9dc6e34-7efc-4003-bc38-ca920d231fab'; NAME = 'Creaser Hotel'
AZ = 84.8  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.22, 7.22, -4.26, 4.26  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.8)
    f.walls_rect(2.17, 7.94, -2.13, 2.98, 3.2)  # 1-story rear addition
    f.gable_roof(2.17, 7.94, -2.13, 2.98, 3.2, 4.8, axis='x', over=0.35)
    f.gable_roof(-7.22, 7.22, -4.26, 4.26, 5.8, 8.6, axis='y', over=0.35)
    # openings: front 2 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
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
    f.box("trim", -6.93, 6.93, -6.82, -4.26, 0, 0.4)
    f.shed_roof(-6.93, 6.93, -6.82, -4.26, 3.0, 3.7, low_side='y0', over=0.25)
    f.column(-6.93, -6.57, 0.4, 3.0, r=0.11)
    f.column(-2.31, -6.57, 0.4, 3.0, r=0.11)
    f.column(2.31, -6.57, 0.4, 3.0, r=0.11)
    f.column(6.93, -6.57, 0.4, 3.0, r=0.11)
    f.chimney(0.0, 0.0, 7.4, 9.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.84, 0.78, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.8, "totalHeightM": 8.6,
             "heightNote": 'Eave 5.8m ridge 8.6m; Overture h 4.60m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.7353831, 48.6472865], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.8m ridge 8.6m; Overture h 4.60m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
