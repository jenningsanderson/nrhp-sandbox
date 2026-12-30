#!/usr/bin/env python3
"""Region Six Personnel Training Station (07000895) — manual bespoke sculpt, skamania County WA.
S7: Administration Building, symmetrical Rustic two-story wood frame, 29x41 ft, concrete basement, clapboard ground floor + board-and-batten above/gables, clipped gable bellcast cedar-shake roof lengthwise, cross-gable dormers, full-length covered flagstone porch on square posts in groups of three, paired doors flanking centred windows, massive central exterior stone chimney north. Photo viewed: low rustic gabled building, shake roof, entry gable.
Footprint (Overture 2026-12-16.0, GERS 83ac3864-06c6-4743-b739-d6106cf29198): 13.5x13.3 m in frame az 88.7,
area 179 m2, fill 0.95; sculpt origin = footprint vertex-mean
anchor [-121.9292009, 45.8021339]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'83ac3864-06c6-4743-b739-d6106cf29198','version':2,
  'outline':[[-121.9292898,45.8021926],[-121.9292851,45.802072],[-121.9291121,45.8020753],[-121.9291168,45.8021959],[-121.9292898,45.8021926]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '07000895'; GERS = '83ac3864-06c6-4743-b739-d6106cf29198'; NAME = 'Region Six Personnel Training Station'
AZ = 88.7  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.75, 6.75, -6.65, 6.65  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 0.8, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-6.75, 6.75, -6.65, 6.65, 5.6, 8.2, axis='x', over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.84, 2.3, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed/hip cap
    f.box("trim", -6.48, 6.48, -9.58, -6.65, 0, 0.5)
    f.shed_roof(-6.48, 6.48, -9.58, -6.65, 3.1, 3.8, low_side='y0', over=0.25)
    f.column(-6.48, -9.33, 0.5, 3.1, r=0.11)
    f.column(-3.89, -9.33, 0.5, 3.1, r=0.11)
    f.column(-1.3, -9.33, 0.5, 3.1, r=0.11)
    f.column(1.3, -9.33, 0.5, 3.1, r=0.11)
    f.column(3.89, -9.33, 0.5, 3.1, r=0.11)
    f.column(6.48, -9.33, 0.5, 3.1, r=0.11)
    f.chimney(0.0, 5.59, 7.0, 9.0, w=0.75)
    f.box("wall", -0.55, 0.55, -4.86, -3.66, 5.4, 6.75)  # dormer
    f.gable_roof(-0.55, 0.55, -4.86, -3.66, 6.75, 7.35, axis="y", over=0.15)
    f.rect([-0.55,-4.86], [0.55,-4.86], 0.5, 0.65, 5.75, 6.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.45, 0.34, 1], "roofColor": [0.36, 0.3, 0.24, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.6, "totalHeightM": 8.2,
             "heightNote": 'Eave 5.6m two-story; Overture height 6.07m close to ridge-side read, ridge 8.2m by photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.9292009, 45.8021339], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.6m two-story; Overture height 6.07m close to ridge-side read, ridge 8.2m by photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
