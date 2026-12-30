#!/usr/bin/env python3
"""Dr. Trueblood House (82004222), Kirkland — individual manual sculpt.
Evidence read/seen: S7: 31x33ft, 2 full stories+attic, high offset gable wood shakes, wood frame, porch with separate roof; Photo p1 viewed: gabled house, bay window, porch behind fence/trees.
Footprint: Overture 2026-12-16.0 GERS 6fc2c7b0-bbc1-4658-b818-23b98f7a60fc, plan 17.4x12.3 m, fill 0.8, azimuth 5.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 9.7 m. 2+attic; Overture h9.7 adopted ridge, eave 6.5.
Gaps: Offset gable centred; unseen elevations inferred."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'6fc2c7b0-bbc1-4658-b818-23b98f7a60fc','version':1,
  'outline':[[-122.206665,47.6802574],[-122.2066596,47.6801057],[-122.2065213,47.680108],[-122.2065246,47.6802011],[-122.2065078,47.6802013],[-122.2065087,47.680229],[-122.2065256,47.6802287],[-122.2065262,47.6802457],[-122.2065793,47.6802448],[-122.2065798,47.6802588],[-122.206665,47.6802574]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004222', '6fc2c7b0-bbc1-4658-b818-23b98f7a60fc', 'Dr. Trueblood House'
WALL, ROOF, ACCENT = (0.72, 0.6, 0.46, 1), (0.42, 0.38, 0.32, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 9.7

def build():
    f = Frame(GERS, 5.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.01, 4.54, -3.3, 7.68, 6.5)  # main mass 15.5x11.0 m
    f.gable_roof(-11.01, 4.54, -3.3, 7.68, 6.5, 9.7, axis="x", over=0.35)
    f.hip_roof(-5.4, 3.6, -5.5, -3.3, 3.4, 4.5, 0.66, over=0.25)  # porch roof
    f.column(-5.1, -5.2, 0, 3, r=0.14)  # porch column
    f.column(-0.9, -5.2, 0, 3, r=0.14)  # porch column
    f.column(3.3, -5.2, 0, 3, r=0.14)  # porch column
    f.walls_rect(-9.96, -6.46, -4.3, -3.3, 5.8)  # projecting bay
    f.hip_roof(-9.96, -6.46, -4.3, -3.3, 5.8, 6.6, 0.3, over=0.15)
    f.rect([-9.96, -4.3], [-6.46, -4.3], 0.5, 2.1, 1.0, 5.2, mullions=2)
    f.chimney(-0.12, 3.84, 5, 10.4, w=0.85)
    f.walls_rect(-3.93, -2.53, -2.12, -0.52, 8, h0=6.1)  # dormer
    f.gable_roof(-3.93, -2.53, -2.12, -0.52, 8, 8.8, axis="y", over=0.15)
    f.rect([-3.93, -2.12], [-2.53, -2.12], 0.5, 0.8, 6.6, 7.8)
    f.rect([-11.01, -3.3], [4.54, -3.3], 0.12, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.01, -3.3], [4.54, -3.3], 0.88, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.01, -3.3], [4.54, -3.3], 0.12, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.01, -3.3], [4.54, -3.3], 0.38, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.01, -3.3], [4.54, -3.3], 0.62, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.01, -3.3], [4.54, -3.3], 0.88, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([4.54, -3.3], [4.54, 7.68], 0.12, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([4.54, -3.3], [4.54, 7.68], 0.38, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([4.54, -3.3], [4.54, 7.68], 0.62, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([4.54, -3.3], [4.54, 7.68], 0.88, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([4.54, -3.3], [4.54, 7.68], 0.12, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([4.54, -3.3], [4.54, 7.68], 0.38, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([4.54, -3.3], [4.54, 7.68], 0.62, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([4.54, -3.3], [4.54, 7.68], 0.88, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([4.54, 7.68], [-11.01, 7.68], 0.17, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([4.54, 7.68], [-11.01, 7.68], 0.5, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([4.54, 7.68], [-11.01, 7.68], 0.83, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([4.54, 7.68], [-11.01, 7.68], 0.17, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([4.54, 7.68], [-11.01, 7.68], 0.5, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([4.54, 7.68], [-11.01, 7.68], 0.83, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.12, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.38, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.62, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.88, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.12, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.38, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.62, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-11.01, 7.68], [-11.01, -3.3], 0.88, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-11.01, -3.3], [4.54, -3.3], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.01, -3.3], [4.54, -3.3], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.01, 4.54, -3.3, 7.68, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2+attic; Overture h9.7 adopted ridge, eave 6.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Offset gable centred; unseen elevations inferred.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
