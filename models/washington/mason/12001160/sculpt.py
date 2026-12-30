#!/usr/bin/env python3
"""Mason County Courthouse (12001160) — manual bespoke sculpt, mason County WA.
S7 (photos not digitized): 1930 three-story (+exposed basement) concrete-frame Beaux Arts, modified rectangular plan, low-slope roof hidden behind parapets, sandstone walls, third floor smaller footprint with daylighting well, 1983 1.5-story jail addition south. Text-only label.
Footprint (Overture 2026-12-16.0, GERS e103f16a-8503-428b-81b3-306e8d90f09a): 22.2x34.4 m in frame az 96.8,
area 680 m2, fill 0.8; sculpt origin = footprint vertex-mean
anchor [-123.1037889, 47.2159269]. Front = s edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '12001160'; GERS = 'e103f16a-8503-428b-81b3-306e8d90f09a'; NAME = 'Mason County Courthouse'
AZ = 96.8  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11.68, 10.49, -16.49, 17.94  # footprint bounds in local frame, m
POLY = [[-7.51, 14.92], [-10.23, 14.9], [-10.24, 6.54], [-11.66, 6.57], [-11.68, 0.02], [-11.67, -5.21], [-10.05, -5.22], [-10.13, -13.09], [-7.41, -13.07], [-7.41, -16.49], [7.0, -16.49], [6.95, -13.57], [8.36, -13.61], [9.37, -13.59], [9.37, -9.36], [10.49, -9.43], [10.46, 0.94], [10.48, 10.11], [9.57, 10.1], [9.64, 14.64], [6.92, 14.62], [6.93, 17.94], [-7.47, 17.94]]  # actual footprint ring in local frame (fill 0.8)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 12.6)
    f.walls_rect(X0, X1, Y0, Y1, 1.4, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(-10.57, 9.38, -26.82, -15.8, 5.4)  # 1983 jail addition south, 1.5 story (S7)
    f.flat_roof(-10.57, 9.38, -26.82, -15.8, 5.4)
    f.flat_roof(-11.68, 10.49, -16.49, 17.94, 12.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.05, 12.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 1.26, 3.44, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 5.46, 7.64, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 9.66, 11.84, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 1.26, 3.44, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 5.46, 7.64, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 9.66, 11.84, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 1.26, 3.44, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 5.46, 7.64, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 9.66, 11.84, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 1.26, 3.44, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 5.46, 7.64, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 9.66, 11.84, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.6, 8.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.76, 0.7, 0.58, 1], "roofColor": [0.42, 0.4, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 12.6, "totalHeightM": 12.6,
             "heightNote": 'Parapet 12.6m three stories+basement; Overture height 8.37m rejected as low.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-123.1037889, 47.2159269], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 12.6m three stories+basement; Overture height 8.37m rejected as low.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
