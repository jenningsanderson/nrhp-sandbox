#!/usr/bin/env python3
"""Holy Trinity Orthodox Church — manual bespoke sculpt, pierce County WA.
S7: frame Gothic church 19x46ft weatherboard wood shingles steep gable lancet windows, pedimented portico, octagonal belfry onion dome Slavic cross. Photo matches.
Footprint (Overture 2026-12-16.0, GERS ac2529fe-dbc5-493c-be24-26cccb29779d): 14.0x5.8 m in frame az 90,
area 240 m2, fill 0.87; sculpt origin = footprint vertex-mean
anchor [-122.0464093, 47.1084382]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'ac2529fe-dbc5-493c-be24-26cccb29779d','version':2,
  'outline':[[-122.0465002,47.1085202],[-122.0464996,47.1084296],[-122.0464379,47.1084298],[-122.0464374,47.1083641],[-122.0462899,47.1083646],[-122.046291,47.1085209],[-122.0465002,47.1085202]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '89001606'; GERS = 'ac2529fe-dbc5-493c-be24-26cccb29779d'; NAME = 'Holy Trinity Orthodox Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -2.9, 2.9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.4)
    f.gable_roof(-7, 7, -2.9, 2.9, 4.4, 7.6, axis='x', over=0.35)
    # openings: front 1 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.32, 3.61)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.32, 3.61)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.32, 3.61)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.32, 3.61)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -10.08, -7.0, -1.16, 1.16, 0, 0.5)
    f.shed_roof(-10.08, -7.0, -1.16, 1.16, 3.2, 3.9, low_side='x0', over=0.25)
    f.column(-9.83, -1.16, 0.5, 3.2, r=0.11)
    f.column(-9.83, 1.16, 0.5, 3.2, r=0.11)
    f.cylinder(-6.2, 0, 7.2, 9.0, r=0.85, mat="trim", seg=8)  # belfry lantern
    f.cylinder(-6.2, 0, 9.0, 11.0, r=1.05, mat="roof", seg=8, r_top=0.12)  # onion/ogee dome simplified
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.4, "totalHeightM": 7.6,
             "heightNote": 'Eave 4.4m ridge 7.6m dome 11m; Overture h 4.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.0464093, 47.1084382], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.4m ridge 7.6m dome 11m; Overture h 4.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
