#!/usr/bin/env python3
"""Narada Falls Comfort Station — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; NPS rustic comfort station inferred labelled.
Footprint (Overture 2026-12-16.0, GERS a2af05f2-81b5-446a-8392-91fd897ed34d): 16.0x10.0 m in frame az 90,
area 130 m2, fill 0.47; sculpt origin = footprint vertex-mean
anchor [-121.7457327, 46.7754088]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a2af05f2-81b5-446a-8392-91fd897ed34d','version':2,
  'outline':[[-121.745863,46.7754025],[-121.7458245,46.7753453],[-121.7456025,46.7754151],[-121.7456409,46.7754724],[-121.745863,46.7754025]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000208'; GERS = 'a2af05f2-81b5-446a-8392-91fd897ed34d'; NAME = 'Narada Falls Comfort Station'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -5, 5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.4)
    f.gable_roof(-8, 8, -5, 5, 3.4, 6.2, axis='x', over=0.35)
    # openings: front 5 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.02, 2.79, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.02, 2.79, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.02, 2.79, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.02, 2.79, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.68, 7.68, -8.0, -5.0, 0, 0.3)
    f.shed_roof(-7.68, 7.68, -8.0, -5.0, 2.9, 3.6, low_side='y0', over=0.25)
    f.column(-7.68, -7.75, 0.3, 2.9, r=0.11)
    f.column(-4.61, -7.75, 0.3, 2.9, r=0.11)
    f.column(-1.54, -7.75, 0.3, 2.9, r=0.11)
    f.column(1.54, -7.75, 0.3, 2.9, r=0.11)
    f.column(4.61, -7.75, 0.3, 2.9, r=0.11)
    f.column(7.68, -7.75, 0.3, 2.9, r=0.11)
    f.chimney(0.0, 0.0, 5.0, 7.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.48, 0.38, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.4, "totalHeightM": 6.2,
             "heightNote": 'Eave 3.4m; Overture h 5.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.7457327, 46.7754088], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.4m; Overture h 5.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
