#!/usr/bin/env python3
"""Northern Pacific Office Building — manual bespoke sculpt, pierce County WA.
S7/photo: 3-story brick/stucco/stone HQ 4-story cylindrical tower north lantern, bracketed entablature ashlar foundation. Photo: round tower.
Footprint (Overture 2026-12-16.0, GERS 5a8c1158-5a40-4065-aacc-e40706c9539e): 36.0x16.0 m in frame az 90,
area 835 m2, fill 0.51; sculpt origin = footprint vertex-mean
anchor [-122.4393173, 47.2576311]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'5a8c1158-5a40-4065-aacc-e40706c9539e','version':2,
  'outline':[[-122.4394989,47.2576535],[-122.4394716,47.2576454],[-122.4394658,47.2575826],[-122.4394173,47.2575871],[-122.4394114,47.2575191],[-122.4394031,47.2575017],[-122.4393885,47.2574884],[-122.4393777,47.2574825],[-122.4393549,47.2574748],[-122.4393372,47.2574717],[-122.4393242,47.2574109],[-122.4389929,47.2574434],[-122.439007,47.2574557],[-122.4390269,47.2574674],[-122.4390472,47.2574734],[-122.4390695,47.2574745],[-122.4390722,47.2575179],[-122.4391105,47.2575218],[-122.4391172,47.2575786],[-122.439133,47.2575922],[-122.4391498,47.2576011],[-122.4391688,47.2576073],[-122.4391909,47.2576106],[-122.4392055,47.2577026],[-122.4392675,47.2577277],[-122.4392805,47.2577397],[-122.4392944,47.2577475],[-122.4393013,47.2577499],[-122.4393107,47.2577518],[-122.4393206,47.2577515],[-122.4393287,47.2577502],[-122.4393446,47.2577442],[-122.4393639,47.2577315],[-122.439371,47.2577404],[-122.4393912,47.2577554],[-122.4394174,47.2577652],[-122.4394318,47.2577678],[-122.4394616,47.2577682],[-122.43949,47.2577621],[-122.4395026,47.2577569],[-122.4395236,47.2577425],[-122.4395367,47.2577246],[-122.4395408,47.2577046],[-122.4395353,47.2576847],[-122.4395209,47.2576672],[-122.4394989,47.2576535]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '76001901'; GERS = '5a8c1158-5a40-4065-aacc-e40706c9539e'; NAME = 'Northern Pacific Office Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -18, 18, -8, 8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 13.6)
    f.walls_rect(X0, X1, Y0, Y1, 2.8, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-18, 18, -8, 8, 13.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 13.05, 13.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 8 bays x 3 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.36, 3.72, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.89, 8.25, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 10.43, 12.78, mullions=2)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.36, 3.72, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.89, 8.25, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 10.43, 12.78, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.36, 3.72, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.89, 8.25, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 10.43, 12.78, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.36, 3.72, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.89, 8.25, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 10.43, 12.78, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(-17.0, 0, 0, 15.5, r=6.5, mat="wall", seg=18)  # cylindrical tower north
    f.cylinder(-17.0, 0, 15.5, 18.6, r=4.6, mat="roof", seg=18, r_top=0.6)  # lantern
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.8, 6.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 9.8, 10.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.62, 0.5, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 13.6, "totalHeightM": 13.6,
             "heightNote": 'Eave 13.6m lantern 18.6m; Overture h 14.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4393173, 47.2576311], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 13.6m lantern 18.6m; Overture h 14.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
