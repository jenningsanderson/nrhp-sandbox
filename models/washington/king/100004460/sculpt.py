#!/usr/bin/env python3
"""Eng, Jim and Betty, House (100004460), Seattle — individual manual sculpt.
Evidence read/seen: S7: mid-century modern ~2500sqft, tan Roman stacked brick, flat-roof entry on wood beams, 3 large 6x6.5ft picture windows E, triangular clerestories, stone fireplace/chimney, carport; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS c8f4ba93-983f-422d-9d26-45bacd445990, plan 23.0x12.6 m, fill 0.68, azimuth 79.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.6 m, total 4.3 m. 1 story; Overture h4.3, eave 3.6 total 4.3.
Gaps: Text-only; carport omitted, clerestory as glass band."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c8f4ba93-983f-422d-9d26-45bacd445990','version':2,
  'outline':[[-122.2876466,47.5292941],[-122.2873632,47.5292946],[-122.2873636,47.5293948],[-122.287446,47.5293947],[-122.287446,47.5293878],[-122.2875379,47.5293877],[-122.2875378,47.5293567],[-122.2876468,47.5293566],[-122.2876466,47.5292941]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100004460', 'c8f4ba93-983f-422d-9d26-45bacd445990', 'Eng, Jim and Betty, House'
WALL, ROOF, ACCENT = (0.76, 0.64, 0.5, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 3.6, 4.3

def build():
    f = Frame(GERS, 79.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.26, 8.7, -7.74, 2.64, 3.6)  # main mass 19.0x10.4 m
    f.flat_roof(-10.26, 8.7, -7.74, 2.64, 3.72)
    f.walls_rect(-8.36, 6.8, -7.74, -6.5, 3.6, mat="accent", h0=2.9)  # clerestory/glass band
    f.flat_roof(-8.36, 6.8, -7.74, -6.5, 3.72)
    f.chimney(4.91, -1.51, 2.1, 5.2, w=1.2)
    f.box("roof", -4.28, 2.72, -10.24, -7.74, 3.2, 3.45)  # canopy/marquee
    f.rect([-10.26, -7.74], [8.7, -7.74], 0.1, 2.2, 0.95, 3.05, mullions=1)  # front floor 1
    f.rect([-10.26, -7.74], [8.7, -7.74], 0.3, 2.2, 0.95, 3.05, mullions=1)  # front floor 1
    f.rect([-10.26, -7.74], [8.7, -7.74], 0.7, 2.2, 0.95, 3.05, mullions=1)  # front floor 1
    f.rect([-10.26, -7.74], [8.7, -7.74], 0.9, 2.2, 0.95, 3.05, mullions=1)  # front floor 1
    f.rect([8.7, -7.74], [8.7, 2.64], 0.17, 2.2, 0.95, 3.05, mullions=1)  # side floor 1
    f.rect([8.7, -7.74], [8.7, 2.64], 0.5, 2.2, 0.95, 3.05, mullions=1)  # side floor 1
    f.rect([8.7, -7.74], [8.7, 2.64], 0.83, 2.2, 0.95, 3.05, mullions=1)  # side floor 1
    f.rect([8.7, 2.64], [-10.26, 2.64], 0.12, 2.2, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([8.7, 2.64], [-10.26, 2.64], 0.38, 2.2, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([8.7, 2.64], [-10.26, 2.64], 0.62, 2.2, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([8.7, 2.64], [-10.26, 2.64], 0.88, 2.2, 0.95, 3.05, mullions=1)  # back floor 1
    f.rect([-10.26, 2.64], [-10.26, -7.74], 0.17, 2.2, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-10.26, 2.64], [-10.26, -7.74], 0.5, 2.2, 0.95, 3.05, mullions=1)  # other floor 1
    f.rect([-10.26, 2.64], [-10.26, -7.74], 0.83, 2.2, 0.95, 3.05, mullions=1)  # other floor 1
    f.door([-10.26, -7.74], [8.7, -7.74], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.26, -7.74], [8.7, -7.74], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.26, 8.7, -7.74, 2.64, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h4.3, eave 3.6 total 4.3.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; carport omitted, clerestory as glass band.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
