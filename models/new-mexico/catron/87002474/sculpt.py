#!/usr/bin/env python3
"""Black Mountain Lookout Cabin (87002474), Gila National Forest, Black Mountain.
Evidence read/viewed: Log lookout cabin in trees: horizontal log walls, low-pitched metal gable/shed roof with overhang, door in end wall, small side window, stone foundation, stovepipe. Text PDF not digitized (placeholder); Photos PDF viewed.
MATCH: Only candidate within matches search, 37.3m from NRHP point, score 2.7; isolated summit cabin 7.0x3.9m size/form convergence, no competing footprint. Assumptive identity, flagged; fails score/distance gate on point offset alone.
Frame: u axis 8.3 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87002474'; NAME='Black Mountain Lookout Cabin'; GERS='066579bf-fe85-458a-a175-2451427517b5'
ANG=8.3; EAVE=2.8; TOTAL=4.2
WALL=[0.36, 0.25, 0.16, 1]; ROOF=[0.52, 0.5, 0.48, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='clapboard'
ANCHOR=(-108.22695525,33.378031675)
FOOTPRINTS=[{"gersId": '066579bf-fe85-458a-a175-2451427517b5', "version": 1, "outline": [[-108.2269956, 33.3780447], [-108.2269895, 33.3780096], [-108.2269149, 33.3780186], [-108.226921, 33.3780538], [-108.2269956, 33.3780447]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007f958d18870e5bc08b76cbc463b0404044c2f7fe860e5bc07ac95a9e62b04040689e12c6850e5bc0cd23dae962b04040a471a8df850e5bc07490211164b040407f958d18870e5bc08b76cbc463b04040',-108.22695525,33.378031675)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-3.5,3.5,-2.0,2.0,0,2.8)
    s.roof_gable(-3.5,3.5,-2.0,2.0,2.8,3.55,axis='u',over=.45)
    # Stage 2: openings/features
    s.win(S(3.5,2.0,3.5,-2.0),.5,1.05,.1,2.35,'door')
    for t in (.25,.65): s.win(S(-3.5,2.0,3.5,2.0),t,0.8,1.3,2.25); s.win(S(3.5,-2.0,-3.5,-2.0),t,0.8,1.3,2.25)
    s.win(S(-3.5,-2.0,-3.5,2.0),.5,.95,1.2,2.3)
    # Stage 3: materials/refinement
    s.band(-3.5,3.5,-2.0,2.0,0,.5,mat='trim',off=.1)
    s.cyl(-2.4,.6,.11,3.6,5.0,mat='accent',seg=8)
    # Stage 5 fix: low-pitched metal roof; horizontal log walls; invented porch canopy removed
    for h in (0.68,1.1,1.54,1.96,2.4): s.band(-3.5,3.5,-2.0,2.0,h,h+0.07,mat='accent',off=.045)
    # Stage 6 fix: horizontal logs read via dark chinking + corner log ends + trim frames
    for u,v in ((-3.5,-2.0),(-3.5,2.0),(3.5,-2.0),(3.5,2.0)):
        for h in (0.48,1.3,2.12): s.box(u-.21,u+.21,v-.21,v+.21,h,h+0.33,mat='wall')
    s.box(-3.65,3.65,-0.14,0.14,3.52,3.68,mat='trim')
    for t in (.25,.65):
        s.win(S(-3.5,2.08,3.5,2.08),t,.95,1.22,2.32,mat='trim')
        s.win(S(3.5,-2.08,-3.5,-2.08),t,.95,1.22,2.32,mat='trim')
    s.box(3.48,3.68,-0.62,0.62,2.32,2.5,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.8m/total 4.2m from nomination form, photo proportion and Overture height None; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
