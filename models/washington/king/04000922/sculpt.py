#!/usr/bin/env python3
"""Falls City Masonic Hall (04000922), Fall City — individual manual sculpt.
Evidence read/seen: S7: 2-story wood-frame Masonic hall 36x77ft, front-gabled moderately steep roof, prominent in Fall City; Photo p1 viewed: long white gabled hall, small entry porch.
Footprint: Overture 2026-12-16.0 GERS 55de4e39-79e2-4477-9e2b-7730a002f7dc, plan 13.5x12.1 m, fill 0.61, azimuth 125.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 10.8 m. 2 tall stories; Overture h3.6 rejected, eave 7 ridge 10.8.
Gaps: Interior lodge detail omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'55de4e39-79e2-4477-9e2b-7730a002f7dc','version':2,
  'outline':[[-121.890536,47.566607],[-121.890512,47.566658],[-121.890549,47.566666],[-121.890532,47.566702],[-121.890634,47.566724],[-121.890675,47.566637],[-121.890536,47.566607]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '04000922', '55de4e39-79e2-4477-9e2b-7730a002f7dc', 'Falls City Masonic Hall'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.4, 0.38, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 10.8

def build():
    f = Frame(GERS, 125.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.23, 4.77, -12.47, 10.53, 7)  # main mass 11.0x23.0 m
    f.gable_roof(-6.23, 4.77, -12.47, 10.53, 7, 10.8, axis="y", over=0.35)
    f.gable_roof(-3.23, 1.77, -14.27, -12.47, 3.4, 4.8, axis="y", over=0.25)  # porch roof
    f.column(-2.93, -13.97, 0, 3, r=0.14)  # porch column
    f.column(1.47, -13.97, 0, 3, r=0.14)  # porch column
    f.chimney(-0.73, 5.93, 5.5, 11.4, w=0.85)
    f.rect([-6.23, -12.47], [4.77, -12.47], 0.17, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.23, -12.47], [4.77, -12.47], 0.83, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.23, -12.47], [4.77, -12.47], 0.17, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.23, -12.47], [4.77, -12.47], 0.5, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.23, -12.47], [4.77, -12.47], 0.83, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.07, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.21, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.36, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.5, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.64, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.79, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.93, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([4.77, -12.47], [4.77, 10.53], 0.07, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.21, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.36, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.5, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.64, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.79, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, -12.47], [4.77, 10.53], 0.93, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([4.77, 10.53], [-6.23, 10.53], 0.25, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([4.77, 10.53], [-6.23, 10.53], 0.75, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([4.77, 10.53], [-6.23, 10.53], 0.25, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([4.77, 10.53], [-6.23, 10.53], 0.75, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.07, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.21, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.36, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.5, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.64, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.79, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.93, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.07, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.21, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.36, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.5, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.64, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.79, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.23, 10.53], [-6.23, -12.47], 0.93, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.door([-6.23, -12.47], [4.77, -12.47], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.23, -12.47], [4.77, -12.47], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.23, 4.77, -12.47, 10.53, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 tall stories; Overture h3.6 rejected, eave 7 ridge 10.8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Interior lodge detail omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
