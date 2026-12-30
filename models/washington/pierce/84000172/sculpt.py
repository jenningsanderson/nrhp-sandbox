#!/usr/bin/env python3
"""Williams, Herbert, House — manual bespoke sculpt, pierce County WA.
S7 cached; photo distant house in field. Farmhouse form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS d8467cac-41b0-4aa2-90db-0c5907c3acc4): 16.0x12.0 m in frame az 90,
area 250 m2, fill 0.63; sculpt origin = footprint vertex-mean
anchor [-122.2323726, 47.2107537]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d8467cac-41b0-4aa2-90db-0c5907c3acc4','version':3,
  'outline':[[-122.2322623,47.2106681],[-122.2322384,47.2107794],[-122.2323096,47.2107864],[-122.232293,47.2108635],[-122.2324012,47.2108742],[-122.2324305,47.2107381],[-122.2324595,47.2107409],[-122.2324677,47.2107026],[-122.2324302,47.2106988],[-122.2324332,47.2106851],[-122.2322623,47.2106681]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '84000172'; GERS = 'd8467cac-41b0-4aa2-90db-0c5907c3acc4'; NAME = 'Williams, Herbert, House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.2)
    f.gable_roof(-8, 8, -6, 6, 6.2, 9.4, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.2, 7.2, -9.36, -6.0, 0, 0.5)
    f.shed_roof(-7.2, 7.2, -9.36, -6.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-7.2, -9.11, 0.5, 3.2, r=0.11)
    f.column(-3.6, -9.11, 0.5, 3.2, r=0.11)
    f.column(0.0, -9.11, 0.5, 3.2, r=0.11)
    f.column(3.6, -9.11, 0.5, 3.2, r=0.11)
    f.column(7.2, -9.11, 0.5, 3.2, r=0.11)
    f.chimney(0.0, 0.0, 8.2, 10.2, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 9.4,
             "heightNote": 'Eave 6.2m; Overture h 6.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.2323726, 47.2107537], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m; Overture h 6.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
