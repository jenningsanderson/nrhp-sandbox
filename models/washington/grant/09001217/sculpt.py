#!/usr/bin/env python3
"""Hartline School — manual bespoke sculpt, grant County WA.
S7: Colonial Revival brick school T-plan, raised basement, central Doric portico, repeated windows symmetry, gym/auditorium rear leg hip roof. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 78a4ae85-f02a-45d9-aa5e-7fc010299773): 60.0x18.0 m in frame az 90,
area 1400 m2, fill 0.62; sculpt origin = footprint vertex-mean
anchor [-119.1090289, 47.6861117]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'78a4ae85-f02a-45d9-aa5e-7fc010299773','version':2,
  'outline':[[-119.1087952,47.6863939],[-119.1090284,47.6863935],[-119.1090276,47.6861908],[-119.1092777,47.6861904],[-119.1092771,47.686028],[-119.1090163,47.6860284],[-119.1090156,47.685834],[-119.1087931,47.6858343],[-119.1087952,47.6863939]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '09001217'; GERS = '78a4ae85-f02a-45d9-aa5e-7fc010299773'; NAME = 'Hartline School'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -30, 30, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.walls_rect(X0, X1, Y0, Y1, 2.4, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(-7.2, 7.2, 8.1, 22.5, 7.0)  # gym/auditorium T leg hip roof
    f.hip_roof(-7.2, 7.2, 8.1, 22.5, 7.0, 9.2, inset=6.05, over=0.35)
    f.flat_roof(-30, 30, -9, 9, 7.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.05, 7.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 13 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.2, 0.26, 0.32, 0.38, 0.44, 0.5, 0.56, 0.62, 0.68, 0.74, 0.8, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.205, 0.271, 0.336, 0.402, 0.467, 0.533, 0.598, 0.664, 0.729, 0.795, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("trim", -3.4, 3.4, Y0-1.6, Y0+0.2, 6.8, 7.5)  # portico
    for cx in (-2.8,2.8):
        f.column(cx, Y0-1.3, 2.4, 6.8, r=0.26)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.2, 5.42, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 7.6,
             "heightNote": 'Parapet 7.6m; Overture h 6.28m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.1090289, 47.6861117], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 7.6m; Overture h 6.28m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
