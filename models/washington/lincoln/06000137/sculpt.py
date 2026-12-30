#!/usr/bin/env python3
"""Almira Hotel — manual bespoke sculpt, lincoln County WA.
S7: 3-story unreinforced brick SRO hotel 1917, flat roof metal parapet wide eaves, symmetrical fenestration, street storefronts, joined 2-story brick north + 1-story west. Photo distant: long 3-story brick block.
Footprint (Overture 2026-12-16.0, GERS 69c52452-9117-4c8a-ae84-113ea8f92eca): 38.0x22.0 m in frame az 90,
area 1889 m2, fill 0.79; sculpt origin = footprint vertex-mean
anchor [-118.9414274, 47.7112272]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'69c52452-9117-4c8a-ae84-113ea8f92eca','version':2,
  'outline':[[-118.9417447,47.7110285],[-118.9412817,47.7110364],[-118.9412807,47.7110087],[-118.9410562,47.7110125],[-118.9410675,47.7113146],[-118.9410973,47.7113141],[-118.9411013,47.711422],[-118.9415838,47.7114138],[-118.9415794,47.7112974],[-118.9412917,47.7113022],[-118.9412867,47.7111698],[-118.9413112,47.7111694],[-118.9413122,47.7111964],[-118.9413992,47.7111949],[-118.9414001,47.7112171],[-118.9415656,47.7112143],[-118.9415684,47.7112893],[-118.9416066,47.7112887],[-118.9416093,47.7113588],[-118.941757,47.7113563],[-118.9417515,47.7112112],[-118.9417504,47.7111809],[-118.9417447,47.7110285]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '06000137'; GERS = '69c52452-9117-4c8a-ae84-113ea8f92eca'; NAME = 'Almira Hotel'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -19, 19, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.4)
    f.flat_roof(-19, 19, -11, 11, 11.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.85, 11.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.4, 0.35, 3.23, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.74, 10.72, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.9, 4.12, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.6, 7.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.38, 0.3, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.4, "totalHeightM": 11.4,
             "heightNote": 'Parapet 11.4m 3 stories; Overture h 3.96m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.9414274, 47.7112272], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.4m 3 stories; Overture h 3.96m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
