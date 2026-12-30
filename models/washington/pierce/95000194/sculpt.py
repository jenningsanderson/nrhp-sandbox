#!/usr/bin/env python3
"""Smith, Peter, Farm--Donation Land Claim — manual bespoke sculpt, pierce County WA.
S7 cached; photo farm field/tree only. Farmhouse form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS 950c4f7c-4716-4028-8deb-39249d24ac06): 16.0x11.0 m in frame az 90,
area 203 m2, fill 0.72; sculpt origin = footprint vertex-mean
anchor [-122.4613973, 47.1451598]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'950c4f7c-4716-4028-8deb-39249d24ac06','version':2,
  'outline':[[-122.4615413,47.1451639],[-122.4615429,47.1451056],[-122.4613294,47.1451029],[-122.4613283,47.145143],[-122.46128,47.1451424],[-122.4612777,47.1452281],[-122.4614386,47.1452301],[-122.4614404,47.1451627],[-122.4615413,47.1451639]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000194'; GERS = '950c4f7c-4716-4028-8deb-39249d24ac06'; NAME = 'Smith, Peter, Farm--Donation Land Claim'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -5.5, 5.5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.6)
    f.gable_roof(-8, 8, -5.5, 5.5, 5.6, 8.4, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.2, 7.2, -8.58, -5.5, 0, 0.5)
    f.shed_roof(-7.2, 7.2, -8.58, -5.5, 3.1, 3.8, low_side='y0', over=0.25)
    f.column(-7.2, -8.33, 0.5, 3.1, r=0.11)
    f.column(-3.6, -8.33, 0.5, 3.1, r=0.11)
    f.column(0.0, -8.33, 0.5, 3.1, r=0.11)
    f.column(3.6, -8.33, 0.5, 3.1, r=0.11)
    f.column(7.2, -8.33, 0.5, 3.1, r=0.11)
    f.chimney(0.0, 0.0, 7.2, 9.2, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.6, "totalHeightM": 8.4,
             "heightNote": 'Eave 5.6m; Overture h 5.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4613973, 47.1451598], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.6m; Overture h 5.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
