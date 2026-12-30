#!/usr/bin/env python3
"""Magnolia Public Library (15000453), Seattle — individual manual sculpt.
Evidence read/seen: S7: Modern Movement single-story wood-clad library, abundant windows/clerestories, brick paving/serpentine walls; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS f719a866-f676-4ed3-867e-7cba22716c74, plan 38.6x33.6 m, fill 0.63, azimuth 176.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5 m, total 6.3 m. 1 story; Overture h6.3 eave 5 total 6.3.
Gaps: Text-only; clerestory band approx."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f719a866-f676-4ed3-867e-7cba22716c74','version':2,
  'outline':[[-122.4014379,47.6451517],[-122.4012323,47.6451492],[-122.401223,47.6454893],[-122.4014122,47.6454916],[-122.4014132,47.6454552],[-122.4014635,47.6454558],[-122.4014641,47.6454334],[-122.4014875,47.6454337],[-122.4014888,47.6453845],[-122.4015606,47.6453854],[-122.4015602,47.645402],[-122.4015901,47.6454024],[-122.4016532,47.6454031],[-122.4016558,47.6453068],[-122.4015663,47.6453057],[-122.4015609,47.6453175],[-122.4015491,47.6453173],[-122.4014902,47.6453166],[-122.4014932,47.6452062],[-122.4014691,47.6452059],[-122.4014706,47.6451521],[-122.4014379,47.6451517]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '15000453', 'f719a866-f676-4ed3-867e-7cba22716c74', 'Magnolia Public Library'
WALL, ROOF, ACCENT = (0.7, 0.58, 0.44, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 5, 6.3

def build():
    f = Frame(GERS, 176.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.29, 18.31, -9.34, 17.3, 5)  # main mass 30.6x26.6 m
    f.flat_roof(-12.29, 18.31, -9.34, 17.3, 5.12)
    f.walls_rect(-7.7, 13.72, -9.34, -6.68, 5, mat="accent", h0=3.8)  # clerestory/glass band
    f.flat_roof(-7.7, 13.72, -9.34, -6.68, 5.12)
    f.box("roof", -2.99, 9.01, -12.34, -9.34, 4.2, 4.45)  # canopy/marquee
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.06, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.17, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.28, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.39, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.61, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.72, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.83, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([-12.29, -9.34], [18.31, -9.34], 0.94, 2.2, 0.95, 4.45, mullions=1)  # front floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.07, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.21, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.36, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.5, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.64, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.79, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, -9.34], [18.31, 17.3], 0.93, 2.2, 0.95, 4.45, mullions=1)  # side floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.06, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.19, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.31, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.44, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.56, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.69, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.81, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([18.31, 17.3], [-12.29, 17.3], 0.94, 2.2, 0.95, 4.45, mullions=1)  # back floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.07, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.21, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.36, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.5, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.64, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.79, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.rect([-12.29, 17.3], [-12.29, -9.34], 0.93, 2.2, 0.95, 4.45, mullions=1)  # other floor 1
    f.door([-12.29, -9.34], [18.31, -9.34], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.29, -9.34], [18.31, -9.34], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.29, 18.31, -9.34, 17.3, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h6.3 eave 5 total 6.3.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; clerestory band approx.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
