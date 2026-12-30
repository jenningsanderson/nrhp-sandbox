#!/usr/bin/env python3
"""Sanders, Erick Gustave, Mansion (86003163), Kent — individual manual sculpt.
Evidence read/seen: S7: massive 2-story frame, pyramidal hip roof cross gables each corner, gable dormers, wide overhang eaves; Photo p1 viewed gabled mansion porch. Provisional name matches.
Footprint: Overture 2026-12-16.0 GERS 652e31c6-bba6-4bac-be43-49cd94c2b628, plan 26.0x26.9 m, fill 0.56, azimuth 119.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 12 m. 2 stories; Overture h7.1 low eave 8 ridge 12.
Gaps: Twelve gables simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'652e31c6-bba6-4bac-be43-49cd94c2b628','version':2,
  'outline':[[-122.2649234,47.3550912],[-122.2649196,47.3549381],[-122.2646513,47.3549412],[-122.2646529,47.3550054],[-122.264649,47.3550055],[-122.264657,47.3551176],[-122.2648891,47.3551149],[-122.2648886,47.3550952],[-122.2648938,47.3550951],[-122.2648937,47.3550915],[-122.2649234,47.3550912]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '86003163', '652e31c6-bba6-4bac-be43-49cd94c2b628', 'Sanders, Erick Gustave, Mansion'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 12

def build():
    f = Frame(GERS, 119.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.98, 12.47, -11.69, 8.48, 8)  # main mass 19.4x20.2 m
    f.hip_roof(-6.98, 12.47, -11.69, 8.48, 8, 12, 6.22, over=0.35)
    f.walls_rect(-8.06, -0.06, -11.69, 8.48, 8)  # cross-gable wing
    f.gable_roof(-8.06, -0.06, -11.69, 8.48, 8, 12.5, axis="y", over=0.3)
    f.walls_rect(5.55, 13.55, -11.69, 8.48, 8)  # cross-gable wing
    f.gable_roof(5.55, 13.55, -11.69, 8.48, 8, 12.5, axis="y", over=0.3)
    f.gable_roof(-2.26, 7.74, -14.69, -11.69, 4, 5.4, axis="y", over=0.25)  # porch roof
    f.column(-1.96, -14.39, 0, 3.6, r=0.14)  # porch column
    f.column(1.18, -14.39, 0, 3.6, r=0.14)  # porch column
    f.column(4.31, -14.39, 0, 3.6, r=0.14)  # porch column
    f.column(7.44, -14.39, 0, 3.6, r=0.14)  # porch column
    f.walls_rect(-4.44, -3.04, -8.86, -7.26, 9.5, h0=7.6)  # dormer
    f.gable_roof(-4.44, -3.04, -8.86, -7.26, 9.5, 10.3, axis="y", over=0.15)
    f.rect([-4.44, -8.86], [-3.04, -8.86], 0.5, 0.8, 8.1, 9.3)
    f.walls_rect(2.04, 3.44, -8.86, -7.26, 9.5, h0=7.6)  # dormer
    f.gable_roof(2.04, 3.44, -8.86, -7.26, 9.5, 10.3, axis="y", over=0.15)
    f.rect([2.04, -8.86], [3.44, -8.86], 0.5, 0.8, 8.1, 9.3)
    f.walls_rect(8.53, 9.93, -8.86, -7.26, 9.5, h0=7.6)  # dormer
    f.gable_roof(8.53, 9.93, -8.86, -7.26, 9.5, 10.3, axis="y", over=0.15)
    f.rect([8.53, -8.86], [9.93, -8.86], 0.5, 0.8, 8.1, 9.3)
    f.chimney(2.74, 2.43, 6.5, 13, w=0.85)
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.1, 1.1, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.3, 1.1, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.7, 1.1, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.9, 1.1, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.1, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.3, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.5, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.7, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-6.98, -11.69], [12.47, -11.69], 0.9, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([12.47, -11.69], [12.47, 8.48], 0.1, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([12.47, -11.69], [12.47, 8.48], 0.3, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([12.47, -11.69], [12.47, 8.48], 0.5, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([12.47, -11.69], [12.47, 8.48], 0.7, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([12.47, -11.69], [12.47, 8.48], 0.9, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([12.47, -11.69], [12.47, 8.48], 0.1, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.47, -11.69], [12.47, 8.48], 0.3, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.47, -11.69], [12.47, 8.48], 0.5, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.47, -11.69], [12.47, 8.48], 0.7, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.47, -11.69], [12.47, 8.48], 0.9, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.12, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.38, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.62, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.88, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.12, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.38, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.62, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.47, 8.48], [-6.98, 8.48], 0.88, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.1, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.3, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.5, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.7, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.9, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.1, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.3, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.5, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.7, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-6.98, 8.48], [-6.98, -11.69], 0.9, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.door([-6.98, -11.69], [12.47, -11.69], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.98, -11.69], [12.47, -11.69], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.98, 12.47, -11.69, 8.48, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h7.1 low eave 8 ridge 12.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Twelve gables simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
