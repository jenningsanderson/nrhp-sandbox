#!/usr/bin/env python3
"""Washington, James W. Jr. & Janie, Home & Studio (100011848), Seattle — individual manual sculpt.
Evidence read/seen: Nomination Text/Photos NOT digitized (1965B). Home/studio footprint only.
Footprint: Overture 2026-12-16.0 GERS 84e32616-47ac-4b07-9c06-bb0b00ceb999, plan 15.6x10.7 m, fill 0.75, azimuth 96.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 9.5 m. Overture h8.7 eave 7 ridge 9.5.
Gaps: Not digitized."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'84e32616-47ac-4b07-9c06-bb0b00ceb999','version':1,
  'outline':[[-122.2983884,47.6182221],[-122.2983874,47.6181883],[-122.2982242,47.6181906],[-122.2982244,47.6181973],[-122.2982125,47.6181975],[-122.2982147,47.6182668],[-122.2982297,47.6182666],[-122.2982299,47.6182731],[-122.298387,47.6182709],[-122.2983869,47.6182686],[-122.2984091,47.6182683],[-122.2984077,47.6182218],[-122.2983884,47.6182221]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100011848', '84e32616-47ac-4b07-9c06-bb0b00ceb999', 'Washington, James W. Jr. & Janie, Home & Studio'
WALL, ROOF, ACCENT = (0.8, 0.74, 0.66, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 9.5

def build():
    f = Frame(GERS, 96.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.88, 6.61, -5.22, 4.05, 7)  # main mass 13.5x9.3 m
    f.gable_roof(-6.88, 6.61, -5.22, 4.05, 7, 9.5, axis="x", over=0.35)
    f.gable_roof(-4.63, 4.37, -7.62, -5.22, 3.6, 5, axis="y", over=0.25)  # porch roof
    f.column(-4.33, -7.32, 0, 3.2, r=0.14)  # porch column
    f.column(-1.53, -7.32, 0, 3.2, r=0.14)  # porch column
    f.column(1.27, -7.32, 0, 3.2, r=0.14)  # porch column
    f.column(4.07, -7.32, 0, 3.2, r=0.14)  # porch column
    f.chimney(3.92, 0.35, 5.5, 10.5, w=0.85)
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.1, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.3, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.7, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.9, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.1, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.3, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.5, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.7, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.88, -5.22], [6.61, -5.22], 0.9, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([6.61, -5.22], [6.61, 4.05], 0.17, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.61, -5.22], [6.61, 4.05], 0.5, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.61, -5.22], [6.61, 4.05], 0.83, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.61, -5.22], [6.61, 4.05], 0.17, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.61, -5.22], [6.61, 4.05], 0.5, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.61, -5.22], [6.61, 4.05], 0.83, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.12, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.38, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.62, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.88, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.12, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.38, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.62, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([6.61, 4.05], [-6.88, 4.05], 0.88, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([-6.88, 4.05], [-6.88, -5.22], 0.17, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.88, 4.05], [-6.88, -5.22], 0.5, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.88, 4.05], [-6.88, -5.22], 0.83, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.88, 4.05], [-6.88, -5.22], 0.17, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.88, 4.05], [-6.88, -5.22], 0.5, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.88, 4.05], [-6.88, -5.22], 0.83, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.door([-6.88, -5.22], [6.61, -5.22], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.88, -5.22], [6.61, -5.22], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.88, 6.61, -5.22, 4.05, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('wood')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Overture h8.7 eave 7 ridge 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Not digitized.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
