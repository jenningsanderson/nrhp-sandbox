#!/usr/bin/env python3
"""Showboat Theatre (86000970), Seattle — individual manual sculpt.
Evidence read/seen: S7: frame Mississippi showboat theatre on concrete pilings Lake Union, main section 1 story 95ft x24.5ft; Photo p1 viewed tall stage house + long hull decks. Footprint Magnuson campus wrong, plan centred anchor.
Footprint: Overture 2026-12-16.0 GERS 3f983036-8fed-49b0-a208-1849e919b4f7, plan 309.4x161.5 m, fill 0.46, azimuth 111.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 12 m, total 15 m. Stage house tall; eave 12 total 15 hull 4.
Gaps: Footprint wrong fit low; decks/railings simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '86000970', '3f983036-8fed-49b0-a208-1849e919b4f7', 'Showboat Theatre'
WALL, ROOF, ACCENT = (0.82, 0.78, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 12, 15

def build():
    f = Frame(GERS, 111.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-14.5, 14.5, -3.75, 3.75, 12)  # main mass 29.0x7.5 m
    f.flat_roof(-14.5, 14.5, -3.75, 3.75, 12.12)
    f.walls_rect(-16.02, -6.02, -5, 5, 16)  # tower
    f.flat_roof(-16.02, -6.02, -5, 5, 16.12)
    f.box("roof", -6.1, 11.9, -6.75, -3.75, 4.5, 4.75)  # canopy/marquee
    f.box("roof", -6.1, 11.9, -6.75, -3.75, 8.5, 8.75)  # canopy/marquee
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.06, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.17, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.28, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.39, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.5, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.61, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.72, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.83, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.94, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.06, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.17, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.28, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.39, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.5, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.61, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.72, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.83, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-14.5, -3.75], [14.5, -3.75], 0.94, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([14.5, -3.75], [14.5, 3.75], 0.25, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([14.5, -3.75], [14.5, 3.75], 0.75, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([14.5, -3.75], [14.5, 3.75], 0.25, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([14.5, -3.75], [14.5, 3.75], 0.75, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.06, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.19, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.31, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.44, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.56, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.69, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.81, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.94, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.06, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.19, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.31, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.44, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.56, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.69, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.81, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([14.5, 3.75], [-14.5, 3.75], 0.94, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([-14.5, 3.75], [-14.5, -3.75], 0.25, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-14.5, 3.75], [-14.5, -3.75], 0.75, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-14.5, 3.75], [-14.5, -3.75], 0.25, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-14.5, 3.75], [-14.5, -3.75], 0.75, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.door([-14.5, -3.75], [14.5, -3.75], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-14.5, -3.75], [14.5, -3.75], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-14.5, 14.5, -3.75, 3.75, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -14.5, 14.5, -3.75, -3.45, 12, 15)  # parapet front
    f.box("wall", -14.5, 14.5, 3.45, 3.75, 12, 15)  # parapet back
    f.box("wall", -14.5, -14.2, -3.75, 3.75, 12, 15)  # parapet side
    f.box("wall", 14.2, 14.5, -3.75, 3.75, 12, 15)  # parapet side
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
             "heightNote": 'Stage house tall; eave 12 total 15 hull 4.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint wrong fit low; decks/railings simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
