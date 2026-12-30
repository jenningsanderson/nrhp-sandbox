#!/usr/bin/env python3
"""Cloverland Garage (86000895) — manual bespoke sculpt, asotin County WA.
S7: two-story rectangular frame vernacular commercial, 24x40 ft, drop siding, false front east rising above gabled roof, one-story lean-to south 14x50 ft, two brick chimneys, double-hung sash upper, storefront originally central recessed entry + display bays under shed porch, later sliding garage door. Photo viewed: false-front block, lean-to, porch, chimneys.
Footprint (Overture 2026-12-16.0, GERS 4177df6f-4d8e-4681-b88a-fa8f4215f168): 13.8x12.0 m in frame az 90.0,
area 166 m2, fill 1.0; sculpt origin = footprint vertex-mean
anchor [-117.2509015, 46.2520125]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'4177df6f-4d8e-4681-b88a-fa8f4215f168','version':4,
  'outline':[[-117.250812,46.252067],[-117.250991,46.252067],[-117.250991,46.251958],[-117.250812,46.251958],[-117.250812,46.252067]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000895'; GERS = '4177df6f-4d8e-4681-b88a-fa8f4215f168'; NAME = 'Cloverland Garage'
AZ = 90.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.9, 6.9, -6.0, 6.0  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.4)
    f.walls_rect(-6.9, 6.9, -9.36, -5.76, 2.9)  # one-story lean-to south (S7 14x50 ft)
    f.shed_roof(-6.9, 6.9, -9.36, -5.76, 2.9, 3.6, low_side="y0", over=0.3)
    f.gable_roof(-6.9, 6.9, -6.0, 6.0, 6.4, 8.6, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 2.6, 0.35, 2.72, mullions=3)  # storefront bay
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 2.72, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.35, 2.72, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 2.72, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.16, 5.82, mullions=2)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-2.07, 0.0, 7.4, 9.4, w=0.75)
    f.chimney(2.76, 0.0, 7.4, 9.4, w=0.75)
    f.box("wall", X1-0.18, X1+0.18, Y0, Y1, 6.4, 8.1)  # false front east, rising above gable (S7/photo)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.76, 0.7, 0.6, 1], "roofColor": [0.38, 0.34, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.4, "totalHeightM": 8.6,
             "heightNote": 'Eave 6.4m two-story, false front 8.1m, ridge 8.6m by photo; Overture height absent.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-117.2509015, 46.2520125], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.4m two-story, false front 8.1m, ridge 8.6m by photo; Overture height absent.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
