#!/usr/bin/env python3
"""U.S. Inspection Station--Laurier, Washington — manual bespoke sculpt, ferry County WA.
S7: 1.5-story side-gable brick Colonial Revival, 1-story 4-bay garage wings hip roofs clapboard, flat porte-cochere pipe columns, three bays centre entry jack arches, shed dormer. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS f78abe79-7069-4241-bab6-82f7c07d9774): 26.0x10.0 m in frame az 90,
area 44 m2, fill 0.27; sculpt origin = footprint vertex-mean
anchor [-118.2242905, 48.9994348]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f78abe79-7069-4241-bab6-82f7c07d9774','version':1,
  'outline':[[-118.224233,48.999373],[-118.224215,48.999467],[-118.2243949,48.9994819],[-118.2243993,48.9994644],[-118.2242414,48.9994475],[-118.2242595,48.9993752],[-118.224233,48.999373]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '14000612'; GERS = 'f78abe79-7069-4241-bab6-82f7c07d9774'; NAME = 'U.S. Inspection Station--Laurier, Washington'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13, 13, -5, 5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.4)
    f.walls_rect(-27.3, -12.48, -3.5, 3.5, 3.4)  # garage wing
    f.hip_roof(-27.3, -12.48, -3.5, 3.5, 3.4, 4.8, inset=2.94, over=0.35)
    f.walls_rect(12.48, 27.3, -3.5, 3.5, 3.4)  # garage wing
    f.hip_roof(12.48, 27.3, -3.5, 3.5, 3.4, 4.8, inset=2.94, over=0.35)
    f.gable_roof(-13, 13, -5, 5, 4.4, 7.0, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.86, 4.0, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.86, 4.0, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.86, 4.0, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.66, 1.8, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.86, 4.0, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -0.55, 0.55, -3.8, -2.6, 4.2, 5.55)  # dormer
    f.gable_roof(-0.55, 0.55, -3.8, -2.6, 5.55, 6.15, axis="y", over=0.15)
    f.rect([-0.55,-3.8], [0.55,-3.8], 0.5, 0.65, 4.55, 5.4, mullions=1)
    f.box("trim", -4.5, 4.5, Y0-3.2, Y0, 3.9, 4.15)  # porte-cochere
    for cx in (-4.2,4.2):
        f.column(cx, Y0-2.9, 0, 3.9, r=0.14)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.4, "totalHeightM": 7.0,
             "heightNote": 'Eave 4.4m ridge 7.0m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.2242905, 48.9994348], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.4m ridge 7.0m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
