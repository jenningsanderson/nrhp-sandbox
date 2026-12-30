#!/usr/bin/env python3
"""Ferry, Pierre P., House (79002537), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2.5-story frame, rough sand stucco, half-timbering in gables, polygonal bays, recessed/covered porches heavy timber posts, wood shingle roof; Photo p1 viewed: turret-like bay, steep gables, porch.
Footprint: Overture 2026-12-16.0 GERS dee7f2d9-26aa-4e7e-b889-b1a33dbd6c79, plan 37.9x22.1 m, fill 0.6, azimuth 5.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 12 m. 2.5 stories; Overture h5.4 low, eave 8 ridge 12.
Gaps: Match provisional dist 87m, name matches; half-timber simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'dee7f2d9-26aa-4e7e-b889-b1a33dbd6c79','version':2,
  'outline':[[-122.3205203,47.6331948],[-122.3207225,47.6331928],[-122.3207218,47.6331617],[-122.3207459,47.6331614],[-122.3207435,47.6330503],[-122.320686,47.6330509],[-122.3206844,47.6329784],[-122.3206683,47.6329785],[-122.3206656,47.6328593],[-122.3204915,47.6328611],[-122.3204931,47.6329311],[-122.3206215,47.6329298],[-122.3206231,47.6330011],[-122.3205596,47.6330018],[-122.3205599,47.6330161],[-122.3204914,47.6330168],[-122.3204931,47.6330922],[-122.3204809,47.6331008],[-122.3204811,47.6331128],[-122.3204663,47.633113],[-122.320467,47.633149],[-122.3204946,47.6331487],[-122.3204951,47.6331738],[-122.3205199,47.6331736],[-122.3205203,47.6331948]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002537', 'dee7f2d9-26aa-4e7e-b889-b1a33dbd6c79', 'Ferry, Pierre P., House'
WALL, ROOF, ACCENT = (0.8, 0.72, 0.6, 1), (0.42, 0.38, 0.32, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 12

def build():
    f = Frame(GERS, 5.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.46, 10.92, -6.08, 11.01, 8)  # main mass 29.4x17.1 m
    f.hip_roof(-18.46, 10.92, -6.08, 11.01, 8, 12, 5.47, over=0.35)
    f.walls_rect(-0.42, 7.58, -6.08, 11.01, 8)  # cross-gable wing
    f.gable_roof(-0.42, 7.58, -6.08, 11.01, 8, 12.5, axis="y", over=0.3)
    f.walls_rect(-15.08, -10.08, -7.48, -6.08, 8)  # projecting bay
    f.hip_roof(-15.08, -10.08, -7.48, -6.08, 8, 8.8, 0.42, over=0.15)
    f.rect([-15.08, -7.48], [-10.08, -7.48], 0.5, 3, 1.0, 7.4, mullions=2)
    f.hip_roof(0.08, 7.08, -8.48, -6.08, 3.8, 4.9, 0.72, over=0.25)  # porch roof
    f.column(0.38, -8.18, 0, 3.4, r=0.14)  # porch column
    f.column(6.78, -8.18, 0, 3.4, r=0.14)  # porch column
    f.chimney(-6.71, 5.88, 6.5, 12.8, w=0.85)
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.1, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.3, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.7, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.9, 1.1, 0.95, 2.12, mullions=1)  # front floor 1
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.1, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.3, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.5, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.7, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.9, 1.1, 3.62, 4.78, mullions=1)  # front floor 2
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.1, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.3, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.5, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.7, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([-18.46, -6.08], [10.92, -6.08], 0.9, 1.1, 6.28, 7.45, mullions=1)  # front floor 3
    f.rect([10.92, -6.08], [10.92, 11.01], 0.12, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([10.92, -6.08], [10.92, 11.01], 0.38, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([10.92, -6.08], [10.92, 11.01], 0.62, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([10.92, -6.08], [10.92, 11.01], 0.88, 1.1, 0.95, 2.12, mullions=1)  # side floor 1
    f.rect([10.92, -6.08], [10.92, 11.01], 0.12, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([10.92, -6.08], [10.92, 11.01], 0.38, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([10.92, -6.08], [10.92, 11.01], 0.62, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([10.92, -6.08], [10.92, 11.01], 0.88, 1.1, 3.62, 4.78, mullions=1)  # side floor 2
    f.rect([10.92, -6.08], [10.92, 11.01], 0.12, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([10.92, -6.08], [10.92, 11.01], 0.38, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([10.92, -6.08], [10.92, 11.01], 0.62, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([10.92, -6.08], [10.92, 11.01], 0.88, 1.1, 6.28, 7.45, mullions=1)  # side floor 3
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.12, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.38, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.62, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.88, 1.1, 0.95, 2.12, mullions=1)  # back floor 1
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.12, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.38, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.62, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.88, 1.1, 3.62, 4.78, mullions=1)  # back floor 2
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.12, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.38, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.62, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([10.92, 11.01], [-18.46, 11.01], 0.88, 1.1, 6.28, 7.45, mullions=1)  # back floor 3
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.12, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.38, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.62, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.88, 1.1, 0.95, 2.12, mullions=1)  # other floor 1
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.12, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.38, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.62, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.88, 1.1, 3.62, 4.78, mullions=1)  # other floor 2
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.12, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.38, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.62, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.rect([-18.46, 11.01], [-18.46, -6.08], 0.88, 1.1, 6.28, 7.45, mullions=1)  # other floor 3
    f.door([-18.46, -6.08], [10.92, -6.08], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.46, -6.08], [10.92, -6.08], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.46, 10.92, -6.08, 11.01, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h5.4 low, eave 8 ridge 12.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional dist 87m, name matches; half-timber simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
