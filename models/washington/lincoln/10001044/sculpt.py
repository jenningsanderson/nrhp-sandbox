#!/usr/bin/env python3
"""Lincoln Hotel — manual bespoke sculpt, lincoln County WA.
S7 text-only: 2-story south/3-story north brick SRO hotel, basalt foundation, flat roof ornate brick parapet perimeter chimneys, symmetrical south/east, centre recessed entry, storefront, 1/1 sash brick arches.
Footprint (Overture 2026-12-16.0, GERS 9faeb1bd-821e-4552-a360-56e80ebf56d4): 25.0x17.9 m in frame az 0.7,
area 448 m2, fill 0.98; sculpt origin = footprint vertex-mean
anchor [-118.2549135, 47.479091]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'9faeb1bd-821e-4552-a360-56e80ebf56d4','version':2,
  'outline':[[-118.2547922,47.4792029],[-118.2550308,47.4792047],[-118.2550347,47.4789791],[-118.2547961,47.4789772],[-118.2547922,47.4792029]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '10001044'; GERS = '9faeb1bd-821e-4552-a360-56e80ebf56d4'; NAME = 'Lincoln Hotel'
AZ = 0.7  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12.51, 12.51, -8.95, 8.95  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 8.4)
    f.walls_rect(X0, X1, Y0, Y1, 1.2, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-12.51, 12.51, -8.95, 8.95, 8.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.85, 8.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 6 bays x 2 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.2, 0.35, 3.57, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.46, 7.64, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.46, 7.64, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.46, 7.64, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.46, 7.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-8.76, 0.0, 7.2, 9.6, w=0.75)
    f.chimney(0.0, 0.0, 7.2, 9.6, w=0.75)
    f.chimney(8.76, 0.0, 7.2, 9.6, w=0.75)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.36, 0.28, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 8.4, "totalHeightM": 8.4,
             "heightNote": 'Parapet 8.4m; Overture h 6.75m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.2549135, 47.479091], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 8.4m; Overture h 6.75m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
