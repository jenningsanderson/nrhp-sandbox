#!/usr/bin/env python3
"""Franklin County Courthouse — manual bespoke sculpt, franklin County WA.
S7: two-story grey-buff brick terra cotta, daylight basement, parapet roof, paneled dome 36ft on polygonal drum clerestory, east Ionic portico, arched windows, bracketed cornice. Photo: domed block + modern annex.
Footprint (Overture 2026-12-16.0, GERS 29781709-49be-4d82-a7ff-5022bcdf9c9f): 32.0x22.0 m in frame az 90,
area 2343 m2, fill 0.65; sculpt origin = footprint vertex-mean
anchor [-119.0958905, 46.2370122]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'29781709-49be-4d82-a7ff-5022bcdf9c9f','version':1,
  'outline':[[-119.0958279,46.2371196],[-119.0961873,46.2371203],[-119.0961877,46.2370119],[-119.0963317,46.2370122],[-119.0963327,46.2367298],[-119.0959078,46.2367291],[-119.0959068,46.2369963],[-119.0958284,46.2369961],[-119.0958288,46.2368866],[-119.0954917,46.236886],[-119.095491,46.2370649],[-119.0954904,46.2372277],[-119.0958275,46.2372283],[-119.0958277,46.2371622],[-119.0958279,46.2371196]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '78002740'; GERS = '29781709-49be-4d82-a7ff-5022bcdf9c9f'; NAME = 'Franklin County Courthouse'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -16, 16, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 10.2)
    f.walls_rect(X0, X1, Y0, Y1, 1.6, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(16.0, 43.2, -9.9, 9.9, 8.2)  # modern annex plain
    f.flat_roof(16.0, 43.2, -9.9, 9.9, 8.2)
    f.flat_roof(-16, 16, -11, 11, 10.2)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 9.65, 10.2, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 2 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.4, 1.53, 4.18)
        f.arch([X1,Y0], [X1,Y1], t, 1.4, 6.63, 9.28)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.4, 1.53, 4.18)
        f.arch([X0,Y1], [X0,Y0], t, 1.4, 6.63, 9.28)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.4, 1.53, 4.18)
        f.arch([X0,Y0], [X1,Y0], t, 1.4, 6.63, 9.28)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.4, 1.53, 4.18)
        f.arch([X1,Y1], [X0,Y1], t, 1.4, 6.63, 9.28)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(0, 0, 10.2, 13.6, r=5.5, mat="wall", seg=12)  # drum
    f.cylinder(0, 0, 13.6, 19.4, r=5.8, mat="roof", seg=12, r_top=0.7)  # dome 36ft dia
    f.cylinder(0, 0, 19.4, 20.5, r=0.5, mat="trim", seg=8, r_top=0.1)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.6, 5.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.66, 0.56, 1], "roofColor": [0.4, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 10.2, "totalHeightM": 20.5,
             "heightNote": 'Parapet 10.2m dome 20.5m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.0958905, 46.2370122], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 10.2m dome 20.5m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
