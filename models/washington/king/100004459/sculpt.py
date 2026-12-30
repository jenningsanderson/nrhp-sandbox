#!/usr/bin/env python3
"""Knights of Columbus Hall - Council No. 676 (100004459), Seattle — individual manual sculpt.
Evidence read/seen: S7: 3-story L-shaped Beaux Arts hall, dark red clinker brick/sandstone/cement plaster, tall concrete foundation; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 65fa5db2-1969-47d4-aa86-b0699f259088, plan 41.0x25.5 m, fill 0.79, azimuth 95.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 14 m, total 16 m. 3 stories; Overture h19 slope eave 14 total 16.
Gaps: Text-only; L wings approx."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'65fa5db2-1969-47d4-aa86-b0699f259088','version':1,
  'outline':[[-122.3222256,47.6130752],[-122.3222306,47.6132677],[-122.3224029,47.6132656],[-122.3227348,47.613262],[-122.322748,47.6132619],[-122.3227474,47.6132405],[-122.322747,47.613229],[-122.322743,47.613069],[-122.3222256,47.6130752]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100004459', '65fa5db2-1969-47d4-aa86-b0699f259088', 'Knights of Columbus Hall - Council No. 676'
WALL, ROOF, ACCENT = (0.48, 0.3, 0.25, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 14, 16

def build():
    f = Frame(GERS, 95.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.4, 25.04, -15.2, -1.57, 14)  # wing 0
    f.flat_roof(-11.4, 25.04, -15.2, -1.57, 14.12)
    f.walls_rect(-11.4, 5, -15.2, 7.51, 14)  # wing 1
    f.flat_roof(-11.4, 5, -15.2, 7.51, 14.12)
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.06, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.19, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.31, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.44, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.56, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.69, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.81, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.94, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.06, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.19, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.31, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.44, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.56, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.69, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.81, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.94, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.06, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.19, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.31, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.44, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.56, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.69, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.81, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-11.4, -15.2], [25.04, -15.2], 0.94, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([25.04, -15.2], [25.04, 7.51], 0.1, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([25.04, -15.2], [25.04, 7.51], 0.3, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([25.04, -15.2], [25.04, 7.51], 0.5, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([25.04, -15.2], [25.04, 7.51], 0.7, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([25.04, -15.2], [25.04, 7.51], 0.9, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([25.04, -15.2], [25.04, 7.51], 0.1, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([25.04, -15.2], [25.04, 7.51], 0.3, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([25.04, -15.2], [25.04, 7.51], 0.5, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([25.04, -15.2], [25.04, 7.51], 0.7, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([25.04, -15.2], [25.04, 7.51], 0.9, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([25.04, -15.2], [25.04, 7.51], 0.1, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([25.04, -15.2], [25.04, 7.51], 0.3, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([25.04, -15.2], [25.04, 7.51], 0.5, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([25.04, -15.2], [25.04, 7.51], 0.7, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([25.04, -15.2], [25.04, 7.51], 0.9, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.07, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.21, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.36, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.5, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.64, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.79, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.93, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.07, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.21, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.36, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.5, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.64, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.79, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.93, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.07, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.21, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.36, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.5, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.64, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.79, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([25.04, 7.51], [-11.4, 7.51], 0.93, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.1, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.3, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.5, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.7, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.9, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.1, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.3, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.5, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.7, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.9, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.1, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.3, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.5, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.7, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-11.4, 7.51], [-11.4, -15.2], 0.9, 1.6, 10.28, 13.45)  # other floor 3
    f.door([-11.4, -15.2], [25.04, -15.2], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.4, -15.2], [25.04, -15.2], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.4, 25.04, -15.2, 7.51, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-11.58, 25.22, -15.38, 7.69, 14, mat="trim", h0=13.3)  # cornice band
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
             "heightNote": '3 stories; Overture h19 slope eave 14 total 16.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; L wings approx.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
