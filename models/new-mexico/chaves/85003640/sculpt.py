#!/usr/bin/env python3
"""Slaughter--Hill Ranch (85003640), 1601 E. Second St., Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (south elevation). Slaughter-Hill Ranch single-room homestead 1.5 stories hand-hewn horizontal logs dovetail joints, stone foundation, side-gabled wood shingle roof, viga/board ceiling loft reached through opening high on east elevation, single door south facade — only openings. Photo: log gable end, loft opening, later plastered building east close (not modelled).
MATCH: Score 38.8 (>=34), 121m2 ML footprint 1.2m from point, 12.5x9.7m converging with log homestead. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 12.0x9.2m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003640"; NAME='Slaughter--Hill Ranch'; GERS="47416b0f-282d-4df1-8e1f-393d7ea1ca41"
ANG=180; EAVE=3.4; TOTAL=5.9; W=12.0; D=9.2
OU=0.0; OV=0.0
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.52, 0.44, 0.36, 1]; ACCENT=[0.34, 0.26, 0.2, 1]; TEXTURE="board"
ANCHOR=(-104.4969151,33.397992275)
FOOTPRINTS=[
 {'gersId': '47416b0f-282d-4df1-8e1f-393d7ea1ca41', 'version': 4, 'outline': [[-104.4968616, 33.398048], [-104.4969662, 33.3980496], [-104.4969686, 33.3979365], [-104.496864, 33.397935]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d9a89894cc1f5ac07e1ea33cf3b24040ea0d524bce1f5ac0cb170f4af3b24040e4086355ce1f5ac03eb14e95efb24040d3a3a99ecc1f5ac08577b988efb24040d9a89894cc1f5ac07e1ea33cf3b24040",-104.4969151,33.397992275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.win(F,0.5,1.1,0.15,2.6,'door')
    s.win(Rt,0.5,0.95,3.9,5.0)
    for h in (0.7,1.4,2.1,2.8): s.band(U0,U1,V0,V1,h,h+0.12,mat='accent',off=0.05)
    s.band(U0,U1,V0,V1,0,0.4,mat='trim',off=0.07)
    for cu,cv in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)):
        s.box(cu-0.16,cu+0.16,cv-0.16,cv+0.16,0,EAVE,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories side-gable from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
