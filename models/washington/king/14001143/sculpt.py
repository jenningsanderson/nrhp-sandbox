#!/usr/bin/env python3
"""Si View Park (14001143), North Bend — individual manual sculpt.
Evidence read/seen: S7: WPA Rustic fieldhouse cross plan tall 1.5-story front gable core 1-story gable side additions, fieldstone lower tapered, half-log upper; Photos not digitized — text-only. Provisional.
Footprint: Overture 2026-12-16.0 GERS 94e75893-0337-421c-b933-06e0388075fa, plan 27.6x22.2 m, fill 0.51, azimuth 57.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5 m, total 8.5 m. 1.5 stories eave 5 ridge 8.5.
Gaps: Text-only; provisional."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'94e75893-0337-421c-b933-06e0388075fa','version':2,
  'outline':[[-121.7838598,47.4887042],[-121.783997,47.4887163],[-121.7840184,47.4886058],[-121.7837547,47.4885825],[-121.7837215,47.4887535],[-121.7838481,47.4887647],[-121.7838598,47.4887042]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '14001143', '94e75893-0337-421c-b933-06e0388075fa', 'Si View Park'
WALL, ROOF, ACCENT = (0.58, 0.48, 0.38, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 5, 8.5

def build():
    f = Frame(GERS, 57.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.56, 9.16, -11.16, 4.73, 5)  # wing 0
    f.gable_roof(-10.56, 9.16, -11.16, 4.73, 5, 8.5, axis="x", over=0.35)
    f.walls_rect(-10.56, -4.25, -7.98, 1.55, 4)  # wing 1
    f.gable_roof(-10.56, -4.25, -7.98, 1.55, 4, 6.5, axis="x", over=0.35)
    f.walls_rect(2.85, 9.16, -7.98, 1.55, 4)  # wing 2
    f.gable_roof(2.85, 9.16, -7.98, 1.55, 4, 6.5, axis="x", over=0.35)
    f.walls_rect(-3.2, 1.8, -11.76, -8.66, 5)  # front gable projection
    f.gable_roof(-3.2, 1.8, -11.76, -8.66, 5, 9, axis="y", over=0.3)
    f.chimney(2.26, -0.04, 3.5, 9.5, w=1.1)
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.07, 1.6, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.21, 1.6, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.36, 1.6, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.64, 1.6, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.79, 1.6, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.93, 1.6, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.07, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.21, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.36, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.5, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.64, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.79, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.56, -11.16], [9.16, -11.16], 0.93, 1.6, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([9.16, -11.16], [9.16, 4.73], 0.1, 1.6, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([9.16, -11.16], [9.16, 4.73], 0.3, 1.6, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([9.16, -11.16], [9.16, 4.73], 0.5, 1.6, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([9.16, -11.16], [9.16, 4.73], 0.7, 1.6, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([9.16, -11.16], [9.16, 4.73], 0.9, 1.6, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([9.16, -11.16], [9.16, 4.73], 0.1, 1.6, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([9.16, -11.16], [9.16, 4.73], 0.3, 1.6, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([9.16, -11.16], [9.16, 4.73], 0.5, 1.6, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([9.16, -11.16], [9.16, 4.73], 0.7, 1.6, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([9.16, -11.16], [9.16, 4.73], 0.9, 1.6, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.08, 1.6, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.25, 1.6, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.42, 1.6, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.58, 1.6, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.75, 1.6, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.92, 1.6, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.08, 1.6, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.25, 1.6, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.42, 1.6, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.58, 1.6, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.75, 1.6, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([9.16, 4.73], [-10.56, 4.73], 0.92, 1.6, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.1, 1.6, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.3, 1.6, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.5, 1.6, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.7, 1.6, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.9, 1.6, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.1, 1.6, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.3, 1.6, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.5, 1.6, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.7, 1.6, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-10.56, 4.73], [-10.56, -11.16], 0.9, 1.6, 3.2, 4.45, mullions=1)  # other floor 2
    f.door([-10.56, -11.16], [9.16, -11.16], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.56, -11.16], [9.16, -11.16], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.56, 9.16, -11.16, 4.73, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories eave 5 ridge 8.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; provisional.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
