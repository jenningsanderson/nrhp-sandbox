#!/usr/bin/env python3
"""Schooner SUVA — manual bespoke sculpt, island County WA.
Schooner object at wharf, not digitized text/photos. Simplified hull/cabin/two masts centred on footprint azimuth, labelled inference.
Footprint (Overture 2026-12-16.0, GERS b2789882-e069-4ed5-a8d0-7c6d83a7b379): 18.0x3.8 m in frame az 90,
area 82 m2, fill 0.87; sculpt origin = footprint vertex-mean
anchor [-122.688033, 48.2213525]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b2789882-e069-4ed5-a8d0-7c6d83a7b379','version':1,
  'outline':[[-122.6880663,48.2214296],[-122.688076,48.2213033],[-122.6880389,48.2213022],[-122.6879967,48.2213005],[-122.6879869,48.2214269],[-122.6880663,48.2214296]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100012445'; GERS = 'b2789882-e069-4ed5-a8d0-7c6d83a7b379'; NAME = 'Schooner SUVA'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -9, 9, -1.9, 1.9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 1.2)
    f.flat_roof(-9, 9, -1.9, 1.9, 1.2)
    # openings: front 1 bays x 1 floor(s), sides 1 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.36, 0.95, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.36, 0.95, mullions=2)
    for t in [0.5]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.36, 0.95, mullions=2)
    for t in [0.5]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.36, 0.95, mullions=2)
    f.box("wall", -8.5, 8.5, -1.7, 1.7, 0.6, 2.2)  # hull (boxed read)
    f.box("trim", -8.5, 8.5, -1.85, 1.85, 2.2, 2.45)  # deck
    f.box("wall", -2.5, 2.5, -1.2, 1.2, 2.45, 4.1)  # cabin
    for mx in (-5.5, 5.0):
        f.cylinder(mx, 0, 2.4, 15.5, r=0.16, mat="accent", seg=8)  # masts
    f.box("accent", -5.5, 5.0, -0.06, 0.06, 14.8, 15.0)  # rigging read
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.4, 0.36, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 1.2, "totalHeightM": 16.0,
             "heightNote": 'Mast 15.5m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.688033, 48.2213525], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Mast 15.5m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
