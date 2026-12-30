#!/usr/bin/env python3
"""Tracy House (95000830), Seattle — individual manual sculpt.
Evidence read/seen: S7: concrete foundation/roof/walls wood other modern house; Photo p1 viewed low flat-roof concrete house terrace walls.
Footprint: Overture 2026-12-16.0 GERS 9be6115d-800a-474e-936f-042f5f2e0582, plan 53.9x25.0 m, fill 0.77, azimuth 169.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5 m, total 6 m. 1-2 stories; Overture h7.5 eave 5 total 6.
Gaps: Terrace simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'9be6115d-800a-474e-936f-042f5f2e0582','version':1,
  'outline':[[-122.3504351,47.432019],[-122.3504485,47.4321585],[-122.3505103,47.4321558],[-122.3505416,47.4324813],[-122.3507885,47.4324703],[-122.3507437,47.4320053],[-122.3504351,47.432019]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '95000830', '9be6115d-800a-474e-936f-042f5f2e0582', 'Tracy House'
WALL, ROOF, ACCENT = (0.84, 0.82, 0.78, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 5, 6

def build():
    f = Frame(GERS, 169.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-27.33, 19.97, -14.97, 6.92, 5)  # main mass 47.3x21.9 m
    f.flat_roof(-27.33, 19.97, -14.97, 6.92, 5.12)
    f.box("roof", -13.68, 6.32, -18.97, -14.97, 4.6, 4.85)  # canopy/marquee
    f.walls_rect(-22.6, 15.24, -13.88, -12.78, 4.8, mat="accent", h0=2.5)  # clerestory/glass band
    f.flat_roof(-22.6, 15.24, -13.88, -12.78, 4.92)
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.05, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.15, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.25, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.35, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.65, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.75, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.85, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.95, 2.2, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.05, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.15, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.25, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.35, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.45, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.55, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.65, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.75, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.85, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-27.33, -14.97], [19.97, -14.97], 0.95, 2.2, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([19.97, -14.97], [19.97, 6.92], 0.1, 2.2, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([19.97, -14.97], [19.97, 6.92], 0.3, 2.2, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([19.97, -14.97], [19.97, 6.92], 0.5, 2.2, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([19.97, -14.97], [19.97, 6.92], 0.7, 2.2, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([19.97, -14.97], [19.97, 6.92], 0.9, 2.2, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([19.97, -14.97], [19.97, 6.92], 0.1, 2.2, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([19.97, -14.97], [19.97, 6.92], 0.3, 2.2, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([19.97, -14.97], [19.97, 6.92], 0.5, 2.2, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([19.97, -14.97], [19.97, 6.92], 0.7, 2.2, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([19.97, -14.97], [19.97, 6.92], 0.9, 2.2, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.06, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.17, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.28, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.39, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.5, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.61, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.72, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.83, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.94, 2.2, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.06, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.17, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.28, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.39, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.5, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.61, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.72, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.83, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([19.97, 6.92], [-27.33, 6.92], 0.94, 2.2, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.1, 2.2, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.3, 2.2, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.5, 2.2, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.7, 2.2, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.9, 2.2, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.1, 2.2, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.3, 2.2, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.5, 2.2, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.7, 2.2, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-27.33, 6.92], [-27.33, -14.97], 0.9, 2.2, 3.2, 4.45, mullions=1)  # other floor 2
    f.door([-27.33, -14.97], [19.97, -14.97], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-27.33, -14.97], [19.97, -14.97], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-27.33, 19.97, -14.97, 6.92, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -27.33, 19.97, -14.97, -14.67, 5, 6)  # parapet front
    f.box("wall", -27.33, 19.97, 6.62, 6.92, 5, 6)  # parapet back
    f.box("wall", -27.33, -27.03, -14.97, 6.92, 5, 6)  # parapet side
    f.box("wall", 19.67, 19.97, -14.97, 6.92, 5, 6)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('concrete')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1-2 stories; Overture h7.5 eave 5 total 6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Terrace simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
