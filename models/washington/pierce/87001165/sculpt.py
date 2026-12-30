#!/usr/bin/env python3
"""Anderson Island School — manual bespoke sculpt, pierce County WA.
S7: wood hip-roof one-room school weatherboard, truncated hip cedar shingles exposed rafters, brick chimney SW, grouped sash north/west, east full-width hip porch turned posts two doors. Photo matches.
Footprint (Overture 2026-12-16.0, GERS 41957998-ebc1-4bdb-abf3-035b6651ae10): 16.8x9.2 m in frame az 90.0,
area 155 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-122.7049052, 47.1588347]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'41957998-ebc1-4bdb-abf3-035b6651ae10','version':2,
  'outline':[[-122.7047936,47.1588759],[-122.7050162,47.1588765],[-122.7050167,47.1587935],[-122.7047941,47.1587929],[-122.7047936,47.1588759]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '87001165'; GERS = '41957998-ebc1-4bdb-abf3-035b6651ae10'; NAME = 'Anderson Island School'
AZ = 90.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.4, 8.4, -4.6, 4.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.6)
    f.hip_roof(-8.4, 8.4, -4.6, 4.6, 3.6, 5.6, inset=3.86, over=0.35)
    # openings: front 2 bays x 1 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.08, 2.95, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.08, 2.95, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.08, 2.95, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.08, 2.95, mullions=2)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", 8.06, 13.44, -4.42, 4.42, 0, 0.5)
    f.shed_roof(8.06, 13.44, -4.42, 4.42, 3.0, 3.7, low_side='x1', over=0.25)
    f.column(13.19, -4.42, 0.5, 3.0, r=0.11)
    f.column(13.19, -1.47, 0.5, 3.0, r=0.11)
    f.column(13.19, 1.47, 0.5, 3.0, r=0.11)
    f.column(13.19, 4.42, 0.5, 3.0, r=0.11)
    f.chimney(-6.38, -3.22, 4.4, 6.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.84, 0.78, 1], "roofColor": [0.42, 0.4, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.6, "totalHeightM": 5.6,
             "heightNote": 'Eave 3.6m ridge 5.6m; Overture h 4.14m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.7049052, 47.1588347], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.6m ridge 5.6m; Overture h 4.14m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
