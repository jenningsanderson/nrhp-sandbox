#!/usr/bin/env python3
"""South Park Community Church (77000382), 6th and Hathaway Sts., Fairplay, Colorado.
Evidence: Photos PDF viewed, Text PDF not digitized (photo-only): white board-and-batten Gothic church steep front gable, open belfry spire bell, lancet windows, small entry porch gable double doors, rose/round window gable.
MATCH: score90 point-in margin46; 82m2, huge school footprint rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 56.3deg, W=10.3m D=7.9m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77000382"; NAME='South Park Community Church'; GERS="e83f0f5c-698d-41f6-9e2a-62e48db54665"
ANG=56.3; EAVE=4.4; TOTAL=8.2; W=10.3; D=7.9; CU=-0.0; CV=0.0
WALL=[0.93, 0.91, 0.87, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-105.99966325,39.22467775)
FOOTPRINTS=[
 {'gersId': 'e83f0f5c-698d-41f6-9e2a-62e48db54665', 'version': 2, 'outline': [[-105.9997347, 39.2246587], [-105.9996579, 39.2246194], [-105.9995918, 39.2246968], [-105.9996686, 39.2247361], [-105.9997347, 39.2246587]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004A4B40A7FB7F5AC085A1C49DC19C434009EC2065FA7F5AC009861854C09C43406396E24FF97F5AC007C25FDDC29C4340A4F50192FA7F5AC084DD0B27C49C43404A4B40A7FB7F5AC085A1C49DC19C4340",-105.99966325,39.22467775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'gothic')
            s.win(Bk,t,1.05,h0,h1,'gothic')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'gothic')
            s.win(Rt,t,1.05,h0,h1,'gothic')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-0.7,CU+0.7,CV+D2-0.8,CV+D2+0.6,7.4,9.4,mat='trim')
    s.pyramid(CU,CV+D2-0.1,1.0,1.0,9.4,11.8)
    s.box(CU-1.5,CU+1.5,CV+D2,CV+D2+1.5,2.8,3.05,mat='roof')
    s.steps(F,0.5,w=2.2,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.37m below eave; spire form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
