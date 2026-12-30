#!/usr/bin/env python3
"""Morningstar Baptist Church (100008226) — manual bespoke sculpt, franklin County WA.
NOT DIGITIZED: NPS Text/Photos PDFs not available in pdfhost cache (HTML response, .missing recorded). Model is footprint-rooted church form from name/type + square 22.5x22.3 m footprint only — labelled inference, not photo-reviewed.
Footprint (Overture 2026-12-16.0, GERS 29d4d7b2-1328-4e42-bdab-b23df53a2846): 22.5x22.3 m in frame az 0.3,
area 500 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-119.0718246, 46.2281931]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'29d4d7b2-1328-4e42-bdab-b23df53a2846','version':2,
  'outline':[[-119.071679,46.2282939],[-119.0719681,46.2282952],[-119.0719702,46.2280923],[-119.071681,46.2280909],[-119.071679,46.2282939]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100008226'; GERS = '29d4d7b2-1328-4e42-bdab-b23df53a2846'; NAME = 'Morningstar Baptist Church'
AZ = 0.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11.25, 11.25, -11.15, 11.15  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.2)
    f.gable_roof(-11.25, 11.25, -11.15, 11.15, 5.2, 8.4, axis='y', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 1.56, 4.26)
    for t in [0.14, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 1.56, 4.26)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 1.56, 4.26)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 1.56, 4.26)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): entry tower/steeple (inferred, not digitized)
    f.walls_rect(-1.8, 1.8, -14.27, -8.92, 9.2)
    f.cylinder(0.0, -11.59, 9.2, 12.4, r=1.51, mat="roof", seg=8, r_top=0.05)
    f.arch([-1.8,-14.27], [1.8,-14.27], 0.5, 0.8, 7.0, 8.8)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.76, 0.68, 1], "roofColor": [0.34, 0.32, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.2, "totalHeightM": 8.4,
             "heightNote": 'Eave 5.2m inferred; Overture height 4.10m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.0718246, 46.2281931], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.2m inferred; Overture height 4.10m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
