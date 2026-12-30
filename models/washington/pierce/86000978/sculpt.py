#!/usr/bin/env python3
"""Fireboat Station — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS af6e36c7-ada7-49a7-88cd-0665561e17cc): 15.4x11.7 m in frame az 80.7,
area 175 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4318219, 47.254313]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'af6e36c7-ada7-49a7-88cd-0665561e17cc','version':3,
  'outline':[[-122.4318789,47.2542969],[-122.4318699,47.2542592],[-122.4316806,47.2542801],[-122.4317054,47.2543842],[-122.4319062,47.254362],[-122.4318904,47.2542956],[-122.4318789,47.2542969]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000978'; GERS = 'af6e36c7-ada7-49a7-88cd-0665561e17cc'; NAME = 'Fireboat Station'
AZ = 80.7  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -5.44, 9.97, -5.29, 6.37  # footprint bounds in local frame, m
POLY = [[-4.54, -1.08], [-4.51, -5.24], [9.97, -5.29], [9.97, 6.37], [-5.44, 6.37], [-5.44, -1.03]]  # actual footprint ring in local frame (fill 0.74)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 4.0)
    f.gable_roof(-5.44, 9.97, -5.29, 6.37, 4.0, 7.2, axis='x', over=0.35)
    # openings: front 2 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 3.4, mullions=3)  # storefront bay
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.4, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.4, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.4, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): half-timber hose tower photo
    f.walls_rect(0.72, 3.81, -1.21, 3.46, 12.5)
    f.hip_roof(0.72, 3.81, -1.21, 3.46, 12.5, 14.6, inset=1.48, over=0.3)
    f.arch([0.72,-1.21], [3.81,-1.21], 0.5, 0.8, 10.3, 12.1)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.45, 0.38, 0.32, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.0, "totalHeightM": 7.2,
             "heightNote": 'Eave 4.0m ridge 7.2m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4318219, 47.254313], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.0m ridge 7.2m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
