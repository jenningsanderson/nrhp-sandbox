#!/usr/bin/env python3
"""Hill, Samuel, House (76001887), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story reinforced concrete house+high basement, square 50x50ft, classical gate posts/wall; Photo p1 viewed: concrete palazzo, flat roof balustrade, regular windows, entry porch.
Footprint: Overture 2026-12-16.0 GERS eb45257a-cda2-4f08-a8cc-a23b7e034ca2, plan 24.3x22.2 m, fill 0.56, azimuth 69.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 11.5 m. 2+basement; Overture h11.0 eave 10 total 11.5.
Gaps: Gate/driveway excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'eb45257a-cda2-4f08-a8cc-a23b7e034ca2','version':2,
  'outline':[[-122.3216669,47.630583],[-122.321409,47.6305803],[-122.3214056,47.6307351],[-122.3216309,47.6307374],[-122.3216334,47.630628],[-122.3216658,47.6306283],[-122.3216669,47.630583]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '76001887', 'eb45257a-cda2-4f08-a8cc-a23b7e034ca2', 'Hill, Samuel, House'
WALL, ROOF, ACCENT = (0.72, 0.68, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 11.5

def build():
    f = Frame(GERS, 69.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-4.92, 10.28, -7.85, 7.35, 10)  # main mass 15.2x15.2 m
    f.flat_roof(-4.92, 10.28, -7.85, 7.35, 10.12)
    f.shed_roof(-1.32, 6.68, -10.35, -7.85, 4, 4.5, low_side="y0", over=0.25)  # porch roof
    f.column(-1.02, -10.05, 0, 4.1, r=0.14)  # porch column
    f.column(1.44, -10.05, 0, 4.1, r=0.14)  # porch column
    f.column(3.91, -10.05, 0, 4.1, r=0.14)  # porch column
    f.column(6.38, -10.05, 0, 4.1, r=0.14)  # porch column
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.1, 1.4, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.3, 1.4, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.7, 1.4, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.9, 1.4, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.1, 1.4, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.3, 1.4, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.5, 1.4, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.7, 1.4, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.9, 1.4, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.1, 1.4, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.3, 1.4, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.5, 1.4, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.7, 1.4, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-4.92, -7.85], [10.28, -7.85], 0.9, 1.4, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([10.28, -7.85], [10.28, 7.35], 0.1, 1.4, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([10.28, -7.85], [10.28, 7.35], 0.3, 1.4, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([10.28, -7.85], [10.28, 7.35], 0.5, 1.4, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([10.28, -7.85], [10.28, 7.35], 0.7, 1.4, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([10.28, -7.85], [10.28, 7.35], 0.9, 1.4, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([10.28, -7.85], [10.28, 7.35], 0.1, 1.4, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([10.28, -7.85], [10.28, 7.35], 0.3, 1.4, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([10.28, -7.85], [10.28, 7.35], 0.5, 1.4, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([10.28, -7.85], [10.28, 7.35], 0.7, 1.4, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([10.28, -7.85], [10.28, 7.35], 0.9, 1.4, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([10.28, -7.85], [10.28, 7.35], 0.1, 1.4, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([10.28, -7.85], [10.28, 7.35], 0.3, 1.4, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([10.28, -7.85], [10.28, 7.35], 0.5, 1.4, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([10.28, -7.85], [10.28, 7.35], 0.7, 1.4, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([10.28, -7.85], [10.28, 7.35], 0.9, 1.4, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.12, 1.4, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.38, 1.4, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.62, 1.4, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.88, 1.4, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.12, 1.4, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.38, 1.4, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.62, 1.4, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.88, 1.4, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.12, 1.4, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.38, 1.4, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.62, 1.4, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([10.28, 7.35], [-4.92, 7.35], 0.88, 1.4, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.1, 1.4, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.3, 1.4, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.5, 1.4, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.7, 1.4, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.9, 1.4, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.1, 1.4, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.3, 1.4, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.5, 1.4, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.7, 1.4, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.9, 1.4, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.1, 1.4, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.3, 1.4, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.5, 1.4, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.7, 1.4, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-4.92, 7.35], [-4.92, -7.85], 0.9, 1.4, 7.62, 9.45, mullions=1)  # other floor 3
    f.door([-4.92, -7.85], [10.28, -7.85], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-4.92, -7.85], [10.28, -7.85], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-4.92, 10.28, -7.85, 7.35, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-5.1, 10.46, -8.03, 7.53, 10, mat="trim", h0=9.4)  # cornice band
    f.box("wall", -4.92, 10.28, -7.85, -7.55, 10, 11.5)  # parapet front
    f.box("wall", -4.92, 10.28, 7.05, 7.35, 10, 11.5)  # parapet back
    f.box("wall", -4.92, -4.62, -7.85, 7.35, 10, 11.5)  # parapet side
    f.box("wall", 9.98, 10.28, -7.85, 7.35, 10, 11.5)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('concrete')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2+basement; Overture h11.0 eave 10 total 11.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Gate/driveway excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
