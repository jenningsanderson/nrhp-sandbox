#!/usr/bin/env python3
"""Nihon Go Gakko — manual bespoke sculpt, pierce County WA.
S7: wood clapboard Japanese Language School 3 stories slope, crossed gable sawtooth saltbox, 4 chimneys, Palladian window entry pavilion. Photo streetscape only.
Footprint (Overture 2026-12-16.0, GERS de166a3a-6cdf-4ad2-84e9-08780f0134c3): 40.0x16.0 m in frame az 90,
area 2014 m2, fill 0.69; sculpt origin = footprint vertex-mean
anchor [-122.4427726, 47.2477274]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'de166a3a-6cdf-4ad2-84e9-08780f0134c3','version':1,
  'outline':[[-122.4430565,47.2474588],[-122.4425009,47.247517],[-122.4425457,47.247714],[-122.4428592,47.2476811],[-122.4428757,47.2477537],[-122.4425677,47.247786],[-122.4426126,47.2479833],[-122.4431627,47.2479256],[-122.4430565,47.2474588]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '84003568'; GERS = 'de166a3a-6cdf-4ad2-84e9-08780f0134c3'; NAME = 'Nihon Go Gakko'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -8, 8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.walls_rect(-20.0, -6.0, -4.8, 6.4, 7.6)  # cross gable
    f.gable_roof(-20.0, -6.0, -4.8, 6.4, 7.6, 10.4, axis='y', over=0.35)
    f.gable_roof(-20, 20, -8, 8, 7.6, 11.2, axis='x', over=0.35)
    # openings: front 8 bays x 3 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.76, 2.08, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.29, 4.61, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.83, 7.14, mullions=2)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.76, 2.08, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.29, 4.61, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.83, 7.14, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.76, 2.08, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.29, 4.61, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.83, 7.14, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.76, 2.08, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.29, 4.61, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.83, 7.14, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -2.4, 2.4, -11.52, -8.0, 0, 0.4)
    f.shed_roof(-2.4, 2.4, -11.52, -8.0, 3.4, 4.1, low_side='y0', over=0.25)
    f.column(-2.4, -11.27, 0.4, 3.4, r=0.11)
    f.column(2.4, -11.27, 0.4, 3.4, r=0.11)
    f.chimney(-14.0, 0.0, 10.0, 12.0, w=0.75)
    f.chimney(-4.0, 0.0, 10.0, 12.0, w=0.75)
    f.chimney(6.0, 0.0, 10.0, 12.0, w=0.75)
    f.chimney(16.0, 0.0, 10.0, 12.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 11.2,
             "heightNote": 'Eave 7.6m ridge 11.2m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4427726, 47.2477274], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.6m ridge 11.2m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
