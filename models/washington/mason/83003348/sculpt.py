#!/usr/bin/env python3
"""Shelton Public Library and Town Hall (83003348) — manual bespoke sculpt, mason County WA.
Photo viewed: one-story classical revival block, flat roof behind parapet/cornice, central pedimented portico on columns, arched windows flanking, grouped sash windows, raised basement. S7 text cached; form primarily photo-read (labelled).
Footprint (Overture 2026-12-16.0, GERS ff286dee-5ea0-413e-a2d0-ca95be8aae7a): 30.5x8.9 m in frame az 7.1,
area 272 m2, fill 0.68; sculpt origin = footprint vertex-mean
anchor [-123.1042943, 47.2129295]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'ff286dee-5ea0-413e-a2d0-ca95be8aae7a','version':1,
  'outline':[[-123.1042103,47.2130618],[-123.104327,47.2130719],[-123.1043782,47.2127972],[-123.1042616,47.2127871],[-123.1042103,47.2130618]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '83003348'; GERS = 'ff286dee-5ea0-413e-a2d0-ca95be8aae7a'; NAME = 'Shelton Public Library and Town Hall'
AZ = 7.1  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -15.27, 15.27, -4.43, 4.43  # footprint bounds in local frame, m
POLY = [[15.27, -4.43], [15.27, 4.43], [-15.27, 4.43], [-15.27, -4.43]]  # actual footprint ring in local frame (fill 0.68)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 5.6)
    f.walls_rect(X0, X1, Y0, Y1, 0.7, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-15.27, 15.27, -4.43, 4.43, 5.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.05, 5.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.3, 1.68, 4.59)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.3, 1.68, 4.59)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.3, 1.68, 4.59)
    for t in [0.14, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.3, 1.68, 4.59)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=True, transom=True)
    f.box("trim", -2.6, 2.6, Y0-1.1, Y0+0.1, 4.7, 5.15)  # entry portico entablature (photo)
    for cx in (-2.3, 2.3):
        f.column(cx, Y0-0.85, 0.4, 4.7, r=0.16)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.9, 5.12, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.74, 0.62, 1], "roofColor": [0.4, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.6, "totalHeightM": 5.6,
             "heightNote": 'Parapet 5.6m one story+basement photo; Overture height absent.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-123.1042943, 47.2129295], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 5.6m one story+basement photo; Overture height absent.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
