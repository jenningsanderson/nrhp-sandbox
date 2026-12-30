#!/usr/bin/env python3
"""Davidson House — manual bespoke sculpt, pierce County WA.
S7: 2-story medium-gable T-plan farmhouse single-stack chimneys. Photo: white house 2-level porch balcony.
Footprint (Overture 2026-12-16.0, GERS 005c8f02-8b79-4703-8e0a-e17677c35db0): 14.0x11.0 m in frame az 90,
area 153 m2, fill 0.5; sculpt origin = footprint vertex-mean
anchor [-122.5979003, 47.1739126]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'005c8f02-8b79-4703-8e0a-e17677c35db0','version':2,
  'outline':[[-122.5978827,47.1738129],[-122.5977704,47.1738692],[-122.597882,47.1739722],[-122.5979309,47.1739477],[-122.5979361,47.1739526],[-122.5979996,47.1739208],[-122.5978827,47.1738129]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '73001884'; GERS = '005c8f02-8b79-4703-8e0a-e17677c35db0'; NAME = 'Davidson House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -5.5, 5.5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.2)
    f.walls_rect(-2.1, 2.1, 4.4, 11.0, 3.6)  # T-plan rear wing
    f.gable_roof(-2.1, 2.1, 4.4, 11.0, 3.6, 5.6, axis='y', over=0.35)
    f.gable_roof(-7, 7, -5.5, 5.5, 6.2, 8.6, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -6.3, 6.3, -8.8, -5.5, 0, 0.6)
    f.shed_roof(-6.3, 6.3, -8.8, -5.5, 3.4, 4.1, low_side='y0', over=0.25)
    f.column(-6.3, -8.55, 0.6, 3.4, r=0.11)
    f.column(-3.15, -8.55, 0.6, 3.4, r=0.11)
    f.column(0.0, -8.55, 0.6, 3.4, r=0.11)
    f.column(3.15, -8.55, 0.6, 3.4, r=0.11)
    f.column(6.3, -8.55, 0.6, 3.4, r=0.11)
    f.chimney(-3.5, 0.0, 7.4, 9.4, w=0.75)
    f.chimney(3.5, 0.0, 7.4, 9.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 8.6,
             "heightNote": 'Eave 6.2m ridge 8.6m; Overture h 5.3m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5979003, 47.1739126], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m ridge 8.6m; Overture h 5.3m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
