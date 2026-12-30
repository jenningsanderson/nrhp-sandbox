#!/usr/bin/env python3
"""Snoqualmie Depot (74001963), Snoqualmie — individual manual sculpt.
Evidence read/seen: S7: depot bay window track side office, tower semicircular sash cornice steep roof fancy shingles finial, swept dormer cresting; Photo p1 viewed wide hip roof platform canopy brackets.
Footprint: Overture 2026-12-16.0 GERS c5ca9026-4b83-48cd-9b9c-768fb88d3c1b, plan 40.8x14.6 m, fill 0.95, azimuth 154.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.5 m, total 8 m. 1 story; Overture h4.3 eave 4.5 ridge 8.
Gaps: Cresting/finial omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c5ca9026-4b83-48cd-9b9c-768fb88d3c1b','version':2,
  'outline':[[-121.8254159,47.5283257],[-121.82562,47.5286107],[-121.8256399,47.5286237],[-121.8256645,47.5286323],[-121.8256917,47.5286359],[-121.8257194,47.528634],[-121.825745,47.528627],[-121.8257667,47.5286152],[-121.8257824,47.5285998],[-121.825791,47.5285819],[-121.8257917,47.5285632],[-121.8257845,47.5285451],[-121.8255903,47.5282677],[-121.8254159,47.5283257]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '74001963', 'c5ca9026-4b83-48cd-9b9c-768fb88d3c1b', 'Snoqualmie Depot'
WALL, ROOF, ACCENT = (0.8, 0.72, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.5, 8

def build():
    f = Frame(GERS, 154.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.52, 32.31, -7.02, 7.57, 4.5)  # main mass 40.8x14.6 m
    f.hip_roof(-8.52, 32.31, -7.02, 7.57, 4.5, 8, 4.67, over=0.35)
    f.box("roof", -5.1, 28.9, -11.02, -7.02, 4.2, 4.45)  # canopy/marquee
    f.box("roof", -5.1, 28.9, 7.57, 11.57, 4.2, 4.45)  # canopy
    f.walls_rect(8.9, 14.9, 7.57, 9.07, 4)  # projecting bay
    f.hip_roof(8.9, 14.9, 7.57, 9.07, 4, 4.8, 0.45, over=0.15)
    f.rect([14.9, 9.07], [8.9, 9.07], 0.5, 3.6, 1.0, 3.4, mullions=2)
    f.walls_rect(21.64, 26.64, -2.23, 2.77, 9)  # tower
    f.hip_roof(21.64, 26.64, -2.23, 2.77, 9, 12, 2.4, over=0.3)
    f.walls_rect(-2.41, -1.01, -5.19, -3.59, 6, h0=4.1)  # dormer
    f.gable_roof(-2.41, -1.01, -5.19, -3.59, 6, 6.8, axis="y", over=0.15)
    f.rect([-2.41, -5.19], [-1.01, -5.19], 0.5, 0.8, 4.6, 5.8)
    f.walls_rect(11.2, 12.6, -5.19, -3.59, 6, h0=4.1)  # dormer
    f.gable_roof(11.2, 12.6, -5.19, -3.59, 6, 6.8, axis="y", over=0.15)
    f.rect([11.2, -5.19], [12.6, -5.19], 0.5, 0.8, 4.6, 5.8)
    f.walls_rect(24.81, 26.21, -5.19, -3.59, 6, h0=4.1)  # dormer
    f.gable_roof(24.81, 26.21, -5.19, -3.59, 6, 6.8, axis="y", over=0.15)
    f.rect([24.81, -5.19], [26.21, -5.19], 0.5, 0.8, 4.6, 5.8)
    f.chimney(-0.35, 1.73, 3, 9, w=0.85)
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.05, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.15, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.25, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.35, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.65, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.75, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.85, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-8.52, -7.02], [32.31, -7.02], 0.95, 1.4, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([32.31, -7.02], [32.31, 7.57], 0.17, 1.4, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([32.31, -7.02], [32.31, 7.57], 0.5, 1.4, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([32.31, -7.02], [32.31, 7.57], 0.83, 1.4, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.06, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.17, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.28, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.39, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.5, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.61, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.72, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.83, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([32.31, 7.57], [-8.52, 7.57], 0.94, 1.4, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([-8.52, 7.57], [-8.52, -7.02], 0.17, 1.4, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-8.52, 7.57], [-8.52, -7.02], 0.5, 1.4, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-8.52, 7.57], [-8.52, -7.02], 0.83, 1.4, 0.95, 3.95, mullions=1)  # other floor 1
    f.door([-8.52, -7.02], [32.31, -7.02], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.52, -7.02], [32.31, -7.02], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.52, 32.31, -7.02, 7.57, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h4.3 eave 4.5 ridge 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Cresting/finial omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
