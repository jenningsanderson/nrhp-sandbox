#!/usr/bin/env python3
"""Underwood, Edward and Isabelle, Farm--Five Oaks Farm (07001387) — manual bespoke sculpt, skamania County WA.
S7: one-and-half-story house, side-facing steeply pitched gable roofs (one slightly higher), composition shingles, gable and shed dormers, central chimney, narrow eaves, wood shingle siding, raised concrete foundation, two entrance doors on south front. Photo p.1 is landscape/orchard view, house distant — form from S7 (labelled).
Footprint (Overture 2026-12-16.0, GERS b203f667-2b6d-47e8-8124-480f35bcd3ee): 11.0x8.0 m in frame az 90,
area 23 m2, fill 0.98; sculpt origin = footprint vertex-mean
anchor [-121.5316441, 45.7447942]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b203f667-2b6d-47e8-8124-480f35bcd3ee','version':3,
  'outline':[[-121.53167,45.7448205],[-121.5316691,45.7447674],[-121.5316182,45.7447678],[-121.531619,45.7448209],[-121.53167,45.7448205]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '07001387'; GERS = 'b203f667-2b6d-47e8-8124-480f35bcd3ee'; NAME = 'Underwood, Edward and Isabelle, Farm--Five Oaks Farm'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -5.5, 5.5, -4, 4  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 0.7, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-5.5, 5.5, -4, 4, 4.6, 7.4, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.99, 4.19, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.99, 4.19, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.99, 4.19, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.99, 4.19, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed/hip cap
    f.box("trim", -4.62, -0.55, -6.24, -4.0, 0, 0.4)
    f.shed_roof(-4.62, -0.55, -6.24, -4.0, 2.9, 3.6, low_side='y0', over=0.25)
    f.column(-4.62, -5.99, 0.4, 2.9, r=0.11)
    f.column(-2.58, -5.99, 0.4, 2.9, r=0.11)
    f.column(-0.55, -5.99, 0.4, 2.9, r=0.11)
    f.chimney(0.0, 0.0, 6.2, 8.2, w=0.75)
    f.box("wall", -2.75, -1.65, -3.16, -1.96, 4.4, 5.75)  # dormer
    f.gable_roof(-2.75, -1.65, -3.16, -1.96, 5.75, 6.35, axis="y", over=0.15)
    f.rect([-2.75,-3.16], [-1.65,-3.16], 0.5, 0.65, 4.75, 5.6, mullions=1)
    f.box("wall", 1.65, 2.75, -3.16, -1.96, 4.4, 5.75)  # dormer
    f.gable_roof(1.65, 2.75, -3.16, -1.96, 5.75, 6.35, axis="y", over=0.15)
    f.rect([1.65,-3.16], [2.75,-3.16], 0.5, 0.65, 4.75, 5.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.55, 0.44, 1], "roofColor": [0.34, 0.32, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.6, "totalHeightM": 7.4,
             "heightNote": 'Eave 4.6m 1.5-story, ridge 7.4m steep gable; Overture height 6.83m on small footprint rejected as house height.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.5316441, 45.7447942], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.6m 1.5-story, ridge 7.4m steep gable; Overture height 6.83m on small footprint rejected as house height.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
