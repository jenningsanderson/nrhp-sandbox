#!/usr/bin/env python3
"""Issaquah Depot (90001461), Issaquah — individual manual sculpt.
Evidence read/seen: S7: 1-story wood-frame depot weatherboard, low-pitch gable wood shingle broadly extended eaves; Photo p1 viewed: dark depot, cross gable, platform.
Footprint: Overture 2026-12-16.0 GERS a853ff34-8e3a-46f0-9e3f-7da8c16223dd, plan 29.0x11.5 m, fill 0.83, azimuth 167.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.8 m, total 6.2 m. 1 story; Overture h5.2 eave 3.8 ridge 6.2.
Gaps: Platform/track excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'a853ff34-8e3a-46f0-9e3f-7da8c16223dd','version':2,
  'outline':[[-122.0354319,47.5311969],[-122.0355543,47.5311734],[-122.0354502,47.5309255],[-122.0353278,47.5309489],[-122.0353878,47.5310918],[-122.0353726,47.5310947],[-122.0353901,47.5311364],[-122.0354053,47.5311335],[-122.0354319,47.5311969]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '90001461', 'a853ff34-8e3a-46f0-9e3f-7da8c16223dd', 'Issaquah Depot'
WALL, ROOF, ACCENT = (0.42, 0.34, 0.28, 1), (0.36, 0.33, 0.3, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 3.8, 6.2

def build():
    f = Frame(GERS, 167.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.78, 15.68, -7.74, 2.77, 3.8)  # main mass 26.5x10.5 m
    f.gable_roof(-10.78, 15.68, -7.74, 2.77, 3.8, 6.2, axis="x", over=0.35)
    f.walls_rect(2.92, 9.92, -7.74, 2.77, 3.8)  # cross-gable wing
    f.gable_roof(2.92, 9.92, -7.74, 2.77, 3.8, 6.6, axis="y", over=0.3)
    f.box("roof", -9.55, 14.45, -9.94, -7.74, 3.4, 3.65)  # canopy/marquee
    f.chimney(-2.85, -2.49, 2.3, 7, w=0.85)
    f.rect([-10.78, -7.74], [15.68, -7.74], 0.07, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.78, -7.74], [15.68, -7.74], 0.21, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.78, -7.74], [15.68, -7.74], 0.36, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.78, -7.74], [15.68, -7.74], 0.64, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.78, -7.74], [15.68, -7.74], 0.79, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.78, -7.74], [15.68, -7.74], 0.93, 1.3, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([15.68, -7.74], [15.68, 2.77], 0.17, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([15.68, -7.74], [15.68, 2.77], 0.5, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([15.68, -7.74], [15.68, 2.77], 0.83, 1.3, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([15.68, 2.77], [-10.78, 2.77], 0.08, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([15.68, 2.77], [-10.78, 2.77], 0.25, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([15.68, 2.77], [-10.78, 2.77], 0.42, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([15.68, 2.77], [-10.78, 2.77], 0.58, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([15.68, 2.77], [-10.78, 2.77], 0.75, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([15.68, 2.77], [-10.78, 2.77], 0.92, 1.3, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([-10.78, 2.77], [-10.78, -7.74], 0.17, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-10.78, 2.77], [-10.78, -7.74], 0.5, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-10.78, 2.77], [-10.78, -7.74], 0.83, 1.3, 0.95, 3.25, mullions=1)  # other floor 1
    f.door([-10.78, -7.74], [15.68, -7.74], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.78, -7.74], [15.68, -7.74], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.78, 15.68, -7.74, 2.77, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h5.2 eave 3.8 ridge 6.2.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Platform/track excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
