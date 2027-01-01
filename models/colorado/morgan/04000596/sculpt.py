#!/usr/bin/env python3
"""Fort Morgan State Armory (04000596), 528 State St., Fort Morgan.
Evidence (text+photos): Rectangular approx 51x125ft 2-story tan/red brick armory, bowstring-truss roof behind front, recessed central bay raked parapet corbelled arches, 3 round-arch 9/9 2nd windows, battered towers, brick chimney. Photo1 viewed.
MATCH: candidate#0 score31.6 dist8.4m area543m2 name=None evidence=['dist 8.4m']; problem: assumptive nearest 8.4m. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 38.1m at 178.6deg, v depth 14.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='04000596'; NAME='Fort Morgan State Armory'; GERS='8b98d15b-3e51-4b2e-9659-f67354e97788'
ANG=178.6; EAVE=8.6; TOTAL=10.2; W=38.1; D=14.2
WALL=[0.72, 0.55, 0.4, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.79979585999999, 40.2536274)
FOOTPRINTS=[{"gersId":'8b98d15b-3e51-4b2e-9659-f67354e97788',"version":2,"outline":[[-103.7999734, 40.253682], [-103.7999775, 40.2535537], [-103.7995295, 40.2535455], [-103.7995255, 40.2536738], [-103.7999734, 40.253682]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000e0aaa1c332f359c0bccadaa6782044404b02d4d432f359c0d0a3987274204440fcabc77d2bf359c02446cf2d742044405bb4006d2bf359c0106d116278204440e0aaa1c332f359c0bccadaa678204440',-103.79979585999999,40.2536274)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.38,'arch')
        s.win(Bk,t,1.05,0.9,3.38,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,3.38,'arch'); s.win(Rt,t,1.0,0.9,3.38,'arch')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.9,7.38,'arch')
        s.win(Bk,t,1.05,4.9,7.38,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,4.9,7.38,'arch'); s.win(Rt,t,1.0,4.9,7.38,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.0,4.22,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(10.7,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.cyl(-1*2.6,D2+0.2,1.15,0,TOTAL+0.7,mat='wall',seg=8)  # flanking tower
    s.box(-1*2.6-1.2,-1*2.6+1.2,D2-0.9,D2+1.3,TOTAL+0.7,TOTAL+1.15,mat='trim')  # battlement cap
    s.cyl(1*2.6,D2+0.2,1.15,0,TOTAL+0.7,mat='wall',seg=8)  # flanking tower
    s.box(1*2.6-1.2,1*2.6+1.2,D2-0.9,D2+1.3,TOTAL+0.7,TOTAL+1.15,mat='trim')  # battlement cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 10.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
