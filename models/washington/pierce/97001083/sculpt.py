#!/usr/bin/env python3
"""Woodbrook Hunt Club — manual bespoke sculpt, pierce County WA.
Photo: Woodbrook clubhouse low gable wraparound porch chimney. S7 cached; footprint includes kennels/grounds.
Footprint (Overture 2026-12-16.0, GERS fbc82a4c-fdf8-4878-96b0-adf0dc51eb76): 24.0x12.0 m in frame az 90,
area 1201 m2, fill 0.98; sculpt origin = footprint vertex-mean
anchor [-122.5223508, 47.1199739]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'fbc82a4c-fdf8-4878-96b0-adf0dc51eb76','version':2,
  'outline':[[-122.5221953,47.1197402],[-122.5222006,47.1202092],[-122.5225064,47.1202076],[-122.522501,47.1197386],[-122.5221953,47.1197402]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '97001083'; GERS = 'fbc82a4c-fdf8-4878-96b0-adf0dc51eb76'; NAME = 'Woodbrook Hunt Club'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12, 12, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.4)
    f.gable_roof(-12, 12, -6, 6, 3.4, 6.0, axis='x', over=0.35)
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
    f.box("trim", -11.52, 11.52, -10.08, -6.0, 0, 0.3)
    f.shed_roof(-11.52, 11.52, -10.08, -6.0, 2.9, 3.6, low_side='y0', over=0.25)
    f.column(-11.52, -9.83, 0.3, 2.9, r=0.11)
    f.column(-6.91, -9.83, 0.3, 2.9, r=0.11)
    f.column(-2.3, -9.83, 0.3, 2.9, r=0.11)
    f.column(2.3, -9.83, 0.3, 2.9, r=0.11)
    f.column(6.91, -9.83, 0.3, 2.9, r=0.11)
    f.column(11.52, -9.83, 0.3, 2.9, r=0.11)
    f.chimney(-10.56, 0.0, 4.8, 6.8, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.4, "totalHeightM": 6.0,
             "heightNote": 'Eave 3.4m ridge 6.0m; Overture h 4.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5223508, 47.1199739], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.4m ridge 6.0m; Overture h 4.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
