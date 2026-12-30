#!/usr/bin/env python3
"""Harrington Bank Block and Opera House — manual bespoke sculpt, lincoln County WA.
S7: 2-story brick bank/opera, 50x40ft, steep hip over auditorium, pediments stone lintels arched entry, cornice dentil frieze, stringcourse, storefronts transoms, three hipped dormers south slope. Photo: brick block steep roof dormers storefronts.
Footprint (Overture 2026-12-16.0, GERS afc5a19c-3ccc-4c4f-8f02-324cbea0b045): 28.3x21.9 m in frame az 90.2,
area 620 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-118.2549517, 47.4800581]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'afc5a19c-3ccc-4c4f-8f02-324cbea0b045','version':2,
  'outline':[[-118.2547641,47.4799585],[-118.2547626,47.4801564],[-118.2551393,47.4801577],[-118.2551408,47.4799598],[-118.2547641,47.4799585]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '92001288'; GERS = 'afc5a19c-3ccc-4c4f-8f02-324cbea0b045'; NAME = 'Harrington Bank Block and Opera House'
AZ = 90.2  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14.16, 14.16, -10.95, 10.95  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 8.6)
    f.hip_roof(-14.16, 14.16, -10.95, 10.95, 8.6, 12.8, inset=9.2, over=0.35)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.05, 8.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 6 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 0.35, 3.65, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.59, 7.83, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.65, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.59, 7.83, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.65, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.59, 7.83, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.65, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.59, 7.83, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -7.63, -6.53, -7.61, -6.41, 8.4, 9.75)  # dormer
    f.gable_roof(-7.63, -6.53, -7.61, -6.41, 9.75, 10.35, axis="y", over=0.15)
    f.rect([-7.63,-7.61], [-6.53,-7.61], 0.5, 0.65, 8.75, 9.6, mullions=1)
    f.box("wall", -0.55, 0.55, -7.61, -6.41, 8.4, 9.75)  # dormer
    f.gable_roof(-0.55, 0.55, -7.61, -6.41, 9.75, 10.35, axis="y", over=0.15)
    f.rect([-0.55,-7.61], [0.55,-7.61], 0.5, 0.65, 8.75, 9.6, mullions=1)
    f.box("wall", 6.53, 7.63, -7.61, -6.41, 8.4, 9.75)  # dormer
    f.gable_roof(6.53, 7.63, -7.61, -6.41, 9.75, 10.35, axis="y", over=0.15)
    f.rect([6.53,-7.61], [7.63,-7.61], 0.5, 0.65, 8.75, 9.6, mullions=1)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.4, 4.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.4, 0.32, 1], "roofColor": [0.34, 0.32, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 8.6, "totalHeightM": 12.8,
             "heightNote": 'Eave 8.6m ridge 12.8m; Overture h 10.56m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.2549517, 47.4800581], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 8.6m ridge 12.8m; Overture h 10.56m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
