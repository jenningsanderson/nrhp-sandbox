#!/usr/bin/env python3
"""District No. 48 School (96001612), off Co. Hwy. 6, approximately 1 mi. S of US 12, Collinwood Township, Dassel.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Greek Revival one-room school c.1870, wood weatherboard, brick foundation, front gable with round vent, central front door flanked by tall windows, side windows (3+ door on photographed side), small belfry with arched openings and pyramidal/asphalt roof at front ridge, brick chimney rear slope, entry steps/ramp. Photo viewed; continuation text sparse in OCR.
MATCH: Candidate score40 dist0 area112m2, margin40; 13.8x9.8m outline fits one-room school. Identity confident.
Frame: u width 8.55m at 84.2deg, v depth 13.02m, front facade at +v, centre offset (-0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001612"; NAME='District No. 48 School'; GERS="af21b85d-ee2f-4e69-9071-7484780e06be"
ANG=84.2; EAVE=3.9; TOTAL=7.2; W=8.55; D=13.02; CU=-0.0; CV=-0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-94.261040875,45.064983225)
FOOTPRINTS=[{'gersId': 'af21b85d-ee2f-4e69-9071-7484780e06be', 'version': 4, 'outline': [[-94.260953, 45.0650157], [-94.2611176, 45.0650276], [-94.2611287, 45.0649508], [-94.2609642, 45.0649388], [-94.260953, 45.0650157]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c2323674b39057c0ff9c386f528846403e1a9826b69057c02fab0bd35288464002a32655b69057c0adeccc4e50884640511b30a3b39057c0e91e23ea4f884640c2323674b39057c0ff9c386f52884640",-94.261040875,45.064983225)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.5,1.1,0.25,2.6,'door'); s.win(F,0.2,1.0,1.0,2.9); s.win(F,0.8,1.0,1.0,2.9)
    for t in (0.22,0.5,0.78): s.win(Lf,t,1.0,1.0,2.9); s.win(Rt,t,1.0,1.0,2.9)
    # Stage 3: materials/refinement
    s.win(F,0.5,0.65,4.9,5.6,'disc')
    s.box(-0.65,0.65,D2-1.7,D2-0.4,6.5,7.9,mat='wall'); s.pyramid(0,D2-1.05,0.85,0.85,7.9,8.9)
    s.win(((-0.65,D2-0.39),(0.65,D2-0.39)),0.5,0.6,7.0,7.8,'arch')
    s.chimney(1.8,-D2+2.2,5.8,7.8,0.6); s.steps(F,0.5,w=1.8,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,3.65,3.9,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 7.2m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
