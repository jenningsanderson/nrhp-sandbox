#!/usr/bin/env python3
"""Dougherty, John and Kate, Farmstead (05001353), Duvall — individual manual sculpt.
Evidence read/seen: S7: folk gable-front-and-wing farmhouse, 1.5-story front-gabled main 23x30ft + 1-story side-gable wing 15x22ft, wood frame, wood shingle roof, concrete foundation 1910; Photo p1 viewed distant farmstead.
Footprint: Overture 2026-12-16.0 GERS 42e3132f-506b-4d07-a38f-e09a97778131, plan 16.0x13.5 m, fill 0.61, azimuth 69.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.6 m, total 7.6 m. 1.5 stories; Overture h3.8 low, eave 4.6 ridge 7.6.
Gaps: Barns/outbuildings excluded; match provisional."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'42e3132f-506b-4d07-a38f-e09a97778131','version':2,
  'outline':[[-121.9840161,47.7478613],[-121.9840211,47.7477828],[-121.9840089,47.7477824],[-121.9840096,47.7477702],[-121.9839736,47.7477692],[-121.9839741,47.7477623],[-121.9839252,47.7477608],[-121.9839241,47.7477789],[-121.9839134,47.7477786],[-121.9838351,47.7477763],[-121.9838347,47.7477824],[-121.9838341,47.7477917],[-121.9838303,47.7477916],[-121.9838274,47.7478368],[-121.9838313,47.7478369],[-121.9838304,47.7478505],[-121.983893,47.7478523],[-121.9839134,47.7478529],[-121.9839131,47.7478583],[-121.9840161,47.7478613]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '05001353', '42e3132f-506b-4d07-a38f-e09a97778131', 'Dougherty, John and Kate, Farmstead'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.45, 0.4, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.6, 7.6

def build():
    f = Frame(GERS, 69.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.79, 0.07, -3.36, 7.18, 4.6)  # wing 0
    f.gable_roof(-6.79, 0.07, -3.36, 7.18, 4.6, 7.6, axis="y", over=0.35)
    f.walls_rect(0.07, 5.69, -1.78, 5.6, 3.4)  # wing 1
    f.gable_roof(0.07, 5.69, -1.78, 5.6, 3.4, 5.8, axis="x", over=0.35)
    f.shed_roof(-6.8, 0.2, -5.16, -3.36, 2.5, 3, low_side="y0", over=0.25)  # porch roof
    f.column(-6.5, -4.86, 0, 2.6, r=0.14)  # porch column
    f.column(-4.37, -4.86, 0, 2.6, r=0.14)  # porch column
    f.column(-2.23, -4.86, 0, 2.6, r=0.14)  # porch column
    f.column(-0.1, -4.86, 0, 2.6, r=0.14)  # porch column
    f.chimney(-3.05, 4.02, 3.1, 8.2, w=0.85)
    f.rect([-6.79, -3.36], [5.69, -3.36], 0.12, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-6.79, -3.36], [5.69, -3.36], 0.88, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-6.79, -3.36], [5.69, -3.36], 0.12, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-6.79, -3.36], [5.69, -3.36], 0.38, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-6.79, -3.36], [5.69, -3.36], 0.62, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-6.79, -3.36], [5.69, -3.36], 0.88, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([5.69, -3.36], [5.69, 7.18], 0.17, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([5.69, -3.36], [5.69, 7.18], 0.5, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([5.69, -3.36], [5.69, 7.18], 0.83, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([5.69, -3.36], [5.69, 7.18], 0.17, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([5.69, -3.36], [5.69, 7.18], 0.5, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([5.69, -3.36], [5.69, 7.18], 0.83, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([5.69, 7.18], [-6.79, 7.18], 0.17, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([5.69, 7.18], [-6.79, 7.18], 0.5, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([5.69, 7.18], [-6.79, 7.18], 0.83, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([5.69, 7.18], [-6.79, 7.18], 0.17, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([5.69, 7.18], [-6.79, 7.18], 0.5, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([5.69, 7.18], [-6.79, 7.18], 0.83, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([-6.79, 7.18], [-6.79, -3.36], 0.17, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-6.79, 7.18], [-6.79, -3.36], 0.5, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-6.79, 7.18], [-6.79, -3.36], 0.83, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-6.79, 7.18], [-6.79, -3.36], 0.17, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-6.79, 7.18], [-6.79, -3.36], 0.5, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-6.79, 7.18], [-6.79, -3.36], 0.83, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.door([-6.79, -3.36], [5.69, -3.36], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.79, -3.36], [5.69, -3.36], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.79, 5.69, -3.36, 7.18, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h3.8 low, eave 4.6 ridge 7.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Barns/outbuildings excluded; match provisional.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
