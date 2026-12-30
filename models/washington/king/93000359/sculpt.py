#!/usr/bin/env python3
"""Phillips House (93000359), Seattle — individual manual sculpt.
Evidence read/seen: S7: Classical Revival wood-frame 3 stories partial basement; Photo p1 viewed shingled house, bay windows, dormers, chimney. Match provisional.
Footprint: Overture 2026-12-16.0 GERS 4fd36ab1-3f6d-4b0f-bb3c-56d01d4f3c0b, plan 19.0x20.4 m, fill 0.7, azimuth 161.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 13.5 m. 3 stories; Overture h14.8 eave 10 ridge 13.5.
Gaps: Provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'4fd36ab1-3f6d-4b0f-bb3c-56d01d4f3c0b','version':1,
  'outline':[[-122.3227152,47.6128882],[-122.3227117,47.6128896],[-122.3227458,47.612927],[-122.3227999,47.6129046],[-122.3227957,47.6128999],[-122.3228247,47.6128879],[-122.3228481,47.6129137],[-122.3229588,47.6128679],[-122.3228375,47.6127348],[-122.3227636,47.6127654],[-122.3227615,47.6127631],[-122.3227196,47.6127804],[-122.3227218,47.6127828],[-122.3226472,47.6128136],[-122.3227152,47.6128882]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '93000359', '4fd36ab1-3f6d-4b0f-bb3c-56d01d4f3c0b', 'Phillips House'
WALL, ROOF, ACCENT = (0.72, 0.64, 0.54, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 13.5

def build():
    f = Frame(GERS, 161.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.45, 8.48, -10.63, 6.41, 10)  # main mass 15.9x17.0 m
    f.hip_roof(-7.45, 8.48, -10.63, 6.41, 10, 13.5, 5.1, over=0.35)
    f.walls_rect(-6.51, -2.01, -11.83, -10.63, 8)  # projecting bay
    f.hip_roof(-6.51, -2.01, -11.83, -10.63, 8, 8.8, 0.36, over=0.15)
    f.rect([-6.51, -11.83], [-2.01, -11.83], 0.5, 2.7, 1.0, 7.4, mullions=2)
    f.walls_rect(8.48, 9.68, -4.36, 0.14, 8)  # projecting bay
    f.hip_roof(8.48, 9.68, -4.36, 0.14, 8, 8.8, 0.36, over=0.15)
    f.rect([9.68, -4.36], [9.68, 0.14], 0.5, 2.7, 1.0, 7.4, mullions=2)
    f.hip_roof(-0.3, 7.7, -12.83, -10.63, 3.6, 4.7, 0.66, over=0.25)  # porch roof
    f.column(0, -12.53, 0, 3.2, r=0.14)  # porch column
    f.column(3.7, -12.53, 0, 3.2, r=0.14)  # porch column
    f.column(7.4, -12.53, 0, 3.2, r=0.14)  # porch column
    f.walls_rect(-4.17, -2.77, -8.36, -6.76, 11.5, h0=9.6)  # dormer
    f.gable_roof(-4.17, -2.77, -8.36, -6.76, 11.5, 12.3, axis="y", over=0.15)
    f.rect([-4.17, -8.36], [-2.77, -8.36], 0.5, 0.8, 10.1, 11.3)
    f.walls_rect(3.8, 5.2, -8.36, -6.76, 11.5, h0=9.6)  # dormer
    f.gable_roof(3.8, 5.2, -8.36, -6.76, 11.5, 12.3, axis="y", over=0.15)
    f.rect([3.8, -8.36], [5.2, -8.36], 0.5, 0.8, 10.1, 11.3)
    f.chimney(2.91, 0.45, 8.5, 14.4, w=0.85)
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.1, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.3, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.7, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.9, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.1, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.3, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.5, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.7, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.9, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.1, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.3, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.5, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.7, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-7.45, -10.63], [8.48, -10.63], 0.9, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([8.48, -10.63], [8.48, 6.41], 0.12, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([8.48, -10.63], [8.48, 6.41], 0.38, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([8.48, -10.63], [8.48, 6.41], 0.62, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([8.48, -10.63], [8.48, 6.41], 0.88, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([8.48, -10.63], [8.48, 6.41], 0.12, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([8.48, -10.63], [8.48, 6.41], 0.38, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([8.48, -10.63], [8.48, 6.41], 0.62, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([8.48, -10.63], [8.48, 6.41], 0.88, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([8.48, -10.63], [8.48, 6.41], 0.12, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([8.48, -10.63], [8.48, 6.41], 0.38, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([8.48, -10.63], [8.48, 6.41], 0.62, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([8.48, -10.63], [8.48, 6.41], 0.88, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.12, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.38, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.62, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.88, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.12, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.38, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.62, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.88, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.12, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.38, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.62, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([8.48, 6.41], [-7.45, 6.41], 0.88, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.12, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.38, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.62, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.88, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.12, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.38, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.62, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.88, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.12, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.38, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.62, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-7.45, 6.41], [-7.45, -10.63], 0.88, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.door([-7.45, -10.63], [8.48, -10.63], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.45, -10.63], [8.48, -10.63], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.45, 8.48, -10.63, 6.41, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories; Overture h14.8 eave 10 ridge 13.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
