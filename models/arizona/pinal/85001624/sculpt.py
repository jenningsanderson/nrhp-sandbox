#!/usr/bin/env python3
"""Day, Judge William T., House (85001624), 310 W. 1st St., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photos viewed: one-story adobe Sonoran-origin house modified to Bungalow by veranda three sides + large low sloping hipped roof with dual-vented shed dormer centered front hip, board-and-batten additions infill veranda leaving small front porch, stucco additions northeast to gabled corrugated-metal outstructure, asphalt shingles replacing wood, front door off-center, two three-light aluminum windows each end of veranda additions, irregular wood casements.
MATCH: Score 34.2 dist 5.8m area 393.2m2 20.2x19.6m, margin 2.2 over merged block and 3.0 over 123.3m2 rectangle; square footprint read as house+veranda+additions, identity_held small margin.
Frame: u at -33.4deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85001624"; NAME="Day, Judge William T., House"; GERS="5e7bbf8b-17b6-4c79-bb56-93d69132ba7b"
ANG=-33.4; EAVE=3.4; TOTAL=5.6
WALL=[0.93, 0.87, 0.74, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.18, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-111.75619505,32.87784235); CENTER=(0, 0)
FOOTPRINTS=[
 {'gersId': '5e7bbf8b-17b6-4c79-bb56-93d69132ba7b', 'version': 1, 'outline': [[-111.7560472, 32.8778661], [-111.7562264, 32.877966], [-111.7563429, 32.8778186], [-111.7561637, 32.8777187], [-111.7560472, 32.8778661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000005000000df8ecb1363f05bc02fe296ea5d704040cc176a0366f05bc0fe7f9c3061704040f5030dec67f05bc00669215c5c704040087b6efc64f05bc038cb1b1659704040df8ecb1363f05bc02fe296ea5d704040",-111.75619505,32.87784235)
T,_th=uv_transform(ANG)
F=((-8.5,-8.0),(-8.5,8.0)); Bk=((8.5,8.0),(8.5,-8.0)); Lf=((-8.5,-8.0),(8.5,-8.0)); Rt=((8.5,8.0),(-8.5,8.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: SHRUNK to documented house+veranda (17x16, was 20.2x19.6 too-big footprint read)
    s.walls(-5.5,5.5,-5.0,5.0,0,3.4)  # adobe core
    s.walls(-8.5,8.5,-8.0,8.0,0,2.95)  # infilled three-side veranda outer walls
    s.roof_hip(-8.5,8.5,-8.0,8.0,3.15,5.05,inset=7.6,over=0.35)  # large LOW hipped roof, modest overhang
    for i in range(4): s.box(-10.0,-8.5,-2.2+4.4*i/4,-2.2+4.4*(i+1)/4,0,0.4,mat='trim')  # small remaining front porch
    s.roof_shed_u(-10.0,-8.5,-2.2,2.2,2.9,2.6,over=0.03)
    s.walls(-8.5,-3.5,5.0,8.0,0,3.0,sides='N')  # NE stucco addition read on outer wall line
    # Stage 2: openings on modelled OUTER veranda walls (front NW at u-)
    s.win(F,0.42,1.15,0.15,2.55,'door')  # off-centre front door
    for t in (0.07,0.16,0.84,0.93):
        s.win(F,t,1.05,1.05,2.55)  # paired three-light windows at veranda ends
    for seg in (Lf,Rt,Bk):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.05,1.05,2.55)
    for v in (-2.0,2.0): s.column(-9.75,v,0.4,2.6,0.1)
    # Stage 3: dual-vented SHED dormer centred on front hip + board-and-batten infill
    s.walls(-7.6,-6.1,-1.7,1.7,3.55,4.45,sides='NSW')
    s.roof_shed_u(-7.8,-5.9,-1.85,1.85,4.45,4.85,over=0.03)  # shed dormer roof (not gabled pyramid)
    for cv in (-0.85,0.85): s.win(((-7.6,cv-0.55),(-7.6,cv+0.55)),0.5,0.8,3.75,4.35)  # dual vents
    for v in (-7.4,-6.2,-5.0,5.0,6.2,7.4):
        s.box(-8.62,-8.5,v-0.09,v+0.09,0,2.95,mat='trim')  # board-and-batten battens, veranda infill ends
    s.band(-8.5,8.5,-8.0,8.0,2.9,3.15,mat='trim',off=0.05)
    s.steps(((-8.5,-2.2),(-8.5,2.2)),0.5,w=1.9,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
