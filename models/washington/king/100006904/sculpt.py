#!/usr/bin/env python3
"""University National Bank Building (100006904), Seattle — individual manual sculpt.
Evidence read/seen: Nomination Text/Photos NOT digitized (1965B placeholders). University National Bank footprint only.
Footprint: Overture 2026-12-16.0 GERS 91e339d3-4c44-4745-afee-a32d4bdaee1c, plan 37.8x33.9 m, fill 0.59, azimuth 68.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 12 m, total 14.5 m. Overture h14.5 eave 12 total 14.5.
Gaps: Not digitized; form inferred bank block."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'91e339d3-4c44-4745-afee-a32d4bdaee1c','version':1,
  'outline':[[-122.3125854,47.661574],[-122.3130119,47.661574],[-122.3130141,47.6613828],[-122.3130092,47.6613706],[-122.3130026,47.6613661],[-122.312996,47.6613616],[-122.3129779,47.6613584],[-122.3125881,47.6613581],[-122.3125854,47.661574]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100006904', '91e339d3-4c44-4745-afee-a32d4bdaee1c', 'University National Bank Building'
WALL, ROOF, ACCENT = (0.8, 0.72, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 12, 14.5

def build():
    f = Frame(GERS, 68.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-5.29, 23.76, -10.81, 15.22, 12)  # main mass 29.1x26.0 m
    f.flat_roof(-5.29, 23.76, -10.81, 15.22, 12.12)
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.06, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.17, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.28, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.39, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.5, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.61, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.72, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.83, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.94, 1.94, 0.1, 3.7)  # ground arch front
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.06, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.17, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.28, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.39, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.5, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.61, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.72, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.83, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.94, 1.8, 4.95, 7.45)  # front floor 2
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.06, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.17, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.28, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.39, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.5, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.61, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.72, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.83, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([-5.29, -10.81], [23.76, -10.81], 0.94, 1.8, 8.95, 11.45)  # front floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.06, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.19, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.31, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.44, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.56, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.69, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.81, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.94, 1.8, 0.95, 3.45)  # side floor 1
    f.arch([23.76, -10.81], [23.76, 15.22], 0.06, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.19, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.31, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.44, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.56, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.69, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.81, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.94, 1.8, 4.95, 7.45)  # side floor 2
    f.arch([23.76, -10.81], [23.76, 15.22], 0.06, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.19, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.31, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.44, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.56, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.69, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.81, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, -10.81], [23.76, 15.22], 0.94, 1.8, 8.95, 11.45)  # side floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.06, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.19, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.31, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.44, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.56, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.69, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.81, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.94, 1.8, 0.95, 3.45)  # back floor 1
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.06, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.19, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.31, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.44, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.56, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.69, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.81, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.94, 1.8, 4.95, 7.45)  # back floor 2
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.06, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.19, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.31, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.44, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.56, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.69, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.81, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([23.76, 15.22], [-5.29, 15.22], 0.94, 1.8, 8.95, 11.45)  # back floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.06, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.19, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.31, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.44, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.56, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.69, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.81, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.94, 1.8, 0.95, 3.45)  # other floor 1
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.06, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.19, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.31, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.44, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.56, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.69, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.81, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.94, 1.8, 4.95, 7.45)  # other floor 2
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.06, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.19, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.31, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.44, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.56, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.69, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.81, 1.8, 8.95, 11.45)  # other floor 3
    f.arch([-5.29, 15.22], [-5.29, -10.81], 0.94, 1.8, 8.95, 11.45)  # other floor 3
    f.door([-5.29, -10.81], [23.76, -10.81], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-5.29, -10.81], [23.76, -10.81], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-5.29, 23.76, -10.81, 15.22, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-5.47, 23.94, -10.99, 15.4, 12, mat="trim", h0=11.4)  # cornice band
    f.box("wall", -5.29, 23.76, -10.81, -10.51, 12, 14.5)  # parapet front
    f.box("wall", -5.29, 23.76, 14.92, 15.22, 12, 14.5)  # parapet back
    f.box("wall", -5.29, -4.99, -10.81, 15.22, 12, 14.5)  # parapet side
    f.box("wall", 23.46, 23.76, -10.81, 15.22, 12, 14.5)  # parapet side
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
             "heightNote": 'Overture h14.5 eave 12 total 14.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Not digitized; form inferred bank block.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
