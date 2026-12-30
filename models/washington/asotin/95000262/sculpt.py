#!/usr/bin/env python3
"""Grande Ronde River Bridge (95000262) — manual bespoke sculpt, asotin County WA.
S7: riveted steel girder bridge, steel + reinforced concrete (structure, Bridges of Washington MPS). Photo viewed: flat concrete deck on two massive concrete piers over Grande Ronde River, low parapets, no truss/towers.
Footprint (Overture 2026-12-16.0, GERS b4582b0f-b104-4195-88a1-740a3fd6d041): 28.0x6.4 m in frame az 48.6,
area 244 m2, fill 0.47; sculpt origin = footprint vertex-mean
anchor [-117.2539988, 46.0413712]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b4582b0f-b104-4195-88a1-740a3fd6d041','version':1,
  'outline':[[-117.254047,46.0412694],[-117.2538478,46.0413933],[-117.2539505,46.0414729],[-117.2541498,46.041349],[-117.254047,46.0412694]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000262'; GERS = 'b4582b0f-b104-4195-88a1-740a3fd6d041'; NAME = 'Grande Ronde River Bridge'
AZ = 48.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14, 14, -3.2, 3.2  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 1.0)
    f.flat_roof(-14, 14, -3.2, 3.2, 1.0)
    # openings: front 1 bays x 1 floor(s), sides 1 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.3, 0.75, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.3, 0.75, mullions=2)
    for t in [0.5]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.3, 0.75, mullions=2)
    for t in [0.5]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.3, 0.75, mullions=2)
    f.box("trim", X0, X1, Y0, Y1, 6.6, 7.5)  # concrete deck (photo)
    f.box("accent", X0, X1, Y0-0.15, Y0+0.15, 7.5, 8.3)  # parapet rail
    f.box("accent", X0, X1, Y1-0.15, Y1+0.15, 7.5, 8.3)
    for px in (-7.0, 7.0):
        f.box("wall", px-0.9, px+0.9, Y0+0.4, Y1-0.4, 0, 6.6)  # concrete piers in river (photo)
    f.box("accent", X0, X1, -0.5, 0.5, 5.6, 6.6)  # riveted steel girder line
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.55, 0.52, 1], "roofColor": [0.3, 0.3, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 1.0, "totalHeightM": 7.5,
             "heightNote": 'Deck 7.5m above pier base by photo; Overture height absent.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-117.2539988, 46.0413712], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Deck 7.5m above pier base by photo; Overture height absent.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
