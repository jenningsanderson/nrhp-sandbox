#!/usr/bin/env python3
"""Daughters of the American Revolution-Rainier Chapter House (100003525), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story Colonial Revival rectangular chapter house, weatherboard, hip asphalt roof, full-height portico ~8ft deep with wood columns, 6 gable dormers, corbelled eaves; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 185260f6-370f-430b-9bd3-a945e0455bf9, plan 28.5x19.1 m, fill 0.74, azimuth 81.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 11 m. 2 stories; Overture h13.0 includes roof, eave 7.5 ridge 11.
Gaps: Text-only; dormers front only in model."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'185260f6-370f-430b-9bd3-a945e0455bf9','version':1,
  'outline':[[-122.3222026,47.6252467],[-122.3218813,47.6252442],[-122.3218797,47.6253387],[-122.3218537,47.6253385],[-122.3218526,47.6254015],[-122.3219775,47.6254025],[-122.3219778,47.625385],[-122.3222002,47.6253868],[-122.3222026,47.6252467]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100003525', '185260f6-370f-430b-9bd3-a945e0455bf9', 'Daughters of the American Revolution-Rainier Chapter House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.38, 0.36, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 11

def build():
    f = Frame(GERS, 81.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.22, 8.28, -10.53, 5.89, 7.5)  # main mass 24.5x16.4 m
    f.hip_roof(-16.22, 8.28, -10.53, 5.89, 7.5, 11, 5.25, over=0.35)
    f.gable_roof(-11.97, 4.03, -13.13, -10.53, 7.5, 8.9, axis="y", over=0.25)  # porch roof
    f.column(-11.67, -12.83, 0, 7.1, r=0.14)  # porch column
    f.column(-8.59, -12.83, 0, 7.1, r=0.14)  # porch column
    f.column(-5.51, -12.83, 0, 7.1, r=0.14)  # porch column
    f.column(-2.43, -12.83, 0, 7.1, r=0.14)  # porch column
    f.column(0.65, -12.83, 0, 7.1, r=0.14)  # porch column
    f.column(3.73, -12.83, 0, 7.1, r=0.14)  # porch column
    f.walls_rect(-12.84, -11.44, -8.37, -6.77, 9, h0=7.1)  # dormer
    f.gable_roof(-12.84, -11.44, -8.37, -6.77, 9, 9.8, axis="y", over=0.15)
    f.rect([-12.84, -8.37], [-11.44, -8.37], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(-4.67, -3.27, -8.37, -6.77, 9, h0=7.1)  # dormer
    f.gable_roof(-4.67, -3.27, -8.37, -6.77, 9, 9.8, axis="y", over=0.15)
    f.rect([-4.67, -8.37], [-3.27, -8.37], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(3.49, 4.89, -8.37, -6.77, 9, h0=7.1)  # dormer
    f.gable_roof(3.49, 4.89, -8.37, -6.77, 9, 9.8, axis="y", over=0.15)
    f.rect([3.49, -8.37], [4.89, -8.37], 0.5, 0.8, 7.6, 8.8)
    f.chimney(-11.32, 0.96, 6, 12, w=0.85)
    f.chimney(3.38, 0.96, 6, 12, w=0.85)
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.1, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.3, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.7, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.9, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.1, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.3, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.5, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.7, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-16.22, -10.53], [8.28, -10.53], 0.9, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([8.28, -10.53], [8.28, 5.89], 0.12, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([8.28, -10.53], [8.28, 5.89], 0.38, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([8.28, -10.53], [8.28, 5.89], 0.62, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([8.28, -10.53], [8.28, 5.89], 0.88, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([8.28, -10.53], [8.28, 5.89], 0.12, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([8.28, -10.53], [8.28, 5.89], 0.38, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([8.28, -10.53], [8.28, 5.89], 0.62, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([8.28, -10.53], [8.28, 5.89], 0.88, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.12, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.38, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.62, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.88, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.12, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.38, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.62, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([8.28, 5.89], [-16.22, 5.89], 0.88, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.12, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.38, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.62, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.88, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.12, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.38, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.62, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-16.22, 5.89], [-16.22, -10.53], 0.88, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.door([-16.22, -10.53], [8.28, -10.53], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.22, -10.53], [8.28, -10.53], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.22, 8.28, -10.53, 5.89, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h13.0 includes roof, eave 7.5 ridge 11.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; dormers front only in model.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
