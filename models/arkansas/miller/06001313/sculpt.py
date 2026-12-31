#!/usr/bin/env python3
"""Mullins Court (06001313), 605 Hickory St., Texarkana.
Evidence: 1928 two-story 12-unit Colonial Revival U-shaped orange-brick apartment, hip roof diamond composite shingle, wings around raised courtyard with fountain facing Hickory St (NE), 6/1 windows groups of 2-3 (middle 8/1), limestone French-door surrounds + 'Mullins Court' panel, 12 chimneys (4 per leg), north solariums clapboard. Section 7 read; courtyard photo viewed.
MATCH: score 19.6 dist 20.4m area 306m2, nearest candidate, centroid matches published coordinates; Overture outline is solid rectangle (courtyard filled by ML footprint) so U modelled within outer 15.3x22.6m rectangle. Assumptive <=25m, identity_held.
Frame: u width 15.3m at -90deg, v depth 22.6m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06001313"; NAME="Mullins Court"; GERS="c1db0a68-e52f-4c80-8cdb-e70ad44ec1e7"
ANG=-90; EAVE=6.2; TOTAL=8.4; W=15.3; D=22.6
U0=-8.1; U1=7.2; V0=-9.3; V1=13.3
WALL=[0.68, 0.38, 0.24, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-94.03554495,33.43116682)
FOOTPRINTS=[
 {'gersId': 'c1db0a68-e52f-4c80-8cdb-e70ad44ec1e7', 'version': 5, 'outline': [[-94.0356179, 33.4311284], [-94.0356185, 33.4311067], [-94.0354043, 33.4311015], [-94.0354019, 33.4311736], [-94.0354236, 33.431174], [-94.0354214, 33.4312345], [-94.0356438, 33.43124], [-94.0356454, 33.4311906], [-94.0356352, 33.4311902], [-94.0356375, 33.4311287], [-94.0356179, 33.4311284]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000bee94c90478257c03b3025372fb740407c28d192478257c012cb1c812eb74040d1a86510448257c0d6e07d552eb74040d7ad5406448257c005734fb230b740406ce05861448257c05871aab530b7404007a51e58448257c016342db132b7404088d3eefc478257c0105d50df32b740402fd0a403488257c0dbabea4031b7404088a5dcd8478257c088ad8f3d31b74040b84082e2478257c0fa6ea9392fb74040bee94c90478257c03b3025372fb74040",-94.03554495,33.43116682)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,-9.3,-3.0,0,6.2)
    s.walls(U0,-3.6,-3.0,13.3,0,6.2)
    s.walls(2.8,U1,-3.0,13.3,0,6.2)
    s.roof_hip(U0,U1,-9.3,-3.0,6.2,8.2,2.6,over=0.4)
    s.roof_hip(U0,-3.6,-3.0,13.3,6.2,8.4,2.0,over=0.4)
    s.roof_hip(2.8,U1,-3.0,13.3,6.2,8.4,2.0,over=0.4)
# STAGE2
    for seg in (L,R):
        for t in (0.15,0.35,0.55,0.75,0.9):
            s.win(seg,t,1.1,1.1,3.2); s.win(seg,t,1.1,3.9,6.0)
    for t in (0.2,0.4,0.6,0.8):
        s.win(B,t,1.2,1.1,3.2); s.win(B,t,1.2,3.9,6.0)
    for u in (-5.8,5.0):
        s.win(((u-2.2,13.3),(u+2.2,13.3)),0.5,1.5,0.3,3.0,'door')
        s.win(((u-2.2,13.3),(u+2.2,13.3)),0.25,1.0,3.9,6.0)
        s.win(((u-2.2,13.3),(u+2.2,13.3)),0.75,1.0,3.9,6.0)
    s.win(((-2.5,-3.0),(2.0,-3.0)),0.5,1.6,0.3,3.1,'door')
    for v in (0,4,8,11):
        s.win(((-3.6,v-1.5),(-3.6,v+1.5)),0.5,1.0,1.1,3.2)
        s.win(((2.8,v-1.5),(2.8,v+1.5)),0.5,1.0,3.9,6.0)
# STAGE3
    for u,v in ((-6,-6),(-2,-6),(2,-6),(6,-6),(-5.8,0),(-5.8,6),(-5.8,11),(5,0),(5,6),(5,11),(-5.8,-3),(5,-3)):
        s.chimney(u,v,6.8,8.9,0.65)
    s.box(-2.2,1.7,-3.25,-2.95,3.2,3.7,mat='trim')  # Mullins Court panel, lettering not modelled
    s.band(U0,U1,-9.3,-3.0,5.9,6.2,mat='trim',off=0.08)
    s.cyl(-0.4,5.0,1.6,0,0.55,mat='trim')  # courtyard fountain basin
    s.cyl(-0.4,5.0,0.35,0.55,1.1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.4m from nomination form, storey count and photo proportion; Overture height 6.14m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
