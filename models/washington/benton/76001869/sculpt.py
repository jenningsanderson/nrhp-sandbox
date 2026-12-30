#!/usr/bin/env python3
"""Benton County Courthouse — manual bespoke sculpt, benton County WA.
S7: reinforced concrete striated brick, white terra cotta classical, 90x70ft rectangle, 7 bays north, daylight basement belt course, brick parapet flat roof, central portico Ionic columns balcony. Photo: brick courthouse portico pediment.
Footprint (Overture 2026-12-16.0, GERS 071cb8fc-8b1b-4438-96e4-04af7ec7686d): 29.6x22.0 m in frame az 90.0,
area 648 m2, fill 1.0; sculpt origin = footprint vertex-mean
anchor [-119.7706034, 46.2034821]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'071cb8fc-8b1b-4438-96e4-04af7ec7686d','version':1,
  'outline':[[-119.7704116,46.2033829],[-119.7704116,46.2035813],[-119.7707952,46.2035813],[-119.7707952,46.2033829],[-119.7704116,46.2033829]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '76001869'; GERS = '071cb8fc-8b1b-4438-96e4-04af7ec7686d'; NAME = 'Benton County Courthouse'
AZ = 90.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14.8, 14.8, -11.0, 11.0  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 12.8)
    f.walls_rect(X0, X1, Y0, Y1, 3.4, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-14.8, 14.8, -11.0, 11.0, 12.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.25, 12.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.28, 3.5, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.55, 7.77, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 9.81, 12.03, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.28, 3.5, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.55, 7.77, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 9.81, 12.03, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.28, 3.5, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.55, 7.77, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 9.81, 12.03, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.28, 3.5, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.55, 7.77, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 9.81, 12.03, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("trim", -3.2, 3.2, Y0-1.0, Y0+0.2, 11.6, 12.3)  # portico entablature
    for cx in (-2.6, 2.6):
        f.column(cx, Y0-0.7, 4.2, 11.6, r=0.28)  # Ionic columns read
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.2, 4.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.4, 8.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.38, 0.3, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 12.8, "totalHeightM": 12.8,
             "heightNote": 'Parapet 12.8m 3 stories photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.7706034, 46.2034821], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 12.8m 3 stories photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
