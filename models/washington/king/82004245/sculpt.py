#!/usr/bin/env python3
"""Nihon Go Gakko (82004245), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1913 simple 2-story school square plan plain cornice/parapet flat roof double-hung windows, 1-story rustic hip annex; Photo p1 viewed long school block.
Footprint: Overture 2026-12-16.0 GERS cac46292-8188-494f-9b89-0ce8ffaf20b5, plan 42.0x34.0 m, fill 0.62, azimuth 103.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 11.3 m. 2 tall stories; Overture h11.3 eave 10 total 11.3.
Gaps: Annex simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'cac46292-8188-494f-9b89-0ce8ffaf20b5','version':1,
  'outline':[[-122.3117102,47.5978873],[-122.3122052,47.5978915],[-122.3122065,47.5978232],[-122.3120793,47.5978221],[-122.3120796,47.5978099],[-122.3121462,47.5978105],[-122.3121484,47.5976948],[-122.3121641,47.597695],[-122.3121651,47.5976434],[-122.311944,47.5976415],[-122.3119408,47.5978098],[-122.3119191,47.5978096],[-122.3119221,47.5976474],[-122.3117147,47.5976456],[-122.3117102,47.5978873]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004245', 'cac46292-8188-494f-9b89-0ce8ffaf20b5', 'Nihon Go Gakko'
WALL, ROOF, ACCENT = (0.86, 0.79, 0.67, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 11.3

def build():
    f = Frame(GERS, 103.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.06, 21.06, -11.27, 15.54, 10)  # main mass 33.1x26.8 m
    f.flat_roof(-12.06, 21.06, -11.27, 15.54, 10.12)
    f.gable_roof(-8.94, -1.94, -13.67, -11.27, 4.5, 5.9, axis="y", over=0.25)  # porch roof
    f.column(-8.64, -13.37, 0, 4.1, r=0.14)  # porch column
    f.column(-2.24, -13.37, 0, 4.1, r=0.14)  # porch column
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.05, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.15, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.25, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.35, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.65, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.75, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.85, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.95, 1.5, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.05, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.15, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.25, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.35, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.45, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.55, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.65, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.75, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.85, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([-12.06, -11.27], [21.06, -11.27], 0.95, 1.5, 5.95, 9.45, mullions=1)  # front floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.07, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.21, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.36, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.5, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.64, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.79, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.93, 1.5, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([21.06, -11.27], [21.06, 15.54], 0.07, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.21, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.36, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.5, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.64, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.79, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, -11.27], [21.06, 15.54], 0.93, 1.5, 5.95, 9.45, mullions=1)  # side floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.06, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.17, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.28, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.39, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.5, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.61, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.72, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.83, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.94, 1.5, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.06, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.17, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.28, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.39, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.5, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.61, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.72, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.83, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([21.06, 15.54], [-12.06, 15.54], 0.94, 1.5, 5.95, 9.45, mullions=1)  # back floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.07, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.21, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.36, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.5, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.64, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.79, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.93, 1.5, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.07, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.21, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.36, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.5, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.64, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.79, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.rect([-12.06, 15.54], [-12.06, -11.27], 0.93, 1.5, 5.95, 9.45, mullions=1)  # other floor 2
    f.door([-12.06, -11.27], [21.06, -11.27], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.06, -11.27], [21.06, -11.27], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.06, 21.06, -11.27, 15.54, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-12.24, 21.24, -11.45, 15.72, 10, mat="trim", h0=9.5)  # cornice band
    f.box("wall", -12.06, 21.06, -11.27, -10.97, 10, 11.3)  # parapet front
    f.box("wall", -12.06, 21.06, 15.24, 15.54, 10, 11.3)  # parapet back
    f.box("wall", -12.06, -11.76, -11.27, 15.54, 10, 11.3)  # parapet side
    f.box("wall", 20.76, 21.06, -11.27, 15.54, 10, 11.3)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 tall stories; Overture h11.3 eave 10 total 11.3.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Annex simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
