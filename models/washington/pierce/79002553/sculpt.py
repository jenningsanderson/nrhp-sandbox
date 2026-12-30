#!/usr/bin/env python3
"""Bowes Building — manual bespoke sculpt, pierce County WA.
S7/photo: 3-story classical commercial pilasters window bays volutes capitals concrete third story, storefronts. Photo: ornate light facade corner.
Footprint (Overture 2026-12-16.0, GERS d1a37006-8abd-44ca-96cb-ab580c4039ae): 38.0x13.2 m in frame az 90,
area 284 m2, fill 0.56; sculpt origin = footprint vertex-mean
anchor [-122.4379995, 47.2554191]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d1a37006-8abd-44ca-96cb-ab580c4039ae','version':2,
  'outline':[[-122.4377626,47.2554787],[-122.4382519,47.2554273],[-122.4382364,47.2553594],[-122.4377471,47.2554108],[-122.4377626,47.2554787]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '79002553'; GERS = 'd1a37006-8abd-44ca-96cb-ab580c4039ae'; NAME = 'Bowes Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -19, 19, -6.6, 6.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 12.6)
    f.flat_roof(-19, 19, -6.6, 6.6, 12.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.05, 12.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 3 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.6, 0.35, 3.57, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.46, 7.64, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 9.66, 11.84, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.46, 7.64, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 9.66, 11.84, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.46, 7.64, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 9.66, 11.84, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.46, 7.64, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 9.66, 11.84, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.4, 4.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.6, 8.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.78, 0.68, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 12.6, "totalHeightM": 12.6,
             "heightNote": 'Parapet 12.6m photo; Overture h 7.17m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4379995, 47.2554191], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 12.6m photo; Overture h 7.17m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
