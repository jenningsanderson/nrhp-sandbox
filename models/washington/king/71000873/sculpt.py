#!/usr/bin/env python3
"""Butterworth Building (71000873), Seattle — individual manual sculpt.
Evidence read/seen: S7 (OCR poor): brick, ~2 stories front/4 at alley, 1905 mortuary; Photo viewed: 4-story brick commercial block, arched ground openings, regular upper bays, flat parapet (centre building).
Footprint: Overture 2026-12-16.0 GERS 65eeb771-b2f1-41b9-91eb-57745a9a1f80, plan 33.0x9.2 m, fill 0.99, azimuth 41.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 15.5 m, total 16.2 m. Overture h20.5/floors5 vs photo 4 stories: eave 15.5 compromise, flagged.
Gaps: S7 OCR degraded; bay count from photo; rear stable level not modelled."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'65eeb771-b2f1-41b9-91eb-57745a9a1f80','version':1,
  'outline':[[-122.3421657,47.6106506],[-122.3422575,47.6107045],[-122.3423277,47.6106501],[-122.3424834,47.6105295],[-122.3425463,47.6104808],[-122.3424544,47.6104269],[-122.3421657,47.6106506]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '71000873', '65eeb771-b2f1-41b9-91eb-57745a9a1f80', 'Butterworth Building'
WALL, ROOF, ACCENT = (0.5, 0.26, 0.2, 1), (0.3, 0.28, 0.26, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 15.5, 16.2

def build():
    f = Frame(GERS, 41.4)  # u along principal facade azimuth, v depth
    # main mass: 33.0 x 9.2 m, eave 15.5 m (4 stories)
    f.walls_rect(-16.33, 16.64, -6.12, 3.08, 15.5)
    f.flat_roof(-16.33, 16.64, -6.12, 3.08, 15.5)
    f.walls_rect(-16.33, 16.64, -6.12, 3.08, 16.0, mat="trim", h0=15.5)  # parapet
    # openings: front 5 bays, side 2 bays, 4 floors (bay rhythm from evidence/photo)
    f.rect([-16.33, -6.12], [16.64, -6.12], 0.12, 1.3, 0.35, 4.2, mullions=2)  # front storefront
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.12, 1.3, 4.83, 6.83)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.12, 1.3, 8.71, 10.71)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.12, 1.3, 12.59, 14.59)  # front
    f.rect([-16.33, -6.12], [16.64, -6.12], 0.31, 1.3, 0.35, 4.2, mullions=2)  # front storefront
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.31, 1.3, 4.83, 6.83)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.31, 1.3, 8.71, 10.71)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.31, 1.3, 12.59, 14.59)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.5, 1.3, 4.83, 6.83)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.5, 1.3, 8.71, 10.71)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.5, 1.3, 12.59, 14.59)  # front
    f.rect([-16.33, -6.12], [16.64, -6.12], 0.69, 1.3, 0.35, 4.2, mullions=2)  # front storefront
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.69, 1.3, 4.83, 6.83)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.69, 1.3, 8.71, 10.71)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.69, 1.3, 12.59, 14.59)  # front
    f.rect([-16.33, -6.12], [16.64, -6.12], 0.88, 1.3, 0.35, 4.2, mullions=2)  # front storefront
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.88, 1.3, 4.83, 6.83)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.88, 1.3, 8.71, 10.71)  # front
    f.arch([-16.33, -6.12], [16.64, -6.12], 0.88, 1.3, 12.59, 14.59)  # front
    f.rect([16.64, -6.12], [16.64, 3.08], 0.12, 1.3, 0.35, 4.2, mullions=2)  # side storefront
    f.arch([16.64, -6.12], [16.64, 3.08], 0.12, 1.3, 4.83, 6.83)  # side
    f.arch([16.64, -6.12], [16.64, 3.08], 0.12, 1.3, 8.71, 10.71)  # side
    f.arch([16.64, -6.12], [16.64, 3.08], 0.12, 1.3, 12.59, 14.59)  # side
    f.rect([16.64, -6.12], [16.64, 3.08], 0.88, 1.3, 0.35, 4.2, mullions=2)  # side storefront
    f.arch([16.64, -6.12], [16.64, 3.08], 0.88, 1.3, 4.83, 6.83)  # side
    f.arch([16.64, -6.12], [16.64, 3.08], 0.88, 1.3, 8.71, 10.71)  # side
    f.arch([16.64, -6.12], [16.64, 3.08], 0.88, 1.3, 12.59, 14.59)  # side
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.12, 1.3, 0.95, 2.95)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.12, 1.3, 4.83, 6.83)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.12, 1.3, 8.71, 10.71)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.12, 1.3, 12.59, 14.59)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.88, 1.3, 0.95, 2.95)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.88, 1.3, 4.83, 6.83)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.88, 1.3, 8.71, 10.71)  # back
    f.arch([16.64, 3.08], [-16.33, 3.08], 0.88, 1.3, 12.59, 14.59)  # back
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.12, 1.3, 0.95, 2.95)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.12, 1.3, 4.83, 6.83)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.12, 1.3, 8.71, 10.71)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.12, 1.3, 12.59, 14.59)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.88, 1.3, 0.95, 2.95)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.88, 1.3, 4.83, 6.83)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.88, 1.3, 8.71, 10.71)  # other
    f.arch([-16.33, 3.08], [-16.33, -6.12], 0.88, 1.3, 12.59, 14.59)  # other
    f.door([-16.33, -6.12], [16.64, -6.12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.33, -6.12], [16.64, -6.12], 0.5, w=2.3, top=0.5, n=3)
    # feature: sign_band [13.8] (evidence)
    f.strip([-16.33, -6.12], [16.64, -6.12], 13.8, 14.6, "accent", 0.12)  # sign band (lettering not modelled)
    f.walls_rect(-16.33, 16.64, -6.12, 3.08, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.strip([-16.33, -6.12], [16.64, -6.12], 14.95, 15.45, "trim", 0.16)  # cornice front
    f.strip([16.64, -6.12], [16.64, 3.08], 14.95, 15.45, "trim", 0.16)  # cornice side
    f.strip([16.64, 3.08], [-16.33, 3.08], 14.95, 15.45, "trim", 0.16)
    f.strip([-16.33, 3.08], [-16.33, -6.12], 14.95, 15.45, "trim", 0.16)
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
             "heightNote": 'Overture h20.5/floors5 vs photo 4 stories: eave 15.5 compromise, flagged.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'S7 OCR degraded; bay count from photo; rear stable level not modelled.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
