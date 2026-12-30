#!/usr/bin/env python3
"""Pickering Farm (83003343), Issaquah — individual manual sculpt.
Evidence read/seen: S7: Pickering Farm barns: original gable barn c1890, 1906 cow barn low gable, wood shingles, cupola cross-gable round-arch louvered openings; Photo p1 distant farm. Footprint is Costco office, barn centred anchor.
Footprint: Overture 2026-12-16.0 GERS 058353ff-4601-4b90-a7a0-af5d62f04697, plan 129.4x97.1 m, fill 0.46, azimuth 169.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6 m, total 10 m. Barn eave 6 ridge 10 cupola 12.
Gaps: Footprint wrong fit low; farmhouse/other barns excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003343', '058353ff-4601-4b90-a7a0-af5d62f04697', 'Pickering Farm'
WALL, ROOF, ACCENT = (0.62, 0.4, 0.32, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6, 10

def build():
    f = Frame(GERS, 169.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-15, 15, -8, 8, 6)  # main mass 30.0x16.0 m
    f.gable_roof(-15, 15, -8, 8, 6, 10, axis="x", over=0.35)
    f.walls_rect(-1.1, 1.1, -1.1, 1.1, 7.38, h0=6)  # cupola
    f.hip_roof(-1.1, 1.1, -1.1, 1.1, 7.38, 8.5, 0.9, over=0.2)
    f.rect([-15, -8], [15, -8], 0.08, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-15, -8], [15, -8], 0.25, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-15, -8], [15, -8], 0.42, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-15, -8], [15, -8], 0.58, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-15, -8], [15, -8], 0.75, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-15, -8], [15, -8], 0.92, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([15, -8], [15, 8], 0.17, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15, -8], [15, 8], 0.5, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15, -8], [15, 8], 0.83, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15, 8], [-15, 8], 0.1, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15, 8], [-15, 8], 0.3, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15, 8], [-15, 8], 0.5, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15, 8], [-15, 8], 0.7, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15, 8], [-15, 8], 0.9, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([-15, 8], [-15, -8], 0.17, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-15, 8], [-15, -8], 0.5, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-15, 8], [-15, -8], 0.83, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.door([-15, -8], [15, -8], 0.5, w=5, h0=0.0, h1=5, double=False)
    f.steps([-15, -8], [15, -8], 0.5, w=6, top=0.5, n=3)
    f.walls_rect(-15, 15, -8, 8, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Barn eave 6 ridge 10 cupola 12.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint wrong fit low; farmhouse/other barns excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
