#!/usr/bin/env python3
"""Schultz Apartments — manual bespoke sculpt, pierce County WA.
Photo: 3-story apartments flat roof balconies corner. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 922205ad-3fbb-4222-a8f1-2de171c76ff0): 23.0x14.6 m in frame az 81.0,
area 335 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4503275, 47.2509209]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'922205ad-3fbb-4222-a8f1-2de171c76ff0','version':2,
  'outline':[[-122.4504928,47.2509697],[-122.4504622,47.2508394],[-122.4501622,47.250872],[-122.4501927,47.2510024],[-122.4504928,47.2509697]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000228'; GERS = '922205ad-3fbb-4222-a8f1-2de171c76ff0'; NAME = 'Schultz Apartments'
AZ = 81.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11.5, 11.5, -7.29, 7.29  # footprint bounds in local frame, m
POLY = [[-11.5, 7.29], [-11.48, -7.29], [11.5, -7.29], [11.48, 7.29]]  # actual footprint ring in local frame (fill 0.74)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 10.8)
    f.flat_roof(-11.5, 11.5, -7.29, 7.29, 10.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.25, 10.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.68, 6.55, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.28, 10.15, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.68, 6.55, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.28, 10.15, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.68, 6.55, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.28, 10.15, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.68, 6.55, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.28, 10.15, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.8, 4.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.4, 7.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 10.8, "totalHeightM": 10.8,
             "heightNote": 'Parapet 10.8m; Overture h 7.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4503275, 47.2509209], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 10.8m; Overture h 7.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
