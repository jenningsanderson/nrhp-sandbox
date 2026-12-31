#!/usr/bin/env python3
"""Strawberry School (05000422), 9318 Fossil Creek Rd., approx. 1.5 mi. W of AZ 87/260, Strawberry.
Evidence: 1885 one-room log schoolhouse 30x20 ft, sandstone foundation, medium-pitch gable shake roof, double-hung windows, single door, iron bell in frame cradle at gable end above entry (no tower), later 8x24 ft front porch with rustic pole railing. Photos viewed.
MATCH: Rejected nearer unnamed footprints; named 'Strawberry Schoolhouse' 38.6m, area 85.1m2 matches 30x20ft+porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.1m at 162.5deg, v depth 11.9m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05000422"; NAME="Strawberry School"; GERS="4f4b51f6-66b5-4299-99d9-e764ad8cfaa3"
ANG=162.5; EAVE=2.9; TOTAL=4.6; W=7.1; D=11.9
WALL=[0.34, 0.24, 0.15, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.25, 0.18, 0.12, 1]; TEXTURE="log"
ANCHOR=(-111.5193684,34.40598595)
FOOTPRINTS=[{'gersId':'4f4b51f6-66b5-4299-99d9-e764ad8cfaa3','version':2,'outline':[[-111.5193861, 34.4060469], [-111.519425, 34.4059441], [-111.5193507, 34.405925], [-111.5193118, 34.4060278], [-111.5193861, 34.4060469]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cf5f329f3de15bc033124658f933414063ee5a423ee15bc088c0ecf9f5334140e7e9b70a3de15bc07dd0b359f5334140525b8f673ce15bc027220db8f8334140cf5f329f3de15bc033124658f9334140",-111.5193684,34.40598595)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: single-door dark log schoolhouse, stovepipe not masonry chimney
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    for h in (0.55,1.1,1.65,2.2):
        s.band(-W2,W2,-D2,D2,h,h+0.1,mat='accent',off=0.045)  # horizontal logs
    s.band(-W2,W2,-D2,D2,0,0.4,mat='trim',off=0.07)  # sandstone foundation
    s.win(F,0.5,1.1,0.12,2.45,'door')  # single door
    s.win(F,0.16,0.8,1.0,2.3,'rect'); s.win(F,0.84,0.8,1.0,2.3,'rect')
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.95,0.95,2.35,'rect'); s.win(Rt,t,0.95,0.95,2.35,'rect')
    s.box(-W2*0.85,W2*0.85,D2,D2+1.9,0.12,0.3,mat='trim')
    s.roof_shed_v(-W2*0.9,W2*0.9,D2-0.1,D2+2.05,3.05,2.8,over=0.1)
    [s.column(u,D2+1.75,0.3,2.8,0.07) for u in (-W2*0.8,-W2*0.27,W2*0.27,W2*0.8)]
    s.rail(((-W2*0.85,D2+1.82),(W2*0.85,D2+1.82)),0.3,1.05,n=9)  # rustic pole railing
    s.box(-0.55,0.55,D2-0.15,D2+0.15,TOTAL-0.5,TOTAL+0.55,mat='trim')  # bell frame, no tower
    s.cone(0,D2,0.32,TOTAL-0.35,TOTAL+0.22,mat='accent',seg=8)
    s.cyl(W2*0.45,-1.5,TOTAL-0.7,TOTAL+0.55,0.09,mat='accent',seg=8)  # small stovepipe
    s.steps(F,0.5,w=1.5,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
