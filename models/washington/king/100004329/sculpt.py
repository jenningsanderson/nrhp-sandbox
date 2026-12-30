#!/usr/bin/env python3
"""Matzen, George and Irene, House (100004329), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story Prairie School stucco house 3800sqft, detached carriage house excluded; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS f1ab752f-1b58-432b-890a-14414da3f56c, plan 20.4x12.1 m, fill 0.84, azimuth 177.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 8.5 m. 2 stories; Overture h6.3 eave 6.5 ridge 8.5.
Gaps: Text-only; Prairie hip/eaves inferred style."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f1ab752f-1b58-432b-890a-14414da3f56c','version':2,
  'outline':[[-122.3614912,47.6281095],[-122.3616291,47.6281084],[-122.3616286,47.6280792],[-122.3616408,47.6280791],[-122.3616398,47.6280139],[-122.3616303,47.628014],[-122.3616295,47.6279683],[-122.361612,47.6279684],[-122.3616113,47.6279259],[-122.3615077,47.6279267],[-122.3615084,47.6279682],[-122.361492,47.6279683],[-122.3614927,47.6280118],[-122.3614811,47.6280119],[-122.3614821,47.6280731],[-122.3614906,47.628073],[-122.3614912,47.6281095]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100004329', 'f1ab752f-1b58-432b-890a-14414da3f56c', 'Matzen, George and Irene, House'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 8.5

def build():
    f = Frame(GERS, 177.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.24, 9.46, -5.47, 5.59, 6.5)  # main mass 18.7x11.1 m
    f.hip_roof(-9.24, 9.46, -5.47, 5.59, 6.5, 8.5, 3.54, over=0.35)
    f.hip_roof(-5.39, 5.61, -8.07, -5.47, 3.6, 4.7, 0.78, over=0.25)  # porch roof
    f.column(-5.09, -7.77, 0, 3.2, r=0.14)  # porch column
    f.column(-1.62, -7.77, 0, 3.2, r=0.14)  # porch column
    f.column(1.84, -7.77, 0, 3.2, r=0.14)  # porch column
    f.column(5.31, -7.77, 0, 3.2, r=0.14)  # porch column
    f.chimney(4.78, 1.17, 5, 9.4, w=1.1)
    f.walls_rect(9.46, 10.56, -2.44, 2.56, 5.5)  # projecting bay
    f.hip_roof(9.46, 10.56, -2.44, 2.56, 5.5, 6.3, 0.33, over=0.15)
    f.rect([10.56, -2.44], [10.56, 2.56], 0.5, 3, 1.0, 4.9, mullions=2)
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.1, 1.5, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.3, 1.5, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.7, 1.5, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.9, 1.5, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.1, 1.5, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.3, 1.5, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.5, 1.5, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.7, 1.5, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.24, -5.47], [9.46, -5.47], 0.9, 1.5, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([9.46, -5.47], [9.46, 5.59], 0.17, 1.5, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([9.46, -5.47], [9.46, 5.59], 0.5, 1.5, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([9.46, -5.47], [9.46, 5.59], 0.83, 1.5, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([9.46, -5.47], [9.46, 5.59], 0.17, 1.5, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([9.46, -5.47], [9.46, 5.59], 0.5, 1.5, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([9.46, -5.47], [9.46, 5.59], 0.83, 1.5, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.12, 1.5, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.38, 1.5, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.62, 1.5, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.88, 1.5, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.12, 1.5, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.38, 1.5, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.62, 1.5, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([9.46, 5.59], [-9.24, 5.59], 0.88, 1.5, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-9.24, 5.59], [-9.24, -5.47], 0.17, 1.5, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-9.24, 5.59], [-9.24, -5.47], 0.5, 1.5, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-9.24, 5.59], [-9.24, -5.47], 0.83, 1.5, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-9.24, 5.59], [-9.24, -5.47], 0.17, 1.5, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-9.24, 5.59], [-9.24, -5.47], 0.5, 1.5, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-9.24, 5.59], [-9.24, -5.47], 0.83, 1.5, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-9.24, -5.47], [9.46, -5.47], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.24, -5.47], [9.46, -5.47], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.24, 9.46, -5.47, 5.59, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h6.3 eave 6.5 ridge 8.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; Prairie hip/eaves inferred style.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
