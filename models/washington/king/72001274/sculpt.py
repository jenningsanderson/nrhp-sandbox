#!/usr/bin/env python3
"""Leary, Eliza Ferry, House (72001274), Seattle — individual manual sculpt.
Evidence read/seen: S7: heavy stone masonry, half-timbered stucco many-gabled wings varying heights, bay windows, exterior porch; Photo p1 viewed Tudor stone/stucco mansion.
Footprint: Overture 2026-12-16.0 GERS 523bd1f6-5693-40f7-ad5b-05e95fa907d2, plan 50.9x25.7 m, fill 0.57, azimuth 66.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 12.5 m. 2-3 stories; Overture h7.3 low eave 8.5 ridge 12.5.
Gaps: Wings simplified; footprint includes diocese complex."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'523bd1f6-5693-40f7-ad5b-05e95fa907d2','version':3,
  'outline':[[-122.3202343,47.6334128],[-122.3202137,47.6334128],[-122.3202126,47.6335345],[-122.3201907,47.6335344],[-122.3201899,47.6336309],[-122.3202941,47.6336314],[-122.3202946,47.6335808],[-122.3202948,47.6335556],[-122.3203442,47.6335558],[-122.3203443,47.6335466],[-122.3204321,47.6335469],[-122.3204323,47.6335267],[-122.3204729,47.6335269],[-122.3204727,47.6335488],[-122.3204955,47.6335489],[-122.3204957,47.6335262],[-122.3205011,47.6335262],[-122.3205153,47.6335169],[-122.3205154,47.6335076],[-122.3205752,47.6335079],[-122.3205753,47.6335004],[-122.3206693,47.6335008],[-122.3206693,47.633493],[-122.3206945,47.6334931],[-122.320695,47.6334344],[-122.3207643,47.6334347],[-122.3207649,47.6333731],[-122.3206527,47.6333727],[-122.3206528,47.6333546],[-122.3205704,47.6333543],[-122.3205705,47.6333486],[-122.3204495,47.6333482],[-122.3204494,47.6333669],[-122.3204016,47.6333667],[-122.3203564,47.6333665],[-122.3203561,47.6333961],[-122.3202345,47.6333956],[-122.3202343,47.6334128]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '72001274', '523bd1f6-5693-40f7-ad5b-05e95fa907d2', 'Leary, Eliza Ferry, House'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.58, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 12.5

def build():
    f = Frame(GERS, 66.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-19.18, 19.24, -11.63, 7.78, 8.5)  # main mass 38.4x19.4 m
    f.gable_roof(-19.18, 19.24, -11.63, 7.78, 8.5, 12.5, axis="x", over=0.35)
    f.walls_rect(-16, -7, -11.63, 7.78, 8.5)  # cross-gable wing
    f.gable_roof(-16, -7, -11.63, 7.78, 8.5, 13, axis="y", over=0.3)
    f.walls_rect(7.06, 16.06, -11.63, 7.78, 8.5)  # cross-gable wing
    f.gable_roof(7.06, 16.06, -11.63, 7.78, 8.5, 12.5, axis="y", over=0.3)
    f.walls_rect(-2.47, 2.53, -12.93, -11.63, 7)  # projecting bay
    f.hip_roof(-2.47, 2.53, -12.93, -11.63, 7, 7.8, 0.39, over=0.15)
    f.rect([-2.47, -12.93], [2.53, -12.93], 0.5, 3, 1.0, 6.4, mullions=2)
    f.chimney(-3.81, 1.95, 7, 13.6, w=1.1)
    f.gable_roof(9.48, 17.48, -14.03, -11.63, 3.8, 5.2, axis="y", over=0.25)  # porch roof
    f.column(9.78, -13.73, 0, 3.4, r=0.14)  # porch column
    f.column(13.48, -13.73, 0, 3.4, r=0.14)  # porch column
    f.column(17.18, -13.73, 0, 3.4, r=0.14)  # porch column
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.06, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.17, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.28, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.39, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.61, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.72, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.83, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.94, 1.1, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.06, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.17, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.28, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.39, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.5, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.61, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.72, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.83, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.94, 1.1, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.06, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.17, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.28, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.39, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.5, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.61, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.72, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.83, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-19.18, -11.63], [19.24, -11.63], 0.94, 1.1, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([19.24, -11.63], [19.24, 7.78], 0.12, 1.1, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.24, -11.63], [19.24, 7.78], 0.38, 1.1, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.24, -11.63], [19.24, 7.78], 0.62, 1.1, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.24, -11.63], [19.24, 7.78], 0.88, 1.1, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.24, -11.63], [19.24, 7.78], 0.12, 1.1, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.24, -11.63], [19.24, 7.78], 0.38, 1.1, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.24, -11.63], [19.24, 7.78], 0.62, 1.1, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.24, -11.63], [19.24, 7.78], 0.88, 1.1, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.24, -11.63], [19.24, 7.78], 0.12, 1.1, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.24, -11.63], [19.24, 7.78], 0.38, 1.1, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.24, -11.63], [19.24, 7.78], 0.62, 1.1, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.24, -11.63], [19.24, 7.78], 0.88, 1.1, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.06, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.19, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.31, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.44, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.56, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.69, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.81, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.94, 1.1, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.06, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.19, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.31, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.44, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.56, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.69, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.81, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.94, 1.1, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.06, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.19, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.31, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.44, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.56, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.69, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.81, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.24, 7.78], [-19.18, 7.78], 0.94, 1.1, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.12, 1.1, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.38, 1.1, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.62, 1.1, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.88, 1.1, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.12, 1.1, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.38, 1.1, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.62, 1.1, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.88, 1.1, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.12, 1.1, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.38, 1.1, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.62, 1.1, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-19.18, 7.78], [-19.18, -11.63], 0.88, 1.1, 6.62, 7.95, mullions=1)  # other floor 3
    f.door([-19.18, -11.63], [19.24, -11.63], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-19.18, -11.63], [19.24, -11.63], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-19.18, 19.24, -11.63, 7.78, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2-3 stories; Overture h7.3 low eave 8.5 ridge 12.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Wings simplified; footprint includes diocese complex.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
