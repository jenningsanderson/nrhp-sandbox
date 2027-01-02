#!/usr/bin/env python3
"""Waddell Block, Philip (10000049). Two-story Commercial Style block 1910, brick, stone/concrete foundation, flat roof, recessed central entry flanked by glass bays (two each side), ten 1/1 second-floor windows with stone sills/hoods, stone band, corbelled brick cornice, name stones Waddell/1910/Block, stucco north elevation with small garage door. No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': 'ea197633-6ba6-47e0-ad53-2bf0e52fe884', 'version': 4, 'outline': [[-101.6650521, 44.0415714], [-101.66505, 44.0414858], [-101.6648339, 44.0414885], [-101.664836, 44.0415741], [-101.6650521, 44.0415714]]},
]
import math, sys
from pathlib import Path
REF="10000049"; NAME="Waddell Block"
GERS="ea197633-6ba6-47e0-ad53-2bf0e52fe884"
ANG=0; EAVE=7.6; TOTAL=8.2
WALL=[0.55, 0.36, 0.27, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.2, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-101.664943, 44.04152995)
WKB="01030000000100000005000000b6e8ae36906a59c077b92d36520546401b0de02d906a59c0cb1f1d684f0546406b717ca38c6a59c07e54c37e4f054640054d4bac8c6a59c029eed34c52054640b6e8ae36906a59c077b92d3652054640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Orientation resolved from photo captions in the Text PDF (0001 South,
    # 0002 East, 0003 South): ten-window facade is the long SOUTH wall and
    # the stucco elevation is the short EAST end, contrary to Section 7
    # compass labels (east facade / north stucco). Footprint unchanged.
    # Main mass north of the recessed entry; facade cheeks + upper facade.
    s.prism([(-8.6,-3.95),(8.6,-3.95),(8.6,4.75),(-8.6,4.75)],0,EAVE,mat="wall")
    s.prism([(-8.6,-4.75),(-1.55,-4.75),(-1.55,-3.95),(-8.6,-3.95)],0,EAVE,mat="wall")
    s.prism([(1.55,-4.75),(8.6,-4.75),(8.6,-3.95),(1.55,-3.95)],0,EAVE,mat="wall")
    s.box(-1.55,1.55,-4.75,-3.95,3.45,EAVE,"wall")  # facade above recessed entry
    s.box(-8.6,8.6,-4.75,4.75,EAVE-0.2,EAVE,mat="roof")  # flat rubber roof
    s.box(-8.75,8.75,-4.95,-4.6,EAVE,TOTAL,"wall")       # facade parapet
    # Recessed central entry: three wood doors + sidelights on back wall
    for x in (-1.0,0.0,1.0):
        s.win(((x+0.4,-3.95),(x-0.4,-3.95)),0.5,0.8,0.1,2.85,"door")
    for x in (-1.42,1.42):
        s.box(x-0.13,x+0.13,-4.02,-3.92,0.35,2.85,"trim")  # sidelights
    s.box(-1.55,1.55,-4.80,-4.62,3.20,3.48,"trim")  # entry header/transom panel
    # Four storefront bays (two each side) with transom panels above
    for x in (-6.55,-3.55,3.55,6.55):
        s.win(((x+1.05,-4.75),(x-1.05,-4.75)),0.5,2.1,0.65,3.05,"rect")
        s.box(x-1.08,x+1.08,-4.88,-4.70,3.12,3.62,"trim")  # covered transom panel
    # Ten 1/1 second-floor windows, stone sills + hoods, band below hoods
    for i in range(10):
        x=-7.55+i*1.68
        s.win(((x+0.48,-4.75),(x-0.48,-4.75)),0.5,0.95,4.45,6.65,"rect")
        s.box(x-0.62,x+0.62,-4.90,-4.68,4.28,4.45,"trim")  # sill
        s.box(x-0.62,x+0.62,-4.90,-4.68,6.68,6.86,"trim")  # hood
    s.box(-8.7,8.7,-4.86,-4.68,6.86,7.02,"trim")  # stone band just below/above hoods line
    # East stucco end: light overlay, garage toward north, window toward south
    s.box(8.58,8.88,-4.75,4.75,0,EAVE,"trim")
    s.win(((8.88,1.7),(8.88,3.9)),0.5,2.1,0.1,2.55,"door")   # small garage door (NE)
    s.win(((8.88,-3.9),(8.88,-2.9)),0.5,0.95,4.45,6.65,"rect")  # upper window (SE)
    # Cut-stone basement band on facade only
    s.box(-8.65,8.65,-4.82,-4.68,0,0.6,"trim")
    for x in (-4.3,0.0,4.3):
        s.box(x-0.80,x+0.80,-4.96,-4.70,7.18,7.55,"trim")   # name stones Waddell/1910/Block
    for i in range(17):
        x=-8.0+i*1.0; s.box(x,x+0.42,-4.93,-4.72,7.62,7.88,"wall")  # corbelled cornice
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'wrong-shape',
                "heldReason":'held pending re-judge after stage-5 recessed-entry/orientation fix; stage-3 mean 2.90; Section 7 compass vs photo captions conflict documented'}))
