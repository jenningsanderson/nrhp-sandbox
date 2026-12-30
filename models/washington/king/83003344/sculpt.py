#!/usr/bin/env python3
"""Queen Anne Club (83003344), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story mill construction red pressed brick 110x72ft, lateral gable roof round gable windows, cast-stone pilasters/entablature/columns pediment; Photo p1 viewed long brick club.
Footprint: Overture 2026-12-16.0 GERS 33eb1589-fbd4-4810-8c53-f237046725e5, plan 42.1x34.6 m, fill 0.6, azimuth 30.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 12.5 m. 2 tall stories; Overture h8.1 eave 9 ridge 12.5.
Gaps: Match provisional low score name gym."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'33eb1589-fbd4-4810-8c53-f237046725e5','version':2,
  'outline':[[-122.3566955,47.6333834],[-122.3567805,47.6333841],[-122.3567842,47.6331695],[-122.3568182,47.6331698],[-122.3568191,47.6331159],[-122.3567369,47.6331152],[-122.3567372,47.6330984],[-122.3564973,47.6330965],[-122.3564944,47.6332644],[-122.3563932,47.6332636],[-122.3563911,47.6333862],[-122.3564949,47.633387],[-122.3564942,47.6334262],[-122.3566947,47.6334278],[-122.3566955,47.6333834]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003344', '33eb1589-fbd4-4810-8c53-f237046725e5', 'Queen Anne Club'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 12.5

def build():
    f = Frame(GERS, 30.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.93, 16.57, -11.79, 10.21, 9)  # main mass 33.5x22.0 m
    f.gable_roof(-16.93, 16.57, -11.79, 10.21, 9, 12.5, axis="x", over=0.35)
    f.gable_roof(-6.18, 5.82, -14.79, -11.79, 7, 8.4, axis="y", over=0.25)  # porch roof
    f.column(-5.88, -14.49, 0, 6.6, r=0.14)  # porch column
    f.column(-2.08, -14.49, 0, 6.6, r=0.14)  # porch column
    f.column(1.72, -14.49, 0, 6.6, r=0.14)  # porch column
    f.column(5.52, -14.49, 0, 6.6, r=0.14)  # porch column
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.05, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.15, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.25, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.35, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.65, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.75, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.85, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.95, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.05, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.15, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.25, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.35, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.45, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.55, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.65, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.75, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.85, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-16.93, -11.79], [16.57, -11.79], 0.95, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([16.57, -11.79], [16.57, 10.21], 0.08, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([16.57, -11.79], [16.57, 10.21], 0.25, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([16.57, -11.79], [16.57, 10.21], 0.42, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([16.57, -11.79], [16.57, 10.21], 0.58, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([16.57, -11.79], [16.57, 10.21], 0.75, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([16.57, -11.79], [16.57, 10.21], 0.92, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([16.57, -11.79], [16.57, 10.21], 0.08, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.57, -11.79], [16.57, 10.21], 0.25, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.57, -11.79], [16.57, 10.21], 0.42, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.57, -11.79], [16.57, 10.21], 0.58, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.57, -11.79], [16.57, 10.21], 0.75, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.57, -11.79], [16.57, 10.21], 0.92, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.06, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.17, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.28, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.39, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.5, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.61, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.72, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.83, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.94, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.06, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.17, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.28, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.39, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.5, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.61, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.72, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.83, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.57, 10.21], [-16.93, 10.21], 0.94, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.08, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.25, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.42, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.58, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.75, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.92, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.08, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.25, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.42, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.58, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.75, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-16.93, 10.21], [-16.93, -11.79], 0.92, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.door([-16.93, -11.79], [16.57, -11.79], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.93, -11.79], [16.57, -11.79], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.93, 16.57, -11.79, 10.21, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 tall stories; Overture h8.1 eave 9 ridge 12.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional low score name gym.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
