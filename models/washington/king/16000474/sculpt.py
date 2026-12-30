#!/usr/bin/env python3
"""Seattle Art Museum (16000474), Seattle — individual manual sculpt.
Evidence read/seen: S7: Art Moderne concrete/sandstone museum, single-story front west facade terrace; Photos NOT digitized — text-only. Footprint named Seattle Asian Art Museum.
Footprint: Overture 2026-12-16.0 GERS 0314651a-00a5-4c2b-9a36-e89558dc66ac, plan 77.3x49.9 m, fill 0.65, azimuth 150.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 10 m. 1-2 stories; Overture h8.5 eave 8 total 10.
Gaps: Text-only; wings/terrace simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '16000474', '0314651a-00a5-4c2b-9a36-e89558dc66ac', 'Seattle Art Museum'
WALL, ROOF, ACCENT = (0.82, 0.74, 0.62, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 10

def build():
    f = Frame(GERS, 150.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-29.51, 32.82, -9.09, 31.14, 8)  # main mass 62.3x40.2 m
    f.flat_roof(-29.51, 32.82, -9.09, 31.14, 8.12)
    f.shed_roof(-6.34, 9.66, -13.09, -9.09, 6.5, 7, low_side="y0", over=0.25)  # porch roof
    f.column(-6.04, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(-2.96, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(0.12, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(3.2, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(6.28, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(9.36, -12.79, 0, 6.6, r=0.14)  # porch column
    f.walls_rect(-20.16, 23.47, -7.08, -4.26, 7.5, mat="accent", h0=4)  # clerestory/glass band
    f.flat_roof(-20.16, 23.47, -7.08, -4.26, 7.62)
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.04, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.11, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.18, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.25, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.32, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.39, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.61, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.68, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.75, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.82, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.89, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.96, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.04, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.11, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.18, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.25, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.32, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.39, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.46, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.54, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.61, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.68, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.75, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.82, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.89, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.96, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.06, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.19, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.31, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.44, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.56, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.69, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.81, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.94, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.06, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.19, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.31, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.44, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.56, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.69, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.81, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.94, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.04, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.12, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.19, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.27, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.35, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.42, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.5, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.58, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.65, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.73, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.81, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.88, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.96, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.04, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.12, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.19, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.27, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.35, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.42, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.5, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.58, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.65, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.73, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.81, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.88, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.96, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.06, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.19, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.31, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.44, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.56, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.69, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.81, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.94, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.06, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.19, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.31, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.44, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.56, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.69, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.81, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.94, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.door([-29.51, -9.09], [32.82, -9.09], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-29.51, -9.09], [32.82, -9.09], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-29.51, 32.82, -9.09, 31.14, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -29.51, 32.82, -9.09, -8.79, 8, 10)  # parapet front
    f.box("wall", -29.51, 32.82, 30.84, 31.14, 8, 10)  # parapet back
    f.box("wall", -29.51, -29.21, -9.09, 31.14, 8, 10)  # parapet side
    f.box("wall", 32.52, 32.82, -9.09, 31.14, 8, 10)  # parapet side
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
             "heightNote": '1-2 stories; Overture h8.5 eave 8 total 10.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; wings/terrace simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
