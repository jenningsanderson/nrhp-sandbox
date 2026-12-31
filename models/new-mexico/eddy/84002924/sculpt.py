#!/usr/bin/env python3
"""Gesler, Edward R., House (84002924), 411 W. Missouri Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking southeast). Gesler House 1.5-story cross-gable artificial stone Queen Anne, shingled roof gables clapboard/fish-scale pent roof at gable base, two double-hung windows each gable, bay window west, porch inset NW corner rectangular plan, rock-face walls smooth lintels/sills belt course quarter height, painted yellow.
MATCH: Score 90.0 point-in-footprint, 137m2 ML trace at 411 W. Missouri south side front north. Anchor unverified (ML).
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 11.0x12.6m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002924"; NAME='Gesler, Edward R., House'; GERS="4dfde34c-f94f-4976-983d-25ad4fae2549"
ANG=0; EAVE=4.0; TOTAL=7.8; W=11.0; D=12.6
OU=0.0; OV=0.0
WALL=[0.8, 0.72, 0.44, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.84, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-104.40211930000001,32.837678475)
FOOTPRINTS=[
 {'gersId': '4dfde34c-f94f-4976-983d-25ad4fae2549', 'version': 4, 'outline': [[-104.4021807, 32.8376233], [-104.4020629, 32.8376197], [-104.4020579, 32.8377336], [-104.4021757, 32.8377373]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000046651e54bd195ac00def833d376b4040d69b0766bb195ac01ffe501f376b40404de60e51bb195ac05361c7da3a6b4040bdaf253fbd195ac0d611d1f93a6b404046651e54bd195ac00def833d376b4040",-104.40211930000001,32.837678475)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.5)
    s.roof_gable(U0,U1,OV-2.8,OV+2.8,EAVE-0.4,TOTAL-0.8,axis='u',over=0.4)
    s.win(F,0.30,1.15,0.2,2.8,'door')
    for t in (0.58,0.84): s.win(F,t,1.0,1.0,2.8)
    for t in (0.38,0.62): s.win(F,t,0.85,4.7,6.2)
    for t in (0.3,0.65):
        s.win(Rt,t,1.0,1.0,2.8); s.win(Bk,t,1.0,1.0,2.8)
    s.box(U0-0.55,U0,OV-1.1,OV+1.1,0.8,3.3,mat='wall')
    s.win(((U0-0.55,OV-1.1),(U0-0.55,OV+1.1)),0.5,1.15,1.15,2.8)
    s.box(U0,U0+3.6,V1,V1+1.7,0,0.3,mat='trim')
    s.box(U0,U0+3.6,V1,V1+1.85,2.9,3.2,mat='roof')
    for cu in (U0+0.4,U0+3.2): s.column(cu,V1+1.55,0.3,2.9,0.09)
    s.band(U0,U1,V0,V1,0.95,1.15,mat='trim',off=0.07)
    s.band(U0,U1,V0,V1,3.95,4.2,mat='roof',off=0.18)
    s.chimney(OU+2.2,OV-1.5,6.6,8.1,0.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories cross-gable from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
