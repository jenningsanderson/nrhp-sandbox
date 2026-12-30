#!/usr/bin/env python3
"""Olympic Club — manual bespoke sculpt, island County WA.
S7: 3-story wood commercial (2-story south facade, full story below rear slope), false front parapet boxed cornice above shallow gable, paired sash upper, two storefront bays recessed entry canopy, exterior stair porch side. Photo: dark false-front block, storefront, side stair.
Footprint (Overture 2026-12-16.0, GERS 0b70b586-c397-430c-b119-9509899abab9): 24.9x13.2 m in frame az 3.3,
area 284 m2, fill 0.8; sculpt origin = footprint vertex-mean
anchor [-122.4091666, 48.0410142]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'0b70b586-c397-430c-b119-9509899abab9','version':1,
  'outline':[[-122.4090553,48.041119],[-122.4091875,48.0411215],[-122.4091958,48.0410223],[-122.4092401,48.041023],[-122.4092478,48.0409012],[-122.4090733,48.0408982],[-122.4090553,48.041119]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000630'; GERS = '0b70b586-c397-430c-b119-9509899abab9'; NAME = 'Olympic Club'
AZ = 3.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12.82, 12.06, -7.62, 5.55  # footprint bounds in local frame, m
POLY = [[12.06, -7.62], [11.79, 2.28], [0.77, 2.25], [0.68, 5.55], [-12.82, 5.27], [-12.38, -7.62]]  # actual footprint ring in local frame (fill 0.8)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 7.2)
    f.gable_roof(-12.82, 12.06, -7.62, 5.55, 7.2, 8.6, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.8, 0.35, 3.06, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.06, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.06, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.06, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", X0, X1, Y0-0.18, Y0+0.18, 7.2, 9.3)  # false front parapet boxed cornice (S7/photo)
    f.box("trim", X0-0.2, X1+0.2, Y0-0.35, Y0+0.05, 3.6, 3.85)  # storefront canopy
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.3, 0.28, 0.26, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.2, "totalHeightM": 8.6,
             "heightNote": 'Eave 7.2m false front 9.3m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4091666, 48.0410142], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.2m false front 9.3m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
