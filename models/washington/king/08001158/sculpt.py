#!/usr/bin/env python3
"""Nuclear Reactor Building (08001158), Seattle — individual manual sculpt.
Evidence read/seen: S7: Modern Movement concrete/glass reactor building, haunch beams articulated structure; Photo p1 viewed low glass/concrete pavilion. Footprint is Mary Gates Hall campus, reactor centred anchor.
Footprint: Overture 2026-12-16.0 GERS b4b4e935-78d6-4c06-87c1-cab080d945d9, plan 96.5x67.5 m, fill 0.7, azimuth 164.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 11 m. 2 stories glass eave 9 total 11; Overture h13.6 campus.
Gaps: Footprint campus fit low; reactor core simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '08001158', 'b4b4e935-78d6-4c06-87c1-cab080d945d9', 'Nuclear Reactor Building'
WALL, ROOF, ACCENT = (0.72, 0.7, 0.66, 1), (0.34, 0.31, 0.28, 1), (0.3, 0.45, 0.55, 1)
EAVE, TOTAL = 9, 11

def build():
    f = Frame(GERS, 164.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-21, 21, -15, 15, 9)  # main mass 42.0x30.0 m
    f.flat_roof(-21, 21, -15, 15, 9.12)
    f.walls_rect(-12.6, 12.6, -7.5, 7.5, 11.5, mat="accent", h0=9)  # clerestory/glass band
    f.flat_roof(-12.6, 12.6, -7.5, 7.5, 11.62)
    f.cylinder(14.7, 9, 0, 20, 2.2, seg=14)  # stack/silo
    f.rect([-21, -15], [21, -15], 0.05, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.15, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.35, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.45, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.55, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.65, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.85, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.95, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -15], [21, -15], 0.05, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.15, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.25, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.35, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.45, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.55, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.65, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.75, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.85, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-21, -15], [21, -15], 0.95, 2.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([21, -15], [21, 15], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -15], [21, 15], 0.07, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, -15], [21, 15], 0.21, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, -15], [21, 15], 0.36, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, -15], [21, 15], 0.5, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, -15], [21, 15], 0.64, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, -15], [21, 15], 0.79, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, -15], [21, 15], 0.93, 2.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([21, 15], [-21, 15], 0.06, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.17, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.28, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.39, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.5, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.61, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.72, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.83, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.94, 2.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([21, 15], [-21, 15], 0.06, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.17, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.28, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.39, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.5, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.61, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.72, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.83, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([21, 15], [-21, 15], 0.94, 2.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([-21, 15], [-21, -15], 0.07, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.21, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.36, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.5, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.64, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.79, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.93, 2.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-21, 15], [-21, -15], 0.07, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-21, 15], [-21, -15], 0.21, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-21, 15], [-21, -15], 0.36, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-21, 15], [-21, -15], 0.5, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-21, 15], [-21, -15], 0.64, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-21, 15], [-21, -15], 0.79, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-21, 15], [-21, -15], 0.93, 2.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.door([-21, -15], [21, -15], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-21, -15], [21, -15], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-21, 21, -15, 15, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories glass eave 9 total 11; Overture h13.6 campus.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint campus fit low; reactor core simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
