#!/usr/bin/env python3
"""Fremont Building (92001587), Seattle — individual manual sculpt.
Evidence read/seen: S7: wood-frame commercial, rusticated concrete, brick/concrete foundation, flat tar roof; Photo p1 viewed: 2-story curved-corner storefront block, regular upper windows.
Footprint: Overture 2026-12-16.0 GERS 291335b9-17ec-4fea-8225-f6d301782b05, plan 46.2x32.0 m, fill 0.55, azimuth 133.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 9.5 m. 2 stories; Overture h18.9 high, eave 8.5 total 9.5.
Gaps: Curved corner squared."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'291335b9-17ec-4fea-8225-f6d301782b05','version':1,
  'outline':[[-122.3499763,47.6500944],[-122.349986,47.6502101],[-122.3499884,47.650229],[-122.3499946,47.6502475],[-122.3500043,47.6502653],[-122.3500174,47.6502821],[-122.3500337,47.6502975],[-122.3502218,47.6504322],[-122.3502875,47.6504792],[-122.3503201,47.6503829],[-122.3503296,47.6503573],[-122.3503522,47.6503568],[-122.3504172,47.6501646],[-122.3502595,47.6501395],[-122.3499763,47.6500944]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '92001587', '291335b9-17ec-4fea-8225-f6d301782b05', 'Fremont Building'
WALL, ROOF, ACCENT = (0.76, 0.68, 0.56, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 9.5

def build():
    f = Frame(GERS, 133.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.2, 18.03, -18.67, 5.04, 8.5)  # main mass 34.2x23.7 m
    f.flat_roof(-16.2, 18.03, -18.67, 5.04, 8.62)
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.05, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.15, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.25, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.35, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.45, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.55, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.65, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.75, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.85, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.95, 2.46, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.05, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.15, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.25, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.35, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.45, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.55, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.65, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.75, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.85, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.2, -18.67], [18.03, -18.67], 0.95, 1.6, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([18.03, -18.67], [18.03, 5.04], 0.08, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([18.03, -18.67], [18.03, 5.04], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([18.03, -18.67], [18.03, 5.04], 0.42, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([18.03, -18.67], [18.03, 5.04], 0.58, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([18.03, -18.67], [18.03, 5.04], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([18.03, -18.67], [18.03, 5.04], 0.92, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([18.03, -18.67], [18.03, 5.04], 0.08, 1.6, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.03, -18.67], [18.03, 5.04], 0.25, 1.6, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.03, -18.67], [18.03, 5.04], 0.42, 1.6, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.03, -18.67], [18.03, 5.04], 0.58, 1.6, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.03, -18.67], [18.03, 5.04], 0.75, 1.6, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.03, -18.67], [18.03, 5.04], 0.92, 1.6, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.06, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.17, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.28, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.39, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.5, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.61, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.72, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.83, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.94, 1.6, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.06, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.17, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.28, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.39, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.5, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.61, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.72, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.83, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.03, 5.04], [-16.2, 5.04], 0.94, 1.6, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.08, 1.6, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.25, 1.6, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.42, 1.6, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.58, 1.6, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.75, 1.6, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.92, 1.6, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.08, 1.6, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.25, 1.6, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.42, 1.6, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.58, 1.6, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.75, 1.6, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.2, 5.04], [-16.2, -18.67], 0.92, 1.6, 5.2, 7.95, mullions=1)  # other floor 2
    f.door([-16.2, -18.67], [18.03, -18.67], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.2, -18.67], [18.03, -18.67], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.2, 18.03, -18.67, 5.04, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-16.38, 18.21, -18.85, 5.22, 8.5, mat="trim", h0=8)  # cornice band
    f.box("wall", -16.2, 18.03, -18.67, -18.37, 8.5, 9.5)  # parapet front
    f.box("wall", -16.2, 18.03, 4.74, 5.04, 8.5, 9.5)  # parapet back
    f.box("wall", -16.2, -15.9, -18.67, 5.04, 8.5, 9.5)  # parapet side
    f.box("wall", 17.73, 18.03, -18.67, 5.04, 8.5, 9.5)  # parapet side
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
             "heightNote": '2 stories; Overture h18.9 high, eave 8.5 total 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Curved corner squared.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
