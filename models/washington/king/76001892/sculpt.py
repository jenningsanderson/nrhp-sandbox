#!/usr/bin/env python3
"""Triangle Hotel and Bar (76001892), Seattle — individual manual sculpt.
Evidence read/seen: S7: 3-story brick Flatiron triangle, rusticated Flemish bond pointed arches; Photo p1 viewed narrow wedge hotel.
Footprint: Overture 2026-12-16.0 GERS 8cfaf0ee-afeb-4160-9b51-3911327e0a22, plan 15.1x8.0 m, fill 0.51, azimuth 160.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 12 m, total 14 m. 3 stories; Overture h26.8 spurious/floors3 eave 12 total 14.
Gaps: Wedge simplified footprint."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'8cfaf0ee-afeb-4160-9b51-3911327e0a22','version':1,
  'outline':[[-122.3345097,47.5968484],[-122.334411,47.5967297],[-122.334398,47.5967305],[-122.3343973,47.5968488],[-122.3345097,47.5968484]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '76001892', '8cfaf0ee-afeb-4160-9b51-3911327e0a22', 'Triangle Hotel and Bar'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 12, 14

def build():
    f = Frame(GERS, 160.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-6, 4.76, -2.45, 3.26, 12)  # main mass 10.8x5.7 m
    f.flat_roof(-6, 4.76, -2.45, 3.26, 12.12)
    f.arch([-6, -2.45], [4.76, -2.45], 0.1, 1.29, 0.1, 3.7)  # ground arch front
    f.arch([-6, -2.45], [4.76, -2.45], 0.3, 1.29, 0.1, 3.7)  # ground arch front
    f.arch([-6, -2.45], [4.76, -2.45], 0.5, 1.29, 0.1, 3.7)  # ground arch front
    f.arch([-6, -2.45], [4.76, -2.45], 0.7, 1.29, 0.1, 3.7)  # ground arch front
    f.arch([-6, -2.45], [4.76, -2.45], 0.9, 1.29, 0.1, 3.7)  # ground arch front
    f.arch([-6, -2.45], [4.76, -2.45], 0.1, 1.3, 4.95, 7.45)  # front floor 2
    f.arch([-6, -2.45], [4.76, -2.45], 0.3, 1.3, 4.95, 7.45)  # front floor 2
    f.arch([-6, -2.45], [4.76, -2.45], 0.5, 1.3, 4.95, 7.45)  # front floor 2
    f.arch([-6, -2.45], [4.76, -2.45], 0.7, 1.3, 4.95, 7.45)  # front floor 2
    f.arch([-6, -2.45], [4.76, -2.45], 0.9, 1.3, 4.95, 7.45)  # front floor 2
    f.arch([-6, -2.45], [4.76, -2.45], 0.1, 1.3, 8.95, 11.45)  # front floor 3
    f.arch([-6, -2.45], [4.76, -2.45], 0.3, 1.3, 8.95, 11.45)  # front floor 3
    f.arch([-6, -2.45], [4.76, -2.45], 0.5, 1.3, 8.95, 11.45)  # front floor 3
    f.arch([-6, -2.45], [4.76, -2.45], 0.7, 1.3, 8.95, 11.45)  # front floor 3
    f.arch([-6, -2.45], [4.76, -2.45], 0.9, 1.3, 8.95, 11.45)  # front floor 3
    f.arch([4.76, -2.45], [4.76, 3.26], 0.17, 1.3, 0.95, 3.45)  # side floor 1
    f.arch([4.76, -2.45], [4.76, 3.26], 0.5, 1.3, 0.95, 3.45)  # side floor 1
    f.arch([4.76, -2.45], [4.76, 3.26], 0.83, 1.3, 0.95, 3.45)  # side floor 1
    f.arch([4.76, -2.45], [4.76, 3.26], 0.17, 1.3, 4.95, 7.45)  # side floor 2
    f.arch([4.76, -2.45], [4.76, 3.26], 0.5, 1.3, 4.95, 7.45)  # side floor 2
    f.arch([4.76, -2.45], [4.76, 3.26], 0.83, 1.3, 4.95, 7.45)  # side floor 2
    f.arch([4.76, -2.45], [4.76, 3.26], 0.17, 1.3, 8.95, 11.45)  # side floor 3
    f.arch([4.76, -2.45], [4.76, 3.26], 0.5, 1.3, 8.95, 11.45)  # side floor 3
    f.arch([4.76, -2.45], [4.76, 3.26], 0.83, 1.3, 8.95, 11.45)  # side floor 3
    f.arch([4.76, 3.26], [-6, 3.26], 0.12, 1.3, 0.95, 3.45)  # back floor 1
    f.arch([4.76, 3.26], [-6, 3.26], 0.38, 1.3, 0.95, 3.45)  # back floor 1
    f.arch([4.76, 3.26], [-6, 3.26], 0.62, 1.3, 0.95, 3.45)  # back floor 1
    f.arch([4.76, 3.26], [-6, 3.26], 0.88, 1.3, 0.95, 3.45)  # back floor 1
    f.arch([4.76, 3.26], [-6, 3.26], 0.12, 1.3, 4.95, 7.45)  # back floor 2
    f.arch([4.76, 3.26], [-6, 3.26], 0.38, 1.3, 4.95, 7.45)  # back floor 2
    f.arch([4.76, 3.26], [-6, 3.26], 0.62, 1.3, 4.95, 7.45)  # back floor 2
    f.arch([4.76, 3.26], [-6, 3.26], 0.88, 1.3, 4.95, 7.45)  # back floor 2
    f.arch([4.76, 3.26], [-6, 3.26], 0.12, 1.3, 8.95, 11.45)  # back floor 3
    f.arch([4.76, 3.26], [-6, 3.26], 0.38, 1.3, 8.95, 11.45)  # back floor 3
    f.arch([4.76, 3.26], [-6, 3.26], 0.62, 1.3, 8.95, 11.45)  # back floor 3
    f.arch([4.76, 3.26], [-6, 3.26], 0.88, 1.3, 8.95, 11.45)  # back floor 3
    f.arch([-6, 3.26], [-6, -2.45], 0.17, 1.3, 0.95, 3.45)  # other floor 1
    f.arch([-6, 3.26], [-6, -2.45], 0.5, 1.3, 0.95, 3.45)  # other floor 1
    f.arch([-6, 3.26], [-6, -2.45], 0.83, 1.3, 0.95, 3.45)  # other floor 1
    f.arch([-6, 3.26], [-6, -2.45], 0.17, 1.3, 4.95, 7.45)  # other floor 2
    f.arch([-6, 3.26], [-6, -2.45], 0.5, 1.3, 4.95, 7.45)  # other floor 2
    f.arch([-6, 3.26], [-6, -2.45], 0.83, 1.3, 4.95, 7.45)  # other floor 2
    f.arch([-6, 3.26], [-6, -2.45], 0.17, 1.3, 8.95, 11.45)  # other floor 3
    f.arch([-6, 3.26], [-6, -2.45], 0.5, 1.3, 8.95, 11.45)  # other floor 3
    f.arch([-6, 3.26], [-6, -2.45], 0.83, 1.3, 8.95, 11.45)  # other floor 3
    f.door([-6, -2.45], [4.76, -2.45], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6, -2.45], [4.76, -2.45], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6, 4.76, -2.45, 3.26, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-6.18, 4.94, -2.63, 3.44, 12, mat="trim", h0=11.4)  # cornice band
    f.box("wall", -6, 4.76, -2.45, -2.15, 12, 14)  # parapet front
    f.box("wall", -6, 4.76, 2.96, 3.26, 12, 14)  # parapet back
    f.box("wall", -6, -5.7, -2.45, 3.26, 12, 14)  # parapet side
    f.box("wall", 4.46, 4.76, -2.45, 3.26, 12, 14)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '3 stories; Overture h26.8 spurious/floors3 eave 12 total 14.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Wedge simplified footprint.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
