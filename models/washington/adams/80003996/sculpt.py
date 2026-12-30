#!/usr/bin/env python3
"""Greene, Nelson H., House — manual bespoke sculpt, adams County WA.
S7: 44x55ft beige brick header bond, clapboard attic, transverse gable bracketed eaves, verandah Ionic columns wrap, semicircular 2.5-story tower conical roof curved glass. Photo: brick house tower verandah.
Footprint (Overture 2026-12-16.0, GERS 70273679-da4a-4cf1-a162-141b2ede98e1): 16.8x13.4 m in frame az 90,
area 251 m2, fill 0.53; sculpt origin = footprint vertex-mean
anchor [-118.3759411, 47.1227993]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'70273679-da4a-4cf1-a162-141b2ede98e1','version':2,
  'outline':[[-118.3760221,47.1228225],[-118.3761001,47.122753],[-118.3759231,47.1226611],[-118.3758805,47.1226992],[-118.3759138,47.1227164],[-118.3758234,47.1227921],[-118.3758703,47.122818],[-118.375875,47.1228376],[-118.3758892,47.1228526],[-118.3759156,47.1228632],[-118.3759573,47.1228659],[-118.3759888,47.1228558],[-118.3760068,47.1228369],[-118.3760098,47.1228161],[-118.3760221,47.1228225]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '80003996'; GERS = '70273679-da4a-4cf1-a162-141b2ede98e1'; NAME = 'Greene, Nelson H., House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.4, 8.4, -6.7, 6.7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.0)
    f.gable_roof(-8.4, 8.4, -6.7, 6.7, 7.0, 10.6, axis='x', over=0.35)
    # openings: front 4 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.55, 6.37, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -8.06, 3.36, -10.18, -6.7, 0, 0.6)
    f.shed_roof(-8.06, 3.36, -10.18, -6.7, 3.8, 4.5, low_side='y0', over=0.25)
    f.column(-8.06, -9.93, 0.6, 3.8, r=0.11)
    f.column(-5.21, -9.93, 0.6, 3.8, r=0.11)
    f.column(-2.35, -9.93, 0.6, 3.8, r=0.11)
    f.column(0.5, -9.93, 0.6, 3.8, r=0.11)
    f.column(3.36, -9.93, 0.6, 3.8, r=0.11)
    f.cylinder(6.8, -5.2, 0, 8.6, r=2.0, mat="wall", seg=12)  # semicircular tower
    f.cylinder(6.8, -5.2, 8.6, 11.4, r=2.3, mat="roof", seg=12, r_top=0.15)  # conical roof
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.6, 0.48, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.0, "totalHeightM": 10.6,
             "heightNote": 'Eave 7.0m tower 11.4m photo; Overture h 6.19m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.3759411, 47.1227993], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.0m tower 11.4m photo; Overture h 6.19m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
