#!/usr/bin/env python3
"""Washington Hall (10001018), Seattle — individual manual sculpt.
Evidence read/seen: S7: Mission/Spanish Colonial Revival brick meeting hall concrete foundation; Photos not digitized — text-only. Footprint juvenile detention campus wrong, hall centred anchor.
Footprint: Overture 2026-12-16.0 GERS 8a2131c5-8fb9-4a6f-bc3e-454ae96d4f3a, plan 176.9x103.3 m, fill 0.63, azimuth 103.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 15 m. 2-3 story hall eave 11 ridge 15.
Gaps: Text-only; footprint wrong fit low."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'8a2131c5-8fb9-4a6f-bc3e-454ae96d4f3a','version':2,
  'outline':[[-122.3166007,47.6045698],[-122.3150845,47.6045729],[-122.3150839,47.6044506],[-122.3143964,47.6044521],[-122.3143994,47.6050648],[-122.3150742,47.6050633],[-122.3150753,47.6052845],[-122.3154995,47.6052836],[-122.3156274,47.6052833],[-122.315627,47.6052064],[-122.3162341,47.605205],[-122.3162334,47.6050688],[-122.316603,47.605068],[-122.3166007,47.6045698]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '10001018', '8a2131c5-8fb9-4a6f-bc3e-454ae96d4f3a', 'Washington Hall'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.62, 0.36, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 15

def build():
    f = Frame(GERS, 103.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-18, 18, -12, 12, 11)  # main mass 36.0x24.0 m
    f.hip_roof(-18, 18, -12, 12, 11, 15, 7.68, over=0.35)
    f.gable_roof(-7, 7, -15.6, -12, 8, 9.4, axis="y", over=0.25)  # porch roof
    f.column(-6.7, -15.3, 0, 7.6, r=0.14)  # porch column
    f.column(-3.35, -15.3, 0, 7.6, r=0.14)  # porch column
    f.column(0, -15.3, 0, 7.6, r=0.14)  # porch column
    f.column(3.35, -15.3, 0, 7.6, r=0.14)  # porch column
    f.column(6.7, -15.3, 0, 7.6, r=0.14)  # porch column
    f.walls_rect(-18.12, -12.12, -10.2, -4.2, 14)  # tower
    f.hip_roof(-18.12, -12.12, -10.2, -4.2, 14, 18, 2.9, over=0.3)
    f.walls_rect(12.12, 18.12, -10.2, -4.2, 14)  # tower
    f.hip_roof(12.12, 18.12, -10.2, -4.2, 14, 18, 2.9, over=0.3)
    f.arch([-18, -12], [18, -12], 0.06, 1.6, 0.95, 3.12)  # front floor 1
    f.arch([-18, -12], [18, -12], 0.19, 1.6, 0.95, 3.12)  # front floor 1
    f.arch([-18, -12], [18, -12], 0.31, 1.6, 0.95, 3.12)  # front floor 1
    f.arch([-18, -12], [18, -12], 0.69, 1.6, 0.95, 3.12)  # front floor 1
    f.arch([-18, -12], [18, -12], 0.81, 1.6, 0.95, 3.12)  # front floor 1
    f.arch([-18, -12], [18, -12], 0.94, 1.6, 0.95, 3.12)  # front floor 1
    f.arch([-18, -12], [18, -12], 0.06, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.19, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.31, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.44, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.56, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.69, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.81, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.94, 1.6, 4.62, 6.78)  # front floor 2
    f.arch([-18, -12], [18, -12], 0.06, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.19, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.31, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.44, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.56, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.69, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.81, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([-18, -12], [18, -12], 0.94, 1.6, 8.28, 10.45)  # front floor 3
    f.arch([18, -12], [18, 12], 0.1, 1.6, 0.95, 3.12)  # side floor 1
    f.arch([18, -12], [18, 12], 0.3, 1.6, 0.95, 3.12)  # side floor 1
    f.arch([18, -12], [18, 12], 0.5, 1.6, 0.95, 3.12)  # side floor 1
    f.arch([18, -12], [18, 12], 0.7, 1.6, 0.95, 3.12)  # side floor 1
    f.arch([18, -12], [18, 12], 0.9, 1.6, 0.95, 3.12)  # side floor 1
    f.arch([18, -12], [18, 12], 0.1, 1.6, 4.62, 6.78)  # side floor 2
    f.arch([18, -12], [18, 12], 0.3, 1.6, 4.62, 6.78)  # side floor 2
    f.arch([18, -12], [18, 12], 0.5, 1.6, 4.62, 6.78)  # side floor 2
    f.arch([18, -12], [18, 12], 0.7, 1.6, 4.62, 6.78)  # side floor 2
    f.arch([18, -12], [18, 12], 0.9, 1.6, 4.62, 6.78)  # side floor 2
    f.arch([18, -12], [18, 12], 0.1, 1.6, 8.28, 10.45)  # side floor 3
    f.arch([18, -12], [18, 12], 0.3, 1.6, 8.28, 10.45)  # side floor 3
    f.arch([18, -12], [18, 12], 0.5, 1.6, 8.28, 10.45)  # side floor 3
    f.arch([18, -12], [18, 12], 0.7, 1.6, 8.28, 10.45)  # side floor 3
    f.arch([18, -12], [18, 12], 0.9, 1.6, 8.28, 10.45)  # side floor 3
    f.arch([18, 12], [-18, 12], 0.07, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.21, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.36, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.5, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.64, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.79, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.93, 1.6, 0.95, 3.12)  # back floor 1
    f.arch([18, 12], [-18, 12], 0.07, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.21, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.36, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.5, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.64, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.79, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.93, 1.6, 4.62, 6.78)  # back floor 2
    f.arch([18, 12], [-18, 12], 0.07, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([18, 12], [-18, 12], 0.21, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([18, 12], [-18, 12], 0.36, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([18, 12], [-18, 12], 0.5, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([18, 12], [-18, 12], 0.64, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([18, 12], [-18, 12], 0.79, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([18, 12], [-18, 12], 0.93, 1.6, 8.28, 10.45)  # back floor 3
    f.arch([-18, 12], [-18, -12], 0.1, 1.6, 0.95, 3.12)  # other floor 1
    f.arch([-18, 12], [-18, -12], 0.3, 1.6, 0.95, 3.12)  # other floor 1
    f.arch([-18, 12], [-18, -12], 0.5, 1.6, 0.95, 3.12)  # other floor 1
    f.arch([-18, 12], [-18, -12], 0.7, 1.6, 0.95, 3.12)  # other floor 1
    f.arch([-18, 12], [-18, -12], 0.9, 1.6, 0.95, 3.12)  # other floor 1
    f.arch([-18, 12], [-18, -12], 0.1, 1.6, 4.62, 6.78)  # other floor 2
    f.arch([-18, 12], [-18, -12], 0.3, 1.6, 4.62, 6.78)  # other floor 2
    f.arch([-18, 12], [-18, -12], 0.5, 1.6, 4.62, 6.78)  # other floor 2
    f.arch([-18, 12], [-18, -12], 0.7, 1.6, 4.62, 6.78)  # other floor 2
    f.arch([-18, 12], [-18, -12], 0.9, 1.6, 4.62, 6.78)  # other floor 2
    f.arch([-18, 12], [-18, -12], 0.1, 1.6, 8.28, 10.45)  # other floor 3
    f.arch([-18, 12], [-18, -12], 0.3, 1.6, 8.28, 10.45)  # other floor 3
    f.arch([-18, 12], [-18, -12], 0.5, 1.6, 8.28, 10.45)  # other floor 3
    f.arch([-18, 12], [-18, -12], 0.7, 1.6, 8.28, 10.45)  # other floor 3
    f.arch([-18, 12], [-18, -12], 0.9, 1.6, 8.28, 10.45)  # other floor 3
    f.door([-18, -12], [18, -12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18, -12], [18, -12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18, 18, -12, 12, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2-3 story hall eave 11 ridge 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint wrong fit low.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
