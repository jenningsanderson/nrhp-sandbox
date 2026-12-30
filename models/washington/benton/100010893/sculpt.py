#!/usr/bin/env python3
"""Post Office and Federal Office Building — manual bespoke sculpt, benton County WA.
NOT DIGITIZED. Footprint huge merged federal complex 7815m2; plain federal office block modelled centred labelled inference.
Footprint (Overture 2026-12-16.0, GERS ec7e101a-461d-4780-a3e1-2867883a642f): 60.0x26.0 m in frame az 90,
area 7815 m2, fill 0.56; sculpt origin = footprint vertex-mean
anchor [-119.2759719, 46.2775882]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'ec7e101a-461d-4780-a3e1-2867883a642f','version':3,
  'outline':[[-119.2763318,46.2779695],[-119.2760615,46.2779717],[-119.276057,46.2777005],[-119.2766125,46.2776993],[-119.2766111,46.2773681],[-119.276124,46.2773691],[-119.2761243,46.2770842],[-119.2760383,46.2770841],[-119.2760385,46.2767874],[-119.2755345,46.2767873],[-119.2755342,46.277314],[-119.2757066,46.2773141],[-119.2757065,46.2773699],[-119.2756415,46.27737],[-119.2756429,46.2777014],[-119.2756854,46.2777013],[-119.2756867,46.2777823],[-119.2756952,46.2783076],[-119.2761225,46.2783043],[-119.2761206,46.2781843],[-119.2763353,46.2781826],[-119.2763318,46.2779695]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100010893'; GERS = 'ec7e101a-461d-4780-a3e1-2867883a642f'; NAME = 'Post Office and Federal Office Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -30, 30, -13, 13  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.0)
    f.flat_roof(-30, 30, -13, 13, 11.0)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.45, 11.0, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.1, 3.01, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.77, 6.67, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.43, 10.34, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.1, 3.01, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.77, 6.67, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.43, 10.34, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.1, 3.01, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.77, 6.67, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.43, 10.34, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.1, 3.01, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.77, 6.67, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.43, 10.34, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.8, 4.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.4, 7.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.74, 0.68, 0.58, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.0, "totalHeightM": 11.0,
             "heightNote": 'Parapet 11m inferred; Overture h 4.83m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.2759719, 46.2775882], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11m inferred; Overture h 4.83m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
