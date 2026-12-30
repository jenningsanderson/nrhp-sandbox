#!/usr/bin/env python3
"""Gallaher House — manual bespoke sculpt, douglas County WA.
S7: octagonal frame house fieldstone foundation, steep 8-sided pyramid shingle roof, large gable dormer each facet + smaller above (16 dormers), front porch under roof Doric columns, bay windows entry. Photo: octagon house dormered pyramid roof porch.
Footprint (Overture 2026-12-16.0, GERS ce8119bc-9e12-4134-81ce-5a1c993eaff5): 13.0x13.0 m in frame az 90,
area 136 m2, fill 0.79; sculpt origin = footprint vertex-mean
anchor [-119.6769562, 48.0075647]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'ce8119bc-9e12-4134-81ce-5a1c993eaff5','version':1,
  'outline':[[-119.6769972,48.0076165],[-119.6770277,48.0076035],[-119.6770421,48.0075765],[-119.6770395,48.0075381],[-119.6770173,48.0075189],[-119.6769873,48.0075084],[-119.6769377,48.007504],[-119.6768908,48.007518],[-119.6768725,48.0075459],[-119.6768678,48.0075735],[-119.6768787,48.0075959],[-119.676911,48.0076171],[-119.6769615,48.0076243],[-119.6769972,48.0076165]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '75001848'; GERS = 'ce8119bc-9e12-4134-81ce-5a1c993eaff5'; NAME = 'Gallaher House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.5, 6.5, -6.5, 6.5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.6)
    f.walls_rect(X0, X1, Y0, Y1, 0.8, mat="accent")  # raised foundation/base (evidence)
    f.hip_roof(-6.5, 6.5, -6.5, 6.5, 4.6, 10.4, inset=5.46, over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.38, 3.77, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.38, 3.77, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.38, 3.77, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.38, 3.77, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -5.85, 5.85, -9.88, -6.5, 0, 0.5)
    f.shed_roof(-5.85, 5.85, -9.88, -6.5, 4.2, 4.9, low_side='y0', over=0.25)
    f.column(-5.85, -9.63, 0.5, 4.2, r=0.11)
    f.column(-3.51, -9.63, 0.5, 4.2, r=0.11)
    f.column(-1.17, -9.63, 0.5, 4.2, r=0.11)
    f.column(1.17, -9.63, 0.5, 4.2, r=0.11)
    f.column(3.51, -9.63, 0.5, 4.2, r=0.11)
    f.column(5.85, -9.63, 0.5, 4.2, r=0.11)
    f.chimney(-3.9, 2.6, 9.2, 10.8, w=0.75)
    f.chimney(3.9, 2.6, 9.2, 10.8, w=0.75)
    f.box("wall", -3.8, -2.7, -4.76, -3.56, 4.4, 5.75)  # dormer
    f.gable_roof(-3.8, -2.7, -4.76, -3.56, 5.75, 6.35, axis="y", over=0.15)
    f.rect([-3.8,-4.76], [-2.7,-4.76], 0.5, 0.65, 4.75, 5.6, mullions=1)
    f.box("wall", -0.55, 0.55, -4.76, -3.56, 4.4, 5.75)  # dormer
    f.gable_roof(-0.55, 0.55, -4.76, -3.56, 5.75, 6.35, axis="y", over=0.15)
    f.rect([-0.55,-4.76], [0.55,-4.76], 0.5, 0.65, 4.75, 5.6, mullions=1)
    f.box("wall", 2.7, 3.8, -4.76, -3.56, 4.4, 5.75)  # dormer
    f.gable_roof(2.7, 3.8, -4.76, -3.56, 5.75, 6.35, axis="y", over=0.15)
    f.rect([2.7,-4.76], [3.8,-4.76], 0.5, 0.65, 4.75, 5.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.4, 0.36, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.6, "totalHeightM": 10.4,
             "heightNote": 'Eave 4.6m pyramid 10.4m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.6769562, 48.0075647], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.6m pyramid 10.4m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
