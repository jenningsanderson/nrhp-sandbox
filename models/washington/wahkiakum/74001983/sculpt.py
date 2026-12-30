#!/usr/bin/env python3
"""Deep River Pioneer Lutheran Church — manual bespoke sculpt, wahkiakum County WA.
S7: three arched windows high each side, double ornate doors front, porch identical original, steeple ornamental cedar shingles. Photo: white gable church, tall dark spire tower front, round window, side arched windows.
Footprint (Overture 2026-12-16.0, GERS c5345629-22d6-4f5f-a684-e4d965160b51): 14.0x7.2 m in frame az 90,
area 131 m2, fill 0.47; sculpt origin = footprint vertex-mean
anchor [-123.6832117, 46.3596048]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'c5345629-22d6-4f5f-a684-e4d965160b51','version':5,
  'outline':[[-123.6831962,46.3595272],[-123.6831063,46.3595756],[-123.6832271,46.3596825],[-123.6833171,46.3596341],[-123.6831962,46.3595272]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '74001983'; GERS = 'c5345629-22d6-4f5f-a684-e4d965160b51'; NAME = 'Deep River Pioneer Lutheran Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -3.6, 3.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.4)
    f.gable_roof(-7, 7, -3.6, 3.6, 4.4, 7.2, axis='x', over=0.35)
    # openings: front 1 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.arch([X0,Y1], [X0,Y0], t, 0.9, 1.32, 3.61)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.9, 1.32, 3.61)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.9, 1.32, 3.61)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.9, 1.32, 3.61)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -10.36, -8.12, -1.15, 1.15, 0, 0.4)
    f.shed_roof(-10.36, -8.12, -1.15, 1.15, 3.0, 3.7, low_side='x0', over=0.25)
    f.column(-10.11, -1.15, 0.4, 3.0, r=0.11)
    f.column(-10.11, 1.15, 0.4, 3.0, r=0.11)
    # tower/belfry (evidence): engaged steeple, ornamental shingles, gold dome read as spire
    f.walls_rect(-8.4, -5.88, -1.3, 1.3, 8.6)
    f.cylinder(-7.14, 0.0, 8.6, 13.8, r=1.06, mat="roof", seg=8, r_top=0.05)
    f.arch([-8.4,1.3], [-8.4,-1.3], 0.5, 0.8, 6.4, 8.2)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.32, 0.3, 0.28, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.4, "totalHeightM": 7.2,
             "heightNote": 'Eave 4.4m spire 13.8m photo; Overture h 6.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-123.6832117, 46.3596048], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.4m spire 13.8m photo; Overture h 6.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
