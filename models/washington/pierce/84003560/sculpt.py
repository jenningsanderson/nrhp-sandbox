#!/usr/bin/env python3
"""Ashford House — manual bespoke sculpt, pierce County WA.
Photo: large white house steep gable dormers, full-width 2-level porch columns, central gable. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 4720c39e-b8aa-426e-8f63-98f365b2e657): 22.0x12.0 m in frame az 90,
area 229 m2, fill 0.45; sculpt origin = footprint vertex-mean
anchor [-122.0250137, 46.7599249]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'4720c39e-b8aa-426e-8f63-98f365b2e657','version':2,
  'outline':[[-122.0250566,46.7600265],[-122.0251611,46.7599607],[-122.0249772,46.7598261],[-122.0248601,46.7598862],[-122.0250566,46.7600265]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '84003560'; GERS = '4720c39e-b8aa-426e-8f63-98f365b2e657'; NAME = 'Ashford House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11, 11, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.gable_roof(-11, 11, -6, 6, 6.4, 9.8, axis='x', over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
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
    f.box("trim", -10.56, 10.56, -9.6, -6.0, 0, 0.7)
    f.shed_roof(-10.56, 10.56, -9.6, -6.0, 3.6, 4.3, low_side='y0', over=0.25)
    f.column(-10.56, -9.35, 0.7, 3.6, r=0.11)
    f.column(-7.04, -9.35, 0.7, 3.6, r=0.11)
    f.column(-3.52, -9.35, 0.7, 3.6, r=0.11)
    f.column(0.0, -9.35, 0.7, 3.6, r=0.11)
    f.column(3.52, -9.35, 0.7, 3.6, r=0.11)
    f.column(7.04, -9.35, 0.7, 3.6, r=0.11)
    f.column(10.56, -9.35, 0.7, 3.6, r=0.11)
    f.chimney(0.0, 0.0, 8.6, 10.6, w=0.75)
    f.box("wall", -6.71, -5.61, -4.44, -3.24, 6.2, 7.55)  # dormer
    f.gable_roof(-6.71, -5.61, -4.44, -3.24, 7.55, 8.15, axis="y", over=0.15)
    f.rect([-6.71,-4.44], [-5.61,-4.44], 0.5, 0.65, 6.55, 7.4, mullions=1)
    f.box("wall", 5.61, 6.71, -4.44, -3.24, 6.2, 7.55)  # dormer
    f.gable_roof(5.61, 6.71, -4.44, -3.24, 7.55, 8.15, axis="y", over=0.15)
    f.rect([5.61,-4.44], [6.71,-4.44], 0.5, 0.65, 6.55, 7.4, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 9.8,
             "heightNote": 'Eave 6.4m ridge 9.8m photo; Overture h 4.12m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.0250137, 46.7599249], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m ridge 9.8m photo; Overture h 4.12m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
