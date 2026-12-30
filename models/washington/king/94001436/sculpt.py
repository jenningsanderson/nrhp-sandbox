#!/usr/bin/env python3
"""Brandes House (94001436), Issaquah — individual manual sculpt.
Evidence read/seen: S7: 1-story horizontal house, flat steel roof wide cantilevered eaves, expanses of glass mitered corners, battered rose-beige cinder block; Photo p1 viewed: low flat-roof pavilion in trees, glass walls.
Footprint: Overture 2026-12-16.0 GERS 1a64ccd9-6672-450d-b902-56a03425e7ec, plan 20.0x16.0 m, fill 0.73, azimuth 178.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.4 m, total 3.8 m. 1 story; Overture h6.4 includes slope/trees, eave 3.4 from photo.
Gaps: Battered block walls modelled vertical; interior court not modelled."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1a64ccd9-6672-450d-b902-56a03425e7ec','version':2,
  'outline':[[-122.0552057,47.5774133],[-122.0552749,47.5774188],[-122.0553034,47.5772555],[-122.0551223,47.5772411],[-122.055097,47.5773863],[-122.0552089,47.5773951],[-122.0552057,47.5774133]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '94001436', '1a64ccd9-6672-450d-b902-56a03425e7ec', 'Brandes House'
WALL, ROOF, ACCENT = (0.8, 0.68, 0.6, 1), (0.45, 0.42, 0.38, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 3.4, 3.8

def build():
    f = Frame(GERS, 178.1)  # u along principal facade azimuth, v depth
    # main mass: 17.1 x 13.6 m, eave 3.4 m (1 stories)
    f.walls_rect(-6.13, 10.95, -6.79, 6.85, 3.4)
    f.flat_roof(-6.13, 10.95, -6.79, 6.85, 3.4)
    f.walls_rect(-6.13, 10.95, -6.79, 6.85, 3.9, mat="trim", h0=3.4)  # parapet
    # openings: front 7 bays, side 4 bays, 1 floors (bay rhythm from evidence/photo)
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.12, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.247, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.373, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.5, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.627, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.753, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([-6.13, -6.79], [10.95, -6.79], 0.88, 2.2, 0.5, 2.7, mullions=2)  # front
    f.rect([10.95, -6.79], [10.95, 6.85], 0.12, 2.2, 0.5, 2.7, mullions=2)  # side
    f.rect([10.95, -6.79], [10.95, 6.85], 0.373, 2.2, 0.5, 2.7, mullions=2)  # side
    f.rect([10.95, -6.79], [10.95, 6.85], 0.627, 2.2, 0.5, 2.7, mullions=2)  # side
    f.rect([10.95, -6.79], [10.95, 6.85], 0.88, 2.2, 0.5, 2.7, mullions=2)  # side
    f.rect([10.95, 6.85], [-6.13, 6.85], 0.12, 2.2, 0.5, 2.7, mullions=2)  # back
    f.rect([10.95, 6.85], [-6.13, 6.85], 0.373, 2.2, 0.5, 2.7, mullions=2)  # back
    f.rect([10.95, 6.85], [-6.13, 6.85], 0.627, 2.2, 0.5, 2.7, mullions=2)  # back
    f.rect([10.95, 6.85], [-6.13, 6.85], 0.88, 2.2, 0.5, 2.7, mullions=2)  # back
    f.rect([-6.13, 6.85], [-6.13, -6.79], 0.12, 2.2, 0.5, 2.7, mullions=2)  # other
    f.rect([-6.13, 6.85], [-6.13, -6.79], 0.373, 2.2, 0.5, 2.7, mullions=2)  # other
    f.rect([-6.13, 6.85], [-6.13, -6.79], 0.627, 2.2, 0.5, 2.7, mullions=2)  # other
    f.rect([-6.13, 6.85], [-6.13, -6.79], 0.88, 2.2, 0.5, 2.7, mullions=2)  # other
    # feature: clerestory [8, 5, 0.7] (evidence)
    f.walls_rect(-1.59, 6.41, -2.47, 2.53, 4.1, mat="accent", h0=3.4)  # clerestory/monitor glazing
    f.flat_roof(-1.59, 6.41, -2.47, 2.53, 4.1)
    f.walls_rect(-6.13, 10.95, -6.79, 6.85, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('ashlar')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story; Overture h6.4 includes slope/trees, eave 3.4 from photo.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Battered block walls modelled vertical; interior court not modelled.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
