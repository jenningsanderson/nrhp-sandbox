#!/usr/bin/env python3
"""Limon Railroad Depot (03000038), 897 First St., Limon.
Evidence (text+photos): Wood-frame I-plan depot approx 30x120ft 1-story, concrete foundation 44in brick veneer water table, hipped flared-eave green asphalt roof pyramidal ends, brick chimney+flues, 5-sided agent bay, irregular fenestration. Photo1 viewed: long low depot.
MATCH: candidate#0 score51.0 dist2.4m area363m2 name=Chicago & Rock Island Depot evidence=['dist 2.4m', "name-sim 0.53 'Chicago & Rock Island Depot'"]; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 34.2m at 10.5deg, v depth 11.6m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03000038'; NAME='Limon Railroad Depot'; GERS='bce2cb64-65a7-4b7d-a9cd-f669ca86e07d'
ANG=10.5; EAVE=3.8; TOTAL=5.8; W=34.2; D=11.6
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.25, 0.4, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/brick'
ANCHOR=(-103.6877721, 39.26021185)
FOOTPRINTS=[{"gersId":'bce2cb64-65a7-4b7d-a9cd-f669ca86e07d',"version":2,"outline":[[-103.6878345, 39.2602342], [-103.6879462, 39.2602154], [-103.6879197, 39.2601212], [-103.6875356, 39.260186], [-103.6875621, 39.2602801], [-103.6878345, 39.2602342]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000dfa3fe7a05ec59c07e26b15a4fa14340149a7f4f07ec59c03175fcbc4ea143408b7159e006ec59c0867fc7a64ba143407d35519500ec59c043705cc64da14340055e770401ec59c05aa6badb50a14340dfa3fe7a05ec59c07e26b15a4fa14340',-103.6877721,39.26021185)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.2,over=0.45)
    # Stage 2: openings/features
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,2.88,'rect')
        s.win(Bk,t,1.05,0.9,2.88,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,2.88,'rect'); s.win(Rt,t,1.0,0.9,2.88,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(9.6,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-10.9,10.9,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-9.6,D2+2.1,0,3.0,0.13); s.column(9.6,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
