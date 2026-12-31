#!/usr/bin/env python3
"""Emerson Parks House, 504 2nd St, Ten Sleep (16000265).
Evidence: nomination Text digitized (Photos PDF placeholder; colour photos
embedded in Text pp.25-27 viewed). Section 7: 1929 two-storey D-log main
block 18ft10in x 32ft (5.7 x 9.8 m), stone foundation, hipped asphalt roof,
wide eaves/exposed rafter tails, facade west; one-storey frame flushboard
addition extending south/east from SE corner, gable roof EW axis, screened
porch SE corner; large stone chimney at junction; east hipped dormer;
openings boarded (2016). Match: point-in + exact Overture name
'Emerson Parks House' 0a021bbf (199.8 m2 L) accepted; footprint legs are
oversize vs documented main block, so model is rooted in the L at
documented size, anchor unverified. u=east, v=north.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': '0a021bbf-5e26-4cde-9f42-7df62024ceb0', 'version': 2, 'outline': [[-107.4439238, 44.0337096], [-107.4440306, 44.0337085], [-107.444028, 44.0335731], [-107.4438234, 44.0335751], [-107.4438249, 44.0336565], [-107.4439228, 44.0336555], [-107.4439238, 44.0337096]]},
]
import math, sys
from pathlib import Path

REF = "16000265"; NAME = "Parks, Emerson, House"
GERS = "0a021bbf-5e26-4cde-9f42-7df62024ceb0"
ANG = 0; EAVE = 5.7; TOTAL = 8.0
WALL = [0.43, 0.3, 0.19, 1]; ROOF = [0.38, 0.25, 0.16, 1]
ACCENT = [0.6, 0.56, 0.48, 1]; TEXTURE = "clapboard"
ANCHOR = (-107.44392532857144, 44.03365541428571)
WKB = "01030000000100000007000000a0ba5e3f69dc5ac0d7c79e9850044640175b52ff6adc5ac0728c648f5004464088a06af46adc5ac03e43931f4c044640c50c439a67dc5ac0df3a5a304c044640a1a98da067dc5ac01f662fdb4e044640b8fc2c3b69dc5ac04feacbd24e044640a0ba5e3f69dc5ac0d7c79e9850044640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.B.c = s.T(-1.0, 0.0)
    # Placement in oversize L footprint (stage-5 documentation, judge fix 1):
    # documented-size model, NOT stretched to fill the L. Main block NW leg:
    # west wall u=-7.8 (footprint west edge -8.4, wide eave explains gap),
    # north wall v=6.0 (footprint north edge 6.0, exact). Addition SE leg:
    # south wall v=-8.6 (footprint -9.0, eave gap), east wall u=6.5 vs
    # footprint 8.1. SW quadrant of the L (u<-2, v<-3.8) and the east strip
    # are unexplained by Section 7 (likely merged roof/deck trace in the
    # Overture outline) -- footprintProblem, anchor unverified.
    # Main two-storey D-log block 5.7x9.8 m + wide-eave hip roof.
    s.walls(-7.8, -2.0, -3.8, 6.0, 0, EAVE)
    s.roof_hip(-7.8, -2.0, -3.8, 6.0, EAVE, 7.5, 2.0, over=0.55)
    # One-storey frame flushboard addition SE, EW gable; screened porch is
    # the SE corner volume (u 4.7..6.5, v -8.6..-6.1), modelled open/screened
    # below, under the same gable roof.
    s.walls(-2.0, 4.7, -8.6, -3.8, 0, 2.9)                        # addition body
    s.walls(4.7, 6.5, -6.1, -3.8, 0, 2.9)                         # addition NE of porch
    s.roof_gable(-2.0, 6.5, -8.6, -3.8, 2.9, 4.3, axis="u", over=0.45)
    # Screened porch: corner posts, screen panels (dark accent), rails.
    for cu, cv in ((6.42, -8.52), (6.42, -6.18), (4.78, -8.52)):
        s.box(cu - 0.09, cu + 0.09, cv - 0.09, cv + 0.09, 0, 2.9, "trim")
    s.seg((4.7, -8.6), (6.5, -8.6), 0.55, 2.55, "accent", off=0.02)   # south screen
    s.seg((6.5, -8.6), (6.5, -6.1), 0.55, 2.55, "accent", off=0.02)   # east screen
    s.box(4.7, 6.5, -8.68, -8.52, 0, 0.55, "wall")                    # porch skirt S
    s.box(6.42, 6.58, -8.6, -6.1, 0, 0.55, "wall")                    # porch skirt E
    s.box(4.7, 6.5, -8.68, -8.52, 2.55, 2.9, "wall")                  # porch frieze S
    s.box(6.42, 6.58, -8.6, -6.1, 2.55, 2.9, "wall")                  # porch frieze E
    s.box(4.7, 6.5, -8.6, -6.1, 0, 0.18, "trim")                      # porch floor
    # Large stone chimney at junction, broad + shouldered (stage 5), top
    # courses differing (trim cap band); squat, not a thin tower.
    s.box(-2.55, -0.85, -3.85, -2.15, 0, 3.0, "accent")           # broad base 1.7x1.7
    s.box(-2.4, -1.0, -3.7, -2.3, 3.0, 5.9, "accent")             # shouldered mid 1.4x1.4
    s.box(-2.25, -1.15, -3.55, -2.45, 5.9, 7.85, "accent")        # upper stack 1.1x1.1
    s.box(-2.32, -1.08, -3.62, -2.38, 7.35, 7.85, "trim")         # differing top courses
    s.box(-2.4, -1.0, -3.7, -2.3, 7.85, 8.0, "trim")              # cap
    # Openings per Section 7, boarded pale + regular (trim material).
    W_ = ((-7.8, 6.0), (-7.8, -3.8))                              # west facade
    s.win(W_, 0.62, 1.05, 0.45, 2.6, mat="trim")                   # entry S of centre (boarded)
    for t in (0.38, 0.86):
        s.win(W_, t, 1.0, 1.1, 2.7, mat="trim")                    # flanking 1/1
    for t, w in ((0.16, 1.0), (0.5, 0.8), (0.84, 1.25)):
        s.win(W_, t, w, 3.7, 5.2, mat="trim")                      # three varied upper
    s.win(((-7.8, -3.8), (-2.0, -3.8)), 0.18, 1.0, 0.2, 2.4, mat="trim")   # south entry
    s.win(((-7.8, -3.8), (-2.0, -3.8)), 0.62, 1.7, 1.1, 2.7, mat="trim")   # paired 3/1
    s.win(((-7.8, -3.8), (-2.0, -3.8)), 0.5, 1.0, 3.8, 5.2, mat="trim")    # south upper centred
    for t in (0.18, 0.5, 0.82):
        s.win(((-2.0, -3.8), (-2.0, 6.0)), t, 1.0, 3.7, 5.2, mat="trim")   # east upper x3
    s.win(((-2.0, -3.8), (-2.0, 6.0)), 0.62, 1.7, 1.1, 2.7, mat="trim")    # east paired lower (N of chimney)
    s.win(((-2.0, -3.8), (-2.0, 6.0)), 0.12, 1.25, 1.4, 2.4, mat="trim")   # slider S of chimney
    for h0, h1 in ((1.4, 2.4), (4.0, 5.0)):                        # north: one slider per floor
        s.win(((-2.0, 6.0), (-7.8, 6.0)), 0.5, 1.3, h0, h1, mat="trim")
    # East hipped dormer with exposed rafter ends (stage-5 custom, not gabled).
    s.walls(-2.05, -0.85, 0.55, 1.7, 5.75, 6.85, sides="NES")     # dormer cheeks/front (front E at u=-0.85)
    s.roof_hip(-2.05, -0.85, 0.55, 1.7, 6.85, 7.35, 0.55, over=0.22)
    s.win(((-0.85, 0.55), (-0.85, 1.7)), 0.5, 0.65, 5.95, 6.7, mat="trim")
    s.brackets(((-0.8, 0.5), (-0.8, 1.75)), 6.82, n=4)             # dormer rafter ends
    # Addition openings: south ONE centred window; west single fixed;
    # east two boarded N of porch + attic gable door; north three.
    s.win(((-2.0, -8.6), (4.7, -8.6)), 0.5, 1.05, 1.05, 2.55, mat="trim")  # south centred (only)
    s.win(((-2.0, -3.8), (-2.0, -8.6)), 0.5, 1.0, 1.05, 2.55, mat="trim")  # west fixed
    for t in (0.3, 0.72):
        s.win(((6.5, -6.1), (6.5, -3.8)), t, 0.95, 1.05, 2.55, mat="trim")  # east x2 N of porch entry
    s.win(((6.5, -8.6), (6.5, -3.8)), 0.5, 0.95, 3.05, 4.05, mat="trim")    # attic door in east gable
    s.win(((6.5, -8.6), (6.5, -6.1)), 0.5, 0.95, 0.18, 2.4, mat="trim")     # porch screen door E
    for t in (0.2, 0.5, 0.8):
        s.win(((-2.0, -3.8), (6.5, -3.8)), t, 1.05, 1.05, 2.55, mat="trim")  # north x3
    # Materials/refinement: stone foundations, log courses, rafter tails,
    # butt-and-pass corners, small NW brick chimney.
    s.band(-7.8, -2.0, -3.8, 6.0, 0, 0.55, mat="accent", off=0.08)
    s.band(-2.0, 6.5, -8.6, -3.8, 0, 0.45, mat="accent", off=0.08)
    # Horizontal D-log courses on main block only (addition flushboard has
    # none, so the two wall systems read differently).
    h = 0.85
    while h < EAVE - 0.2:
        s.band(-7.8, -2.0, -3.8, 6.0, h, h + 0.07, mat="roof", off=0.035)
        h += 0.48
    s.brackets(((-7.8, 6.0), (-7.8, -3.8)), EAVE - 0.05, n=12)     # rafter tails W
    s.brackets(((-2.0, -3.8), (-2.0, 6.0)), EAVE - 0.05, n=12)     # rafter tails E
    s.brackets(((-7.8, -3.8), (-2.0, -3.8)), EAVE - 0.05, n=7)     # rafter tails S
    s.brackets(((-2.0, -8.6), (6.5, -8.6)), 2.85, n=10)            # addition rafter tails
    # Butt-and-pass corners: alternating protruding log ends at each corner.
    for cu, cv in ((-7.8, 6.0), (-7.8, -3.8), (-2.0, 6.0)):
        hh = 0.3
        k = 0
        while hh < EAVE - 0.3:
            if k % 2 == 0:
                s.box(cu - 0.3, cu + 0.3, cv - 0.16, cv + 0.16, hh, hh + 0.24, "wall")
            else:
                s.box(cu - 0.16, cu + 0.16, cv - 0.3, cv + 0.3, hh, hh + 0.24, "wall")
            hh += 0.48; k += 1
    s.chimney(-6.9, 5.0, 6.4, 7.9, w=0.55, mat="accent")            # small brick chimney NW roof
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Main log block eave 5.7 m, hip ridge 7.5 m, stone chimney 8.2 m; addition eave 2.9 m ridge 4.3 m; main plan documented 5.7 x 9.8 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; exact-name match, documented-size model placed NW main + SE addition inside oversize 199.8 m2 L footprint (SW quadrant unexplained, footprintProblem), anchor unverified"}))
