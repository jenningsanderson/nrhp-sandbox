#!/usr/bin/env python3
"""Woodinville School (100001517), Woodinville — individual manual sculpt.
Evidence read/seen: S7: Art Deco brick school concrete foundation; Photos not digitized — text-only. Footprint named YMCA.
Footprint: Overture 2026-12-16.0 GERS cd66a86a-991e-4cd4-8ab2-693bf5891405, plan 37.5x21.9 m, fill 0.98, azimuth 179.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 11 m. 2 stories; Overture h5.8 eave 9 total 11.
Gaps: Text-only; footprint identity uncertain."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'cd66a86a-991e-4cd4-8ab2-693bf5891405','version':2,
  'outline':[[-122.1630612,47.7539947],[-122.1633486,47.7539964],[-122.1633528,47.7536603],[-122.1630599,47.7536575],[-122.1630612,47.7539947]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100001517', 'cd66a86a-991e-4cd4-8ab2-693bf5891405', 'Woodinville School'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 11

def build():
    f = Frame(GERS, 179.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.72, 18.78, -11.05, 10.87, 9)  # main mass 37.5x21.9 m
    f.flat_roof(-18.72, 18.78, -11.05, 10.87, 9.12)
    f.walls_rect(-4.97, 5.03, -12.76, -2.76, 12)  # tower
    f.flat_roof(-4.97, 5.03, -12.76, -2.76, 12.12)
    f.shed_roof(-4.97, 5.03, -14.05, -11.05, 5.5, 6, low_side="y0", over=0.25)  # porch roof
    f.column(-4.67, -13.75, 0, 5.6, r=0.14)  # porch column
    f.column(-1.54, -13.75, 0, 5.6, r=0.14)  # porch column
    f.column(1.6, -13.75, 0, 5.6, r=0.14)  # porch column
    f.column(4.73, -13.75, 0, 5.6, r=0.14)  # porch column
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.05, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.14, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.23, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.32, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.41, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.59, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.68, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.77, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.86, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.95, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.05, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.14, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.23, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.32, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.41, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.5, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.59, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.68, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.77, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.86, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-18.72, -11.05], [18.78, -11.05], 0.95, 1.7, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([18.78, -11.05], [18.78, 10.87], 0.08, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([18.78, -11.05], [18.78, 10.87], 0.25, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([18.78, -11.05], [18.78, 10.87], 0.42, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([18.78, -11.05], [18.78, 10.87], 0.58, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([18.78, -11.05], [18.78, 10.87], 0.75, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([18.78, -11.05], [18.78, 10.87], 0.92, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([18.78, -11.05], [18.78, 10.87], 0.08, 1.7, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([18.78, -11.05], [18.78, 10.87], 0.25, 1.7, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([18.78, -11.05], [18.78, 10.87], 0.42, 1.7, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([18.78, -11.05], [18.78, 10.87], 0.58, 1.7, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([18.78, -11.05], [18.78, 10.87], 0.75, 1.7, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([18.78, -11.05], [18.78, 10.87], 0.92, 1.7, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.05, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.15, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.25, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.35, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.45, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.55, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.65, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.75, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.85, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.95, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.05, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.15, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.25, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.35, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.45, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.55, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.65, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.75, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.85, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([18.78, 10.87], [-18.72, 10.87], 0.95, 1.7, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.08, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.25, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.42, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.58, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.75, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.92, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.08, 1.7, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.25, 1.7, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.42, 1.7, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.58, 1.7, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.75, 1.7, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-18.72, 10.87], [-18.72, -11.05], 0.92, 1.7, 5.45, 8.45, mullions=1)  # other floor 2
    f.door([-18.72, -11.05], [18.78, -11.05], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.72, -11.05], [18.78, -11.05], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.72, 18.78, -11.05, 10.87, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -18.72, 18.78, -11.05, -10.75, 9, 11)  # parapet front
    f.box("wall", -18.72, 18.78, 10.57, 10.87, 9, 11)  # parapet back
    f.box("wall", -18.72, -18.42, -11.05, 10.87, 9, 11)  # parapet side
    f.box("wall", 18.48, 18.78, -11.05, 10.87, 9, 11)  # parapet side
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
             "heightNote": '2 stories; Overture h5.8 eave 9 total 11.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint identity uncertain.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
