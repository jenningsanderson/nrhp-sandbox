#!/usr/bin/env python3
"""Sculpt Glen Grove School (74000576), N of Palmer Lake off Perry Park Rd., Palmer Lake.
Evidence (text+photos): The school building is rectangular in plan with a center door on the gable facade. A brick chimney is mounted on the far gable and the general construction of the building is white clapboard in the plains town tradition.
MATCH: score 18.9 dist 21.1m area 144m2 margin 18.9; chosen GERS 15dc3f2a-dbd2-491f-a788-6f0a0354bd01 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.4m at 179.5deg, v depth 13.9m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; one-room school, chimney. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74000576'; NAME='Glen Grove School'; GERS='15dc3f2a-dbd2-491f-a788-6f0a0354bd01'
ANG=179.5; EAVE=3.6; TOTAL=7.1; W=10.4; D=13.9
WALL=[0.8, 0.75, 0.66, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-104.95089909166667,39.26077443333333)
FOOTPRINTS=[{"gersId":'15dc3f2a-dbd2-491f-a788-6f0a0354bd01',"version":1,"outline":[[-104.9509557, 39.2608002], [-104.9509603, 39.2608002], [-104.9509608, 39.2607501], [-104.9509563, 39.2607501], [-104.9509567, 39.2607098], [-104.950843, 39.2607091], [-104.9508425, 39.2607496], [-104.9508377, 39.2607496], [-104.9508372, 39.2607997], [-104.950842, 39.2607997], [-104.9508416, 39.2608372], [-104.9509553, 39.2608379], [-104.9509557, 39.2608002]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000077dc4b75dc3c5ac027e5a4e661a14340d7129788dc3c5ac027e5a4e661a14340cbf1af8adc3c5ac0e1f65f4260a14340361bd077dc3c5ac0e1f65f4260a14340609a7d79dc3c5ac0945f50f05ea143405b28999cda3c5ac0822271ea5ea143406649809ada3c5ac0f8382e3e60a1434072535e86da3c5ac0f8382e3e60a143407e744584da3c5ac03f2773e261a14340726a6798da3c5ac03f2773e261a1434049ebb996da3c5ac044ca051d63a143404e5d9e73dc3c5ac05607e52263a1434077dc4b75dc3c5ac027e5a4e661a14340',-104.95089909166667,39.26077443333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(2.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
