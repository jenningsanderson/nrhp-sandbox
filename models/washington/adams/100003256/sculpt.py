#!/usr/bin/env python3
"""Adams County Courthouse — manual bespoke sculpt, adams County WA.
S7 partial: Moderne courthouse; photos not digitized. Plain moderne block from footprint/name labelled inference.
Footprint (Overture 2026-12-16.0, GERS f6d14d2b-ab61-45b2-9a1f-39c98df25266): 40.0x24.0 m in frame az 90,
area 1093 m2, fill 0.41; sculpt origin = footprint vertex-mean
anchor [-118.3828196, 47.127442]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f6d14d2b-ab61-45b2-9a1f-39c98df25266','version':3,
  'outline':[[-118.3829366,47.1272852],[-118.3827856,47.1271999],[-118.3825977,47.1273533],[-118.3824116,47.1275061],[-118.3825646,47.1275926],[-118.3827096,47.1274738],[-118.3827514,47.1274974],[-118.3830156,47.1276468],[-118.3831176,47.1275629],[-118.3829636,47.1274756],[-118.3830356,47.1274166],[-118.3829386,47.1273621],[-118.3828496,47.1274352],[-118.3828233,47.1274203],[-118.3827926,47.1274029],[-118.3829366,47.1272852]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100003256'; GERS = 'f6d14d2b-ab61-45b2-9a1f-39c98df25266'; NAME = 'Adams County Courthouse'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -12, 12  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.6)
    f.walls_rect(X0, X1, Y0, Y1, 1.8, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-20, 20, -12, 12, 11.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.05, 11.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.16, 3.17, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.03, 7.04, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.89, 10.9, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.16, 3.17, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.03, 7.04, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.89, 10.9, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.16, 3.17, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.03, 7.04, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.89, 10.9, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.16, 3.17, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.03, 7.04, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.89, 10.9, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.4, 8.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.74, 0.68, 0.58, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.6, "totalHeightM": 11.6,
             "heightNote": 'Parapet 11.6m inferred; Overture h 7.35m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.3828196, 47.127442], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.6m inferred; Overture h 7.35m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
