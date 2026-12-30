#!/usr/bin/env python3
"""Lotz, J. H., House — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS bfa16ad5-6101-4515-aa4c-82243652e0c4): 16.6x9.8 m in frame az 178.9,
area 138 m2, fill 0.82; sculpt origin = footprint vertex-mean
anchor [-122.3073881, 47.1923845]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'bfa16ad5-6101-4515-aa4c-82243652e0c4','version':2,
  'outline':[[-122.3073391,47.1923851],[-122.3073403,47.1924341],[-122.3073538,47.192434],[-122.307354,47.1924442],[-122.3073847,47.1924438],[-122.3073844,47.1924338],[-122.3073913,47.1924337],[-122.3073916,47.1924435],[-122.3074343,47.192443],[-122.3074341,47.1924354],[-122.3074572,47.1924352],[-122.3074545,47.1923379],[-122.3074496,47.192338],[-122.3074494,47.192328],[-122.3074441,47.1923281],[-122.3074433,47.1922928],[-122.3073494,47.1922939],[-122.3073505,47.1923416],[-122.3073408,47.1923417],[-122.307341,47.1923532],[-122.3073247,47.1923534],[-122.3073255,47.1923853],[-122.3073391,47.1923851]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '80004401'; GERS = 'bfa16ad5-6101-4515-aa4c-82243652e0c4'; NAME = 'Lotz, J. H., House'
AZ = 178.9  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.59, 10.05, -5.1, 4.74  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.gable_roof(-6.59, 10.05, -5.1, 4.74, 6.4, 9.4, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -5.76, 9.22, -7.86, -5.1, 0, 0.5)
    f.shed_roof(-5.76, 9.22, -7.86, -5.1, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-5.76, -7.61, 0.5, 3.2, r=0.11)
    f.column(-2.01, -7.61, 0.5, 3.2, r=0.11)
    f.column(1.73, -7.61, 0.5, 3.2, r=0.11)
    f.column(5.47, -7.61, 0.5, 3.2, r=0.11)
    f.column(9.22, -7.61, 0.5, 3.2, r=0.11)
    # tower/belfry (evidence): front bay photo
    f.walls_rect(5.06, 10.05, -5.89, -2.94, 8.2)
    f.hip_roof(5.06, 10.05, -5.89, -2.94, 8.2, 10.4, inset=1.42, over=0.3)
    f.arch([5.06,-5.89], [10.05,-5.89], 0.5, 0.8, 6.0, 7.8)  # belfry opening
    f.chimney(1.73, -0.18, 8.2, 10.200000000000001, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 9.4,
             "heightNote": 'Eave 6.4m ridge 9.4m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.3073881, 47.1923845], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m ridge 9.4m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
