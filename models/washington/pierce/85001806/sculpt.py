#!/usr/bin/env python3
"""Rust, William Ross, House — manual bespoke sculpt, pierce County WA.
Photo: Rust mansion classical 2-level colonnade porch dormers chimneys. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 1b336a9f-4772-4e82-b4e1-08d56863a364): 30.0x18.0 m in frame az 90,
area 596 m2, fill 0.67; sculpt origin = footprint vertex-mean
anchor [-122.4632077, 47.2663396]. Front = s edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '85001806'; GERS = '1b336a9f-4772-4e82-b4e1-08d56863a364'; NAME = 'Rust, William Ross, House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -15, 15, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.hip_roof(-15, 15, -9, 9, 7.6, 10.8, inset=7.56, over=0.35)
    # openings: front 7 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -14.4, 14.4, -14.4, -9.0, 0, 0.8)
    f.shed_roof(-14.4, 14.4, -14.4, -9.0, 4.0, 4.7, low_side='y0', over=0.25)
    f.column(-14.4, -14.15, 0.8, 4.0, r=0.11)
    f.column(-10.29, -14.15, 0.8, 4.0, r=0.11)
    f.column(-6.17, -14.15, 0.8, 4.0, r=0.11)
    f.column(-2.06, -14.15, 0.8, 4.0, r=0.11)
    f.column(2.06, -14.15, 0.8, 4.0, r=0.11)
    f.column(6.17, -14.15, 0.8, 4.0, r=0.11)
    f.column(10.29, -14.15, 0.8, 4.0, r=0.11)
    f.column(14.4, -14.15, 0.8, 4.0, r=0.11)
    f.chimney(0.0, 0.0, 9.6, 11.8, w=0.75)
    f.box("wall", -8.05, -6.95, -6.36, -5.16, 7.4, 8.75)  # dormer
    f.gable_roof(-8.05, -6.95, -6.36, -5.16, 8.75, 9.35, axis="y", over=0.15)
    f.rect([-8.05,-6.36], [-6.95,-6.36], 0.5, 0.65, 7.75, 8.6, mullions=1)
    f.box("wall", 6.95, 8.05, -6.36, -5.16, 7.4, 8.75)  # dormer
    f.gable_roof(6.95, 8.05, -6.36, -5.16, 8.75, 9.35, axis="y", over=0.15)
    f.rect([6.95,-6.36], [8.05,-6.36], 0.5, 0.65, 7.75, 8.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.7, 0.58, 1], "roofColor": [0.4, 0.36, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 10.8,
             "heightNote": 'Eave 7.6m ridge 10.8m; Overture h 8.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4632077, 47.2663396], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.6m ridge 10.8m; Overture h 8.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
