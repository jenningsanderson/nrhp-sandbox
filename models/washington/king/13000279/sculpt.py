#!/usr/bin/env python3
"""Chiarelli, James and Pat, House (13000279), Seattle — individual manual sculpt.
Evidence read/seen: S7: single-story shed-roof L-shaped house, concrete-block foundation, horizontal board cladding, large rectangular windows, wide overhanging eaves, brick chimney/fireplace wall west, carport. Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 851d7983-b71b-4752-b8ab-7b1a45fca7b8, plan 8.7x7.9 m, fill 0.99, azimuth 89.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.6 m, total 4.6 m. 1 story shed roof; Overture h5.3 to high side.
Gaps: Photos not digitized; L-plan/carport simplified to footprint rectangle; cantilever not modelled."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'851d7983-b71b-4752-b8ab-7b1a45fca7b8','version':2,
  'outline':[[-122.3198198,47.7029867],[-122.319936,47.7029868],[-122.3199362,47.7029154],[-122.31982,47.7029153],[-122.3198198,47.7029867]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000279', '851d7983-b71b-4752-b8ab-7b1a45fca7b8', 'Chiarelli, James and Pat, House'
WALL, ROOF, ACCENT = (0.35, 0.3, 0.26, 1), (0.3, 0.28, 0.26, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 3.6, 4.6

def build():
    f = Frame(GERS, 89.9)  # u along principal facade azimuth, v depth
    # main mass: 8.7 x 7.9 m, eave 3.6 m (1 stories)
    f.walls_rect(-4.37, 4.37, -3.96, 3.96, 3.6)
    f.shed_roof(-4.37, 4.37, -3.96, 3.96, 3.6, 4.6, low_side="x1")
    # openings: front 3 bays, side 2 bays, 1 floors (bay rhythm from evidence/photo)
    f.rect([-4.37, -3.96], [4.37, -3.96], 0.12, 1.9, 0.7, 2.5, mullions=2)  # front
    f.rect([-4.37, -3.96], [4.37, -3.96], 0.88, 1.9, 0.7, 2.5, mullions=2)  # front
    f.rect([4.37, -3.96], [4.37, 3.96], 0.12, 1.9, 0.7, 2.5, mullions=2)  # side
    f.rect([4.37, -3.96], [4.37, 3.96], 0.88, 1.9, 0.7, 2.5, mullions=2)  # side
    f.rect([4.37, 3.96], [-4.37, 3.96], 0.12, 1.9, 0.7, 2.5, mullions=2)  # back
    f.rect([4.37, 3.96], [-4.37, 3.96], 0.88, 1.9, 0.7, 2.5, mullions=2)  # back
    f.rect([-4.37, 3.96], [-4.37, -3.96], 0.12, 1.9, 0.7, 2.5, mullions=2)  # other
    f.rect([-4.37, 3.96], [-4.37, -3.96], 0.88, 1.9, 0.7, 2.5, mullions=2)  # other
    f.door([-4.37, -3.96], [4.37, -3.96], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-4.37, -3.96], [4.37, -3.96], 0.5, w=2.3, top=0.5, n=3)
    # feature: chimney [-3.6, 0, 5.2] (evidence)
    f.chimney(-3.6, 0.0, 2.6, 5.2, w=0.85)
    f.walls_rect(-4.37, 4.37, -3.96, 3.96, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('clapboard')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story shed roof; Overture h5.3 to high side.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Photos not digitized; L-plan/carport simplified to footprint rectangle; cantilever not modelled.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
