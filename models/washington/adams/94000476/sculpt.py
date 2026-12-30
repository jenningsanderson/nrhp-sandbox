#!/usr/bin/env python3
"""Ritzville High School — manual bespoke sculpt, adams County WA.
S7: 2-story Collegiate Gothic brick salmon veneer metal cornice coping parapets, tower-like entry stepped crown, symmetrical sash, brick arch portico steps piers, ~35ft parapet. Photo p1 distant/cover.
Footprint (Overture 2026-12-16.0, GERS c84fdaae-0b71-4b6e-9550-d971e87ce8a7): 48.0x22.0 m in frame az 90,
area 967 m2, fill 0.49; sculpt origin = footprint vertex-mean
anchor [-118.3716509, 47.1232638]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'c84fdaae-0b71-4b6e-9550-d971e87ce8a7','version':2,
  'outline':[[-118.3717257,47.1229961],[-118.3714863,47.1231918],[-118.3715641,47.1232359],[-118.3714643,47.1233175],[-118.3715341,47.1233571],[-118.3715044,47.1233813],[-118.3715967,47.1234336],[-118.371793,47.1232732],[-118.3718338,47.1232963],[-118.3720064,47.1231551],[-118.3717257,47.1229961]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '94000476'; GERS = 'c84fdaae-0b71-4b6e-9550-d971e87ce8a7'; NAME = 'Ritzville High School'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -24, 24, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 10.7)
    f.walls_rect(X0, X1, Y0, Y1, 1.6, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-24, 24, -11, 11, 10.7)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.15, 10.7, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.6, 4.39, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 6.95, 9.74, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.6, 4.39, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 6.95, 9.74, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.6, 4.39, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 6.95, 9.74, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.6, 4.39, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 6.95, 9.74, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=1.6, h1=4.2, double=False, transom=True)
    f.steps([X0,Y0], [X1,Y0], 0.5, w=2.0, top=1.6, n=3)
    f.box("wall", -3.0, 3.0, Y0-0.6, Y0+0.6, 10.7, 12.6)  # tower-like stepped crown entry
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.6, 5.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.66, 0.48, 0.38, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 10.7, "totalHeightM": 10.7,
             "heightNote": 'Parapet 10.7m S7 35ft; crown 12.6m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.3716509, 47.1232638], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 10.7m S7 35ft; crown 12.6m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
