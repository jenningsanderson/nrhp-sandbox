#!/usr/bin/env python3
"""Waihee Church, Kahekili Hwy, Waihee (94000384). Evidence read/seen:
nomination Section 7 continuation p.1 + Photo 1 of 3 (side view, July 1983).
Stone church begun 1848, completed 1858; measures 66 x 30 ft (20.1 x 9.1 m),
12 ft (3.66 m) high; lava block in coral-lime mortar, plastered in/out;
horizontal wood siding in transitional gable area; wood-framed roof, asphalt
shingles (orig. wood shingles); front elevation single door; side elevations
four windows + double wood doors, two windows either side of doors, all
regularly spaced; rear two windows; windows 6/6 double-hung sash (replaced
1988). Original 3-stage wood bell tower + steeple over chancel end was
REMOVED 1987 - visible in 1983 photo, deliberately not modelled. Match:
nearest candidate 8b8967e1 (17.5 m, 200 m2, 16.4 x 12.1 m) - area close to
documented 184 m2 but shorter/wider; alternatives 79c0b2ac/ec61fc56/
6fafe65c rejected as farther and no better size convergence (6fafe65c
21.4 m long but 248 m2, 35 m away). Modelled at documented dimensions,
flagged. Local frame u NE along 66 ft axis, front door at -u (SW) end.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '8b8967e1-3508-406d-aa79-29425f22ee33', 'version': 4, 'outline': [[-156.511939, 20.931927], [-156.511996, 20.932021], [-156.512136, 20.931946], [-156.512078, 20.931853], [-156.511939, 20.931927]]},
]
import math, sys
from pathlib import Path

REF = "94000384"; NAME = "Waihee Church"
GERS = "8b8967e1-3508-406d-aa79-29425f22ee33"
ANG = 31; EAVE = 3.66; TOTAL = 6.45
WALL = [0.94, 0.92, 0.87, 1]; ROOF = [0.34, 0.32, 0.3, 1]  # white plaster / dark asphalt shingles
ACCENT = [0.24, 0.27, 0.3, 1]; TEXTURE = "ashlar"
ANCHOR = (-156.5120176, 20.9319348)
WKB = "0103000000010000000500000081d1e5cd619063c0684293c492ee3440da756f45629063c06a2fa2ed98ee34405663096b639063c055a3570394ee344009e066f1629063c0f3ad0feb8dee344081d1e5cd619063c0684293c492ee3440"
CU, CV = 0.0, 0.0  # model centre offset in uv from footprint vertex-mean anchor
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]  # panelize large planes so painter renders don't wedge over openings
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u + CU, v + CV)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)  # opening offsets outward from model centre, not footprint centroid
    # Stage 1 massing: 66x30 ft plastered lava-block church, no tower
    # (removed 1987; 1983 photo still shows it - not modelled).
    s.walls(-10.05, 10.05, -4.55, 4.55, 0, EAVE)
    s.roof_gable(-10.05, 10.05, -4.55, 4.55, EAVE, TOTAL, axis="u", over=0.45, gable="wall")
    # Openings: front single door; sides 4 windows + central double doors
    # (two windows either side); rear two windows; 6/6 sash.
    s.win(((-10.05, 4.55), (-10.05, -4.55)), 0.5, 1.25, 0, 2.6, "door")
    for v in (-4.55, 4.55):
        seg = ((-10.05, v), (10.05, v)) if v < 0 else ((10.05, v), (-10.05, v))
        for t in (0.13, 0.32, 0.68, 0.87):
            s.win(seg, t, 1.25, 1.1, 3.0)  # 6/6 sash, muntins legible
        s.win(seg, 0.5, 1.7, 0, 2.6, "door")                  # double wood doors
    for t in (0.32, 0.68):
        s.win(((10.05, -4.55), (10.05, 4.55)), t, 1.25, 1.1, 3.0)  # rear windows
    s.steps(((-10.05, 4.55), (-10.05, -4.55)), 0.5, w=2.0, top=0.4, n=2)
    # Materials/refinement: wood-siding gable transition, plinth, eave band.
    for u in (-10.28, 10.28):
        s.box(u - 0.09, u + 0.09, -2.1, 2.1, EAVE + 0.12, TOTAL - 0.95, "trim")  # wood siding gable transition
    s.band(-10.05, 10.05, -4.55, 4.55, 3.32, 3.66, mat="trim", off=0.07)
    s.band(-10.05, 10.05, -4.55, 4.55, 0, 0.45, mat="accent", off=0.06)  # dark lava-block plinth
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Walls 3.66 m (documented 12 ft), asphalt-shingle ridge 6.45 m from 1983 side photo proportion; tower removed 1987, not modelled.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "HELD footprint-only (stage-5 minor polish); nearest footprint 16.4x12.1m vs documented 66x30ft, modelled at documented size extending past footprint ends; tower removed 1987 omitted; anchor unverified"}))
