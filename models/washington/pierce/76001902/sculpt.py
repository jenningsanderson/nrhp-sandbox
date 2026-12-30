#!/usr/bin/env python3
"""Pantages Theatre — manual bespoke sculpt, pierce County WA.
Photo: Pantages theatre/office block 5 stories light masonry marquee corner. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 7548e06f-e15f-47cb-9757-c21ab7ffe023): 48.0x32.0 m in frame az 90,
area 2856 m2, fill 0.64; sculpt origin = footprint vertex-mean
anchor [-122.4401991, 47.254717]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'7548e06f-e15f-47cb-9757-c21ab7ffe023','version':2,
  'outline':[[-122.4402004,47.2544036],[-122.4398651,47.2545211],[-122.4399293,47.2547957],[-122.4398995,47.2547989],[-122.4399991,47.2552419],[-122.4404967,47.2551877],[-122.4404288,47.2548746],[-122.4403254,47.2548834],[-122.4402853,47.2547048],[-122.4403265,47.2547004],[-122.4402947,47.2545693],[-122.4402742,47.254477],[-122.4402533,47.2544792],[-122.4402089,47.2544009],[-122.4402004,47.2544036]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '76001902'; GERS = '7548e06f-e15f-47cb-9757-c21ab7ffe023'; NAME = 'Pantages Theatre'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -24, 24, -16, 16  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 17.6)
    f.flat_roof(-24, 24, -16, 16, 17.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 17.05, 17.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 5 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.6, 0.35, 2.99, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.58, 6.41, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.1, 9.93, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 11.62, 13.45, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 15.14, 16.97, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 2.99, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.58, 6.41, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.1, 9.93, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 11.62, 13.45, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 15.14, 16.97, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 2.99, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.58, 6.41, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.1, 9.93, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 11.62, 13.45, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 15.14, 16.97, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 2.99, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.58, 6.41, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.1, 9.93, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 11.62, 13.45, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 15.14, 16.97, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", 6.0, 14.0, -4.0, 4.0, 17.6, 21.5)  # roof penthouse photo
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.2, 8.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.8, 12.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.0, 15.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.74, 0.64, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 17.6, "totalHeightM": 17.6,
             "heightNote": 'Parapet 17.6m; Overture h 12.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4401991, 47.254717], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 17.6m; Overture h 12.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
