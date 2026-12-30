#!/usr/bin/env python3
"""Point Defiance Lodge — manual bespoke sculpt, pierce County WA.
NOT DIGITIZED. Rustic lodge form inferred name/footprint labelled.
Footprint (Overture 2026-12-16.0, GERS 058a487b-486f-4300-bbc1-8f0c8a6606f4): 20.0x14.0 m in frame az 90,
area 271 m2, fill 0.58; sculpt origin = footprint vertex-mean
anchor [-122.5172326, 47.3051677]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'058a487b-486f-4300-bbc1-8f0c8a6606f4','version':2,
  'outline':[[-122.5173252,47.3051396],[-122.5173751,47.3050599],[-122.5171826,47.3050045],[-122.5171077,47.3051242],[-122.5171382,47.305133],[-122.5171255,47.3051532],[-122.51722,47.3051804],[-122.5172172,47.305188],[-122.517218,47.3051958],[-122.5172222,47.305203],[-122.5172296,47.305209],[-122.5172394,47.3052131],[-122.5172505,47.305215],[-122.517262,47.3052144],[-122.5172727,47.3052115],[-122.5172814,47.3052065],[-122.5172875,47.3051999],[-122.5173252,47.3051396]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100001518'; GERS = '058a487b-486f-4300-bbc1-8f0c8a6606f4'; NAME = 'Point Defiance Lodge'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10, 10, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.4)
    f.gable_roof(-10, 10, -7, 7, 5.4, 8.6, axis='x', over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.51, 4.91, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.51, 4.91, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.51, 4.91, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.51, 4.91, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -9.6, 9.6, -10.92, -7.0, 0, 0.4)
    f.shed_roof(-9.6, 9.6, -10.92, -7.0, 3.3, 4.0, low_side='y0', over=0.25)
    f.column(-9.6, -10.67, 0.4, 3.3, r=0.11)
    f.column(-5.76, -10.67, 0.4, 3.3, r=0.11)
    f.column(-1.92, -10.67, 0.4, 3.3, r=0.11)
    f.column(1.92, -10.67, 0.4, 3.3, r=0.11)
    f.column(5.76, -10.67, 0.4, 3.3, r=0.11)
    f.column(9.6, -10.67, 0.4, 3.3, r=0.11)
    f.chimney(-7.0, 0.0, 7.4, 9.4, w=0.75)
    f.chimney(7.0, 0.0, 7.4, 9.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.5, 0.4, 1], "roofColor": [0.42, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.4, "totalHeightM": 8.6,
             "heightNote": 'Eave 5.4m; Overture h 5.9m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5172326, 47.3051677], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.4m; Overture h 5.9m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
