#!/usr/bin/env python3
"""Preston Community Clubhouse (08001186), Preston — individual manual sculpt.
Evidence read/seen: S7: National Park Rustic stone/wood shingle clubhouse concrete foundation; Photos not digitized — text-only. Match provisional dist 202m name matches.
Footprint: Overture 2026-12-16.0 GERS 532c42bd-90c9-4873-872c-fb2de59a50c5, plan 29.0x21.5 m, fill 0.62, azimuth 44.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.2 m, total 7 m. 1 story eave 4.2 ridge 7; Overture h5.4.
Gaps: Text-only; provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'532c42bd-90c9-4873-872c-fb2de59a50c5','version':2,
  'outline':[[-121.9290356,47.523455],[-121.9292665,47.523518],[-121.9293908,47.5233238],[-121.9292908,47.5232917],[-121.9292235,47.5232701],[-121.9291725,47.5233562],[-121.929135,47.5233469],[-121.9291113,47.5233852],[-121.9290792,47.5233773],[-121.9290356,47.523455]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '08001186', '532c42bd-90c9-4873-872c-fb2de59a50c5', 'Preston Community Clubhouse'
WALL, ROOF, ACCENT = (0.62, 0.56, 0.48, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.2, 7

def build():
    f = Frame(GERS, 44.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.1, 11.77, -3.57, 13.35, 4.2)  # main mass 22.9x16.9 m
    f.gable_roof(-11.1, 11.77, -3.57, 13.35, 4.2, 7, axis="x", over=0.35)
    f.gable_roof(-6.67, 7.33, -6.17, -3.57, 3.8, 5.2, axis="y", over=0.25)  # porch roof
    f.column(-6.37, -5.87, 0, 3.4, r=0.14)  # porch column
    f.column(-3.02, -5.87, 0, 3.4, r=0.14)  # porch column
    f.column(0.33, -5.87, 0, 3.4, r=0.14)  # porch column
    f.column(3.68, -5.87, 0, 3.4, r=0.14)  # porch column
    f.column(7.03, -5.87, 0, 3.4, r=0.14)  # porch column
    f.chimney(9.48, 4.89, 2.7, 8.2, w=1.2)
    f.rect([-11.1, -3.57], [11.77, -3.57], 0.06, 1.6, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-11.1, -3.57], [11.77, -3.57], 0.19, 1.6, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-11.1, -3.57], [11.77, -3.57], 0.31, 1.6, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-11.1, -3.57], [11.77, -3.57], 0.69, 1.6, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-11.1, -3.57], [11.77, -3.57], 0.81, 1.6, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-11.1, -3.57], [11.77, -3.57], 0.94, 1.6, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([11.77, -3.57], [11.77, 13.35], 0.1, 1.6, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([11.77, -3.57], [11.77, 13.35], 0.3, 1.6, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([11.77, -3.57], [11.77, 13.35], 0.5, 1.6, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([11.77, -3.57], [11.77, 13.35], 0.7, 1.6, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([11.77, -3.57], [11.77, 13.35], 0.9, 1.6, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.07, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.21, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.36, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.5, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.64, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.79, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([11.77, 13.35], [-11.1, 13.35], 0.93, 1.6, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([-11.1, 13.35], [-11.1, -3.57], 0.1, 1.6, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-11.1, 13.35], [-11.1, -3.57], 0.3, 1.6, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-11.1, 13.35], [-11.1, -3.57], 0.5, 1.6, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-11.1, 13.35], [-11.1, -3.57], 0.7, 1.6, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-11.1, 13.35], [-11.1, -3.57], 0.9, 1.6, 0.95, 3.65, mullions=1)  # other floor 1
    f.door([-11.1, -3.57], [11.77, -3.57], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.1, -3.57], [11.77, -3.57], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.1, 11.77, -3.57, 13.35, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stone')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story eave 4.2 ridge 7; Overture h5.4.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
