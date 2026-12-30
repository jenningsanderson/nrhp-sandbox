#!/usr/bin/env python3
"""Deception Pass State Park-Cornet Bay Incinerator — manual bespoke sculpt, island County WA.
S7 text-only: granite stone incinerator, concrete foundation/cap, fire-brick gothic firebox, chimney north end larger than box, cast iron doors, stone retaining wall/truck flat. Structure.
Footprint (Overture 2026-12-16.0, GERS 692161fd-3c10-46a5-b5d4-bf59b69b99dc): 9.0x5.2 m in frame az 90,
area 354 m2, fill 0.8; sculpt origin = footprint vertex-mean
anchor [-122.6457427, 48.3940858]. Front = s edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'692161fd-3c10-46a5-b5d4-bf59b69b99dc','version':3,
  'outline':[[-122.6455772,48.3941434],[-122.6458826,48.3941681],[-122.6459082,48.3940281],[-122.6456028,48.3940035],[-122.6455772,48.3941434]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100004771'; GERS = '692161fd-3c10-46a5-b5d4-bf59b69b99dc'; NAME = 'Deception Pass State Park-Cornet Bay Incinerator'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -4.5, 4.5, -2.6, 2.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 2.6)
    f.flat_roof(-4.5, 4.5, -2.6, 2.6, 2.6)
    # openings: front 1 bays x 1 floor(s), sides 1 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.5]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.5]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.78, 2.13, mullions=2)
    f.box("wall", 2.6, 4.4, -1.3, 1.3, 0, 5.2)  # chimney mass
    f.box("trim", 2.4, 4.6, -1.5, 1.5, 5.2, 5.6)  # concrete cap
    f.box("accent", -1.2, 0.6, Y0-0.1, Y0+0.25, 0.4, 1.9)  # cast iron access door
    f.box("trim", X0-0.3, X1+0.3, Y0-0.3, Y1+0.3, 2.6, 2.95)  # concrete cap slab w loading hole read
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.52, 0.5, 0.46, 1], "roofColor": [0.55, 0.53, 0.5, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 2.6, "totalHeightM": 6.4,
             "heightNote": 'Chimney 5.6m inferred; Overture h 4.43m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.6457427, 48.3940858], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Chimney 5.6m inferred; Overture h 4.43m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
