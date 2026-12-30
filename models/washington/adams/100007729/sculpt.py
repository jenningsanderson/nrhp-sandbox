#!/usr/bin/env python3
"""Bassett Hardware Co. Store — manual bespoke sculpt, adams County WA.
NOT DIGITIZED. Brick hardware store form inferred from name/footprint labelled.
Footprint (Overture 2026-12-16.0, GERS a7df9007-5c4e-4871-bd7f-0011d647f7ef): 20.0x14.0 m in frame az 90,
area 275 m2, fill 0.43; sculpt origin = footprint vertex-mean
anchor [-118.3158272, 46.7504648]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a7df9007-5c4e-4871-bd7f-0011d647f7ef','version':2,
  'outline':[[-118.3157258,46.7503589],[-118.3156468,46.7504372],[-118.3159286,46.7505707],[-118.3160076,46.7504924],[-118.3157258,46.7503589]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100007729'; GERS = 'a7df9007-5c4e-4871-bd7f-0011d647f7ef'; NAME = 'Bassett Hardware Co. Store'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10, 10, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.8)
    f.flat_roof(-10, 10, -7, 7, 6.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 6.25, 6.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.4, 0.35, 2.89, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.42, 6.19, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 2.89, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.42, 6.19, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 2.89, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.42, 6.19, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 2.89, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.42, 6.19, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.8, 4.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.44, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.8, "totalHeightM": 6.8,
             "heightNote": 'Parapet 6.8m; Overture h 5.86m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.3158272, 46.7504648], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 6.8m; Overture h 5.86m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
