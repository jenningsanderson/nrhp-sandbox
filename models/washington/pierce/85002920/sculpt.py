#!/usr/bin/env python3
"""Sprague Building — manual bespoke sculpt, pierce County WA.
Photo: Sprague Building 4-story brick Romanesque arched ground floor corner. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 96d57e0f-73e5-4e52-8c2a-a9b40419b9b6): 31.7x31.5 m in frame az 81.5,
area 994 m2, fill 0.77; sculpt origin = footprint vertex-mean
anchor [-122.4372367, 47.2490624]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'96d57e0f-73e5-4e52-8c2a-a9b40419b9b6','version':2,
  'outline':[[-122.4370611,47.2492242],[-122.4374744,47.2491822],[-122.4374123,47.2489006],[-122.436999,47.2489426],[-122.4370611,47.2492242]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '85002920'; GERS = '96d57e0f-73e5-4e52-8c2a-a9b40419b9b6'; NAME = 'Sprague Building'
AZ = 81.5  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -15.84, 15.84, -15.73, 15.73  # footprint bounds in local frame, m
POLY = [[15.81, 15.73], [-15.84, 15.73], [-15.81, -15.73], [15.84, -15.73]]  # actual footprint ring in local frame (fill 0.77)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 15.8)
    f.flat_roof(-15.84, 15.84, -15.73, 15.73, 15.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.25, 15.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 4 floor(s), sides 7 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.8, 0.35, 3.36, mullions=3)  # storefront bay
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 5.13, 7.19)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 9.09, 11.14)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 13.04, 15.09)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.36)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 5.13, 7.19)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 9.09, 11.14)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 13.04, 15.09)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.36)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 5.13, 7.19)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 9.09, 11.14)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 13.04, 15.09)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.36)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 5.13, 7.19)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 9.09, 11.14)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 13.04, 15.09)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.2, 5.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 9.0, 9.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.6, 12.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.42, 0.34, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 15.8, "totalHeightM": 15.8,
             "heightNote": 'Parapet 15.8m; Overture h 17.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4372367, 47.2490624], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 15.8m; Overture h 17.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
