#!/usr/bin/env python3
"""Parkland Lutheran Children's Home — manual bespoke sculpt, pierce County WA.
Photo: 2-story clapboard home cross gable entry porch. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 3162f761-75a7-435b-9b4a-ebaab47beb96): 20.4x13.1 m in frame az 91.1,
area 242 m2, fill 0.87; sculpt origin = footprint vertex-mean
anchor [-122.4311345, 47.1440658]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'3162f761-75a7-435b-9b4a-ebaab47beb96','version':2,
  'outline':[[-122.4312673,47.1441143],[-122.4312706,47.1439958],[-122.4310024,47.1439923],[-122.4309997,47.144089],[-122.4311338,47.1440907],[-122.4311332,47.1441126],[-122.4312673,47.1441143]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '96000838'; GERS = '3162f761-75a7-435b-9b4a-ebaab47beb96'; NAME = "Parkland Lutheran Children's Home"
AZ = 91.1  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10.2, 10.16, -7.9, 5.2  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.0)
    f.walls_rect(3.64, 10.16, -5.28, 3.24, 5.4)  # cross gable photo
    f.gable_roof(3.64, 10.16, -5.28, 3.24, 5.4, 8.0, axis='y', over=0.35)
    f.gable_roof(-10.2, 10.16, -7.9, 5.2, 6.0, 8.8, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.9, 5.46, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -2.46, 2.42, -11.31, -7.9, 0, 0.5)
    f.shed_roof(-2.46, 2.42, -11.31, -7.9, 3.1, 3.8, low_side='y0', over=0.25)
    f.column(-2.46, -11.06, 0.5, 3.1, r=0.11)
    f.column(2.42, -11.06, 0.5, 3.1, r=0.11)
    f.chimney(-0.02, -1.35, 7.6, 9.6, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.78, 0.68, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.0, "totalHeightM": 8.8,
             "heightNote": 'Eave 6.0m ridge 8.8m; Overture h 5.9m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4311345, 47.1440658], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.0m ridge 8.8m; Overture h 5.9m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
