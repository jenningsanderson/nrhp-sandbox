#!/usr/bin/env python3
"""Tacoma Mausoleum — manual bespoke sculpt, pierce County WA.
Photo: Tacoma Mausoleum classical portico columns pediment long wings. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 17e16bea-861f-4610-b4a7-0acec9677b73): 72.0x26.0 m in frame az 90,
area 2545 m2, fill 0.85; sculpt origin = footprint vertex-mean
anchor [-122.4768463, 47.2086939]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'17e16bea-861f-4610-b4a7-0acec9677b73','version':2,
  'outline':[[-122.4763476,47.2087623],[-122.4763479,47.208808],[-122.4763534,47.2088225],[-122.4772104,47.2088196],[-122.4772105,47.2088276],[-122.477279,47.2088274],[-122.4772786,47.208781],[-122.47731,47.2087809],[-122.4773555,47.208751],[-122.477355,47.2087297],[-122.4773552,47.2087063],[-122.4773137,47.2086773],[-122.4772751,47.2086774],[-122.477273,47.2085585],[-122.47732,47.2085583],[-122.4773196,47.208501],[-122.4772769,47.2085011],[-122.4772769,47.2084992],[-122.4764033,47.2085021],[-122.4764043,47.2086348],[-122.4763511,47.208635],[-122.4763515,47.2086952],[-122.4763015,47.2086954],[-122.4763016,47.2087061],[-122.4762588,47.2087062],[-122.4762591,47.2087519],[-122.4763034,47.2087518],[-122.4763034,47.2087625],[-122.4763476,47.2087623]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '00000405'; GERS = '17e16bea-861f-4610-b4a7-0acec9677b73'; NAME = 'Tacoma Mausoleum'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -36, 36, -13, 13  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.gable_roof(-36, 36, -13, 13, 6.4, 9.0, axis='x', over=0.35)
    # openings: front 11 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.92, 5.25)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.92, 5.25)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.92, 5.25)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.92, 5.25)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -8.64, 8.64, -21.84, -13.0, 0, 0.6)
    f.shed_roof(-8.64, 8.64, -21.84, -13.0, 6.2, 6.9, low_side='y0', over=0.25)
    f.column(-8.64, -21.59, 0.6, 6.2, r=0.11)
    f.column(-2.88, -21.59, 0.6, 6.2, r=0.11)
    f.column(2.88, -21.59, 0.6, 6.2, r=0.11)
    f.column(8.64, -21.59, 0.6, 6.2, r=0.11)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.72, 1], "roofColor": [0.55, 0.52, 0.48, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 9.0,
             "heightNote": 'Eave 6.4m ridge 9.0m; Overture h 5.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4768463, 47.2086939], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m ridge 9.0m; Overture h 5.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
