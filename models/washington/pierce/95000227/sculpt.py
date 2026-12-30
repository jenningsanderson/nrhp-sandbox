#!/usr/bin/env python3
"""McIlvaine Apartments — manual bespoke sculpt, pierce County WA.
Photo: 3-story brick apartments flat roof corner bays. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 75b9ea0c-244c-4560-a304-fc41f75827f6): 17.2x14.8 m in frame az 170.6,
area 255 m2, fill 0.76; sculpt origin = footprint vertex-mean
anchor [-122.4504632, 47.2540618]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'75b9ea0c-244c-4560-a304-fc41f75827f6','version':2,
  'outline':[[-122.4505419,47.2539744],[-122.4503482,47.2539956],[-122.4503845,47.2541493],[-122.4505782,47.2541281],[-122.4505419,47.2539744]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000227'; GERS = '75b9ea0c-244c-4560-a304-fc41f75827f6'; NAME = 'McIlvaine Apartments'
AZ = 170.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.62, 8.62, -7.4, 7.4  # footprint bounds in local frame, m
POLY = [[8.61, -7.4], [8.62, 7.4], [-8.61, 7.4], [-8.62, -7.4]]  # actual footprint ring in local frame (fill 0.76)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 11.4)
    f.flat_roof(-8.62, 8.62, -7.4, 7.4, 11.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.85, 11.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 6 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.74, 10.72, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.0, 4.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.8, 8.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.44, 0.36, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.4, "totalHeightM": 11.4,
             "heightNote": 'Parapet 11.4m; Overture h 7.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4504632, 47.2540618], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.4m; Overture h 7.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
