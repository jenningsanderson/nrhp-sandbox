#!/usr/bin/env python3
"""Reiman, Samuel and Katherine, House — manual bespoke sculpt, grant County WA.
S7: 2-story wood Late Victorian weatherboard raised foundation six steps. Photo: hip roof house bay entry porch side addition windmill excluded.
Footprint (Overture 2026-12-16.0, GERS 0edbb150-fd77-453d-a3f8-f7d3bdd87f42): 12.0x10.0 m in frame az 90,
area 162 m2, fill 0.65; sculpt origin = footprint vertex-mean
anchor [-119.8609257, 47.233713]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'0edbb150-fd77-453d-a3f8-f7d3bdd87f42','version':2,
  'outline':[[-119.8608447,47.2336715],[-119.8608883,47.2338458],[-119.8609692,47.2338364],[-119.860946,47.2337437],[-119.860993,47.2337383],[-119.8609738,47.2336614],[-119.8609514,47.233664],[-119.8609468,47.2336458],[-119.86087,47.2336547],[-119.8608734,47.2336682],[-119.8608447,47.2336715]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '08001201'; GERS = '0edbb150-fd77-453d-a3f8-f7d3bdd87f42'; NAME = 'Reiman, Samuel and Katherine, House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6, 6, -5, 5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.0)
    f.walls_rect(X0, X1, Y0, Y1, 1.0, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(5.76, 13.8, -4.0, 4.0, 3.4)  # side addition photo
    f.flat_roof(5.76, 13.8, -4.0, 4.0, 3.4)
    f.hip_roof(-6, 6, -5, 5, 6.0, 8.4, inset=4.2, over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.9, 5.46, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.9, 2.46, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.9, 5.46, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -1.68, 1.68, -7.8, -5.0, 0, 0.6)
    f.shed_roof(-1.68, 1.68, -7.8, -5.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-1.68, -7.55, 0.6, 3.2, r=0.11)
    f.column(1.68, -7.55, 0.6, 3.2, r=0.11)
    f.chimney(0.0, 0.0, 7.2, 9.2, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.76, 0.68, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.0, "totalHeightM": 8.4,
             "heightNote": 'Eave 6.0m ridge 8.4m photo; Overture h 3.55m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.8609257, 47.233713], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.0m ridge 8.4m photo; Overture h 3.55m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
