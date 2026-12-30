#!/usr/bin/env python3
"""Utsalady Ladies Aid Building — manual bespoke sculpt, island County WA.
S7: 1-story clipped-gable hall 42x30ft, central open porch NW, drop siding board-batten skirting, double doors flanked paired 6-over-1, gabled porch, brick chimney, raised concrete foundation. Photo: hall, central gable porch, paired windows.
Footprint (Overture 2026-12-16.0, GERS 7e345305-bbb9-4f47-b625-81c95a2ed3dd): 12.8x9.2 m in frame az 90,
area 272 m2, fill 0.5; sculpt origin = footprint vertex-mean
anchor [-122.4783299, 48.2518896]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'7e345305-bbb9-4f47-b625-81c95a2ed3dd','version':4,
  'outline':[[-122.478315,48.2518299],[-122.4783022,48.2518152],[-122.4781463,48.2518759],[-122.4782199,48.2519598],[-122.4782679,48.2519411],[-122.4782831,48.2519584],[-122.478351,48.2519319],[-122.4783323,48.2519106],[-122.4783823,48.2518912],[-122.478401,48.2519125],[-122.4785169,48.2518673],[-122.4784409,48.2517808],[-122.478315,48.2518299]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '98001186'; GERS = '7e345305-bbb9-4f47-b625-81c95a2ed3dd'; NAME = 'Utsalady Ladies Aid Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6.4, 6.4, -4.6, 4.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.9)
    f.walls_rect(X0, X1, Y0, Y1, 0.7, mat="accent")  # raised foundation/base (evidence)
    f.gable_roof(-6.4, 6.4, -4.6, 4.6, 3.9, 6.2, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=True, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -1.79, 1.79, -7.36, -4.6, 0, 0.5)
    f.shed_roof(-1.79, 1.79, -7.36, -4.6, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-1.79, -7.11, 0.5, 3.2, r=0.11)
    f.column(1.79, -7.11, 0.5, 3.2, r=0.11)
    f.chimney(2.82, 0.0, 5.0, 7.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.8, 0.72, 1], "roofColor": [0.42, 0.4, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.9, "totalHeightM": 6.2,
             "heightNote": 'Eave 3.9m ridge 6.2m; Overture h 4.55m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4783299, 48.2518896], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.9m ridge 6.2m; Overture h 4.55m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
