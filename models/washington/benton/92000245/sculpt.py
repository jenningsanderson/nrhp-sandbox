#!/usr/bin/env python3
"""Hanford B Reactor — manual bespoke sculpt, benton County WA.
S7: 105-B light-gray building-block industrial reinforced concrete/block/steel, concrete roof, large concrete work area west. Photo 1944: reactor block + tall stack.
Footprint (Overture 2026-12-16.0, GERS 0823f504-f378-4767-ab77-61d2d79e8f57): 52.0x40.0 m in frame az 90,
area 4236 m2, fill 0.73; sculpt origin = footprint vertex-mean
anchor [-119.647369, 46.6303956]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'0823f504-f378-4767-ab77-61d2d79e8f57','version':1,
  'outline':[[-119.6477805,46.630435],[-119.6478396,46.6304352],[-119.6478427,46.6299873],[-119.6474354,46.629986],[-119.6474347,46.6300946],[-119.6468041,46.6300926],[-119.6468018,46.6304283],[-119.6471393,46.6304294],[-119.6471381,46.6305966],[-119.6472127,46.6305968],[-119.6472124,46.6306473],[-119.6473721,46.6306478],[-119.6473725,46.6305804],[-119.6477796,46.6305817],[-119.6477805,46.630435]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '92000245'; GERS = '0823f504-f378-4767-ab77-61d2d79e8f57'; NAME = 'Hanford B Reactor'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -26, 26, -20, 20  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 18.0)
    f.flat_roof(-26, 26, -20, 20, 18.0)
    # openings: front 6 bays x 3 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 1.8, 4.92, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 7.8, 10.92, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 13.8, 16.92, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 1.8, 4.92, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 7.8, 10.92, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 13.8, 16.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 1.8, 4.92, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 7.8, 10.92, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 13.8, 16.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 1.8, 4.92, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 7.8, 10.92, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 13.8, 16.92, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -38, -26, -14, 14, 0, 12.0)  # west work area block
    f.cylinder(34, 0, 0, 62.0, r=1.6, mat="wall", seg=12)  # exhaust stack (photo)
    f.box("accent", -26, 26, Y0-0.2, Y0+0.2, 16.5, 18.0)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.7, 0.66, 1], "roofColor": [0.55, 0.53, 0.5, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 18.0, "totalHeightM": 62.0,
             "heightNote": 'Block 18m stack 62m inferred photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.647369, 46.6303956], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Block 18m stack 62m inferred photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
