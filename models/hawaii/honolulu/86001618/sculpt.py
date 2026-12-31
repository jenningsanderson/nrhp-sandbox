#!/usr/bin/env python3
"""Coke, James L., House (86001618). Two-story double-wall house, brick painted white + wide clapboard, hipped roof with overhanging eaves/exposed rafters, double-L single-depth plan: gable-roofed right front wing (living room), hipped left rear wing (garage + former maid's quarters), brick first story / clapboard above at front, three-car garage left, red clay tile front terrace, recessed brick entry, plate-glass + 6/6 sash, bay window, sliding doors. Front photo (looking east) + rear/interior viewed; B/W, colours: white documented, roof assumed.
Local frame u at 47 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "86001618"; NAME = 'Coke, James L., House'
GERS = "43a0ee8e-e751-42aa-93a2-a4871151fb59"
FOOTPRINTS=[
 {'gersId': '43a0ee8e-e751-42aa-93a2-a4871151fb59', 'version': 3, 'outline': [[-157.82872, 21.3455371], [-157.8288161, 21.3454392], [-157.8287734, 21.3454028], [-157.8287406, 21.3454361], [-157.8286505, 21.3453594], [-157.828587, 21.3454239], [-157.82872, 21.3455371]]},
]
ANG = 47; EAVE = 5.8; TOTAL = 8.6
WALL = [0.94, 0.93, 0.89, 1]; ROOF = [0.52, 0.48, 0.44, 1]
ACCENT = [0.55, 0.32, 0.24, 1]; TEXTURE = "clapboard"  # accent = red clay tile terrace ONLY; TEXTURE = "clapboard"
ANCHOR = (-157.8287146, 21.345433083333333)
WKB = "010300000001000000070000005131cedf84ba63c0000e901e75583540bf7c57a985ba63c0a4c112b46e5835406e19cb4f85ba63c063f261516c583540c2bb010b85ba63c0985b10806e5835400daa0d4e84ba63c0be5d407969583540815ce2c883ba63c0bcc161b36d5835405131cedf84ba63c0000e901e75583540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # stage 1 massing
    # Main body only: the 1-storey garage/maid wing is its own mass at left
    # (front photo), not swallowed inside the 2-storey rectangle.
    s.walls(-2.2,8.0,2.2,8.3,0,EAVE)
    s.roof_hip(-2.2,8.0,2.2,8.3,EAVE,7.6,2.4,over=0.55)
    s.walls(-1.4,8.3,-10.4,2.2,0,EAVE)
    s.roof_gable(-1.4,8.3,-10.4,2.2,EAVE,7.45,axis="v",over=0.55)
    s.walls(-6.7,-2.2,2.2,8.3,0,3.15)
    s.roof_hip(-6.7,-2.2,2.2,8.3,3.15,4.55,1.6,over=0.45)
    s.box(-1.4,8.3,-12.0,-10.4,0,0.4,"accent")
    # stage 2 openings/features
    front=((-1.4,-10.4),(8.3,-10.4)); sideE=((8.3,-10.4),(8.3,8.3))
    rear=((8.0,8.3),(-2.2,8.3)); garage=((-6.7,8.3),(-6.7,2.2))  # rear = main body only
    s.win(front,0.30,1.3,0.4,2.9,"door",mat="roof")  # recessed entry door
    s.win(front,0.62,2.5,0.35,2.9,mat="roof")  # sliding doors to terrace (glazed, not red)
    s.win(front,0.86,1.1,0.9,2.9,mat="roof")          # 6/6 sash beside them
    for t in (0.58,0.80): s.win(front,t,1.15,3.8,5.4,mat="roof")
    # East wall: large plate glass flanked by 6/6 double-hung sash (Sec.7).
    s.win(sideE,0.30,2.3,0.85,2.95,mat="roof")
    s.win(sideE,0.13,0.75,0.9,2.9,mat="roof"); s.win(sideE,0.47,0.75,0.9,2.9,mat="roof")
    for t in (0.66,0.88):
        s.win(sideE,t,1.1,0.9,2.9,mat="roof")
    for t in (0.18,0.42,0.66,0.88):
        s.win(sideE,t,1.1,3.8,5.4,mat="roof")
        s.win(rear,t,1.25,0.9,2.9,mat="roof"); s.win(rear,t,1.25,3.8,5.4,mat="roof")
    s.win(garage,0.5,4.9,0.1,2.55,"door",mat="roof")  # wide three-car opening
    for v in (3.85,5.25,6.65):  # garage door panel divisions
        s.box(-6.82,-6.62,v-0.06,v+0.06,0.15,2.5,"trim")
    s.steps(((-1.4,-12.0),(8.3,-12.0)),0.3,w=2.4,top=0.4,n=2)
    # stage 3 materials/refinement
    # Brick first storey painted WHITE (Sec.7), clapboard above: both pale.
    # Red-brown is reserved for the clay-tile terrace slab.
    s.band(-1.4,8.3,-10.4,2.2,0,2.95,mat="trim",off=0.06)
    s.band(-2.2,8.0,2.2,8.3,0,2.95,mat="trim",off=0.06)
    s.chimney(1.2,6.2,5.8,TOTAL,w=0.95,mat="trim")  # white stack in front photo
    # Bay window on the east wall (den, Sec.7): shallow projection + own hip.
    s.walls(8.3,9.05,3.1,5.3,0.55,3.05)
    s.roof_hip(8.3,9.05,3.1,5.3,3.05,3.65,0.35,over=0.18)
    s.win(((9.05,3.1),(9.05,5.3)),0.5,1.7,0.95,2.85,mat="roof")
    # Recessed entry: dark recess + rounded-corner brick piers (cylinders).
    s.box(0.55,2.35,-10.62,-10.38,0.05,3.0,"roof")
    for u in (0.55,2.35): s.cyl(u,-10.5,0.24,0,3.05,mat="trim",seg=12)
    s.band(-2.2,8.0,2.2,8.3,5.55,EAVE,mat="trim",off=0.09)
    s.band(-1.4,8.3,-10.4,2.2,5.55,EAVE,mat="trim",off=0.09)
    s.brackets(((-1.4,-10.4),(8.3,-10.4)),EAVE,n=11)
    s.brackets(((8.3,-10.4),(8.3,8.3)),EAVE,n=15)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.8 m / total 8.6 m (stage-5 fix, chimney); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-5 fix, re-judge pending; see README"}))
