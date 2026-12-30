#!/usr/bin/env python3
"""Central Elementary School — manual bespoke sculpt, pierce County WA.
S7: 3-story Collegiate Gothic brick school daylight basement stone, 8-story SE tower, flat roofs, quoins buttresses lancet tracery, 1967 addition. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS d37d1345-6ea8-43ca-937d-6cdb301ed86e): 60.0x28.0 m in frame az 90,
area 2549 m2, fill 0.5; sculpt origin = footprint vertex-mean
anchor [-122.4458929, 47.256307]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d37d1345-6ea8-43ca-937d-6cdb301ed86e','version':3,
  'outline':[[-122.4458455,47.2566778],[-122.446321,47.256626],[-122.4462953,47.2565174],[-122.4459883,47.2565508],[-122.4459295,47.256305],[-122.4458739,47.2560674],[-122.4462665,47.2560246],[-122.4462278,47.2558611],[-122.4458019,47.2559075],[-122.4458112,47.2559467],[-122.445608,47.2559689],[-122.4456386,47.2560981],[-122.4455942,47.256103],[-122.4457072,47.2565801],[-122.4456956,47.2565813],[-122.4457256,47.256708],[-122.4458494,47.2566945],[-122.4458455,47.2566778]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '13000998'; GERS = 'd37d1345-6ea8-43ca-937d-6cdb301ed86e'; NAME = 'Central Elementary School'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -30, 30, -14, 14  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 13.6)
    f.walls_rect(X0, X1, Y0, Y1, 2.6, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-30, 30, -14, 14, 13.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 13.05, 13.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 1.36, 3.72)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 5.89, 8.25)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 10.43, 12.78)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 1.36, 3.72)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 5.89, 8.25)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 10.43, 12.78)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 1.36, 3.72)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 5.89, 8.25)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 10.43, 12.78)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 1.36, 3.72)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 5.89, 8.25)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 10.43, 12.78)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): 8-story SE tower Collegiate Gothic
    f.walls_rect(21.6, 31.2, -19.04, -8.96, 27.0)
    f.flat_roof(21.6, 31.2, -19.04, -8.96, 27.0)
    f.arch([21.6,-19.04], [31.2,-19.04], 0.5, 0.8, 24.8, 26.6)  # belfry opening
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 6.2, 6.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.0, 10.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.46, 0.38, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 13.6, "totalHeightM": 13.6,
             "heightNote": 'Eave 13.6m tower 29.5m; Overture h 14.22m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4458929, 47.256307], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 13.6m tower 29.5m; Overture h 14.22m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
