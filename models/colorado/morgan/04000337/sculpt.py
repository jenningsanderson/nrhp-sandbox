#!/usr/bin/env python3
"""Trail School, Old (04000337), 421 High St., Wiggins.
Evidence (text+photos): Rectangular 20x24ft school projecting front-gable vestibule, concrete/cinderblock foundation, horizontal wood drop siding, 1/1 sash, brick ridge chimney, glazed vestibule door stoop, gable sign. Photo1 viewed: white schoolhouse. REJECT top long 83m2 candidate; 64m2 candidate size fits.
MATCH: candidate#1 score26.8 dist13.2m area64m2 name=None evidence=['dist 13.2m']; problem: reassigned by size; assumptive 13.2m. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 7.3m at 0.4deg, v depth 6.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='04000337'; NAME='Trail School, Old'; GERS='9a689212-281a-4967-a4a1-2ff7fe5d24d0'
ANG=0.4; EAVE=3.4; TOTAL=5.4; W=7.3; D=6.1
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.45, 0.4, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-104.0723117, 40.2259341)
FOOTPRINTS=[{"gersId":'9a689212-281a-4967-a4a1-2ff7fe5d24d0',"version":1,"outline":[[-104.0722723, 40.2259616], [-104.0723713, 40.2259612], [-104.0723708, 40.2258928], [-104.0722718, 40.2258933], [-104.0722723, 40.2259616]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000073aff1ba0045ac06f13494fec1c4440d1aa3bbba1045ac01c15ee4bec1c4440ddcb22b9a1045ac07033260eea1c4440135be619a0045ac059f15712ea1c4440073aff1ba0045ac06f13494fec1c4440',-104.0723117,40.2259341)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.25, 0.75]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,2.64,'rect')
        s.win(Bk,t,1.05,0.9,2.64,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,2.64,'rect'); s.win(Rt,t,1.0,0.9,2.64,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(2.0,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-W2,W2,D2,D2+2.1,2.95,3.18,mat='roof')  # porch roof
    s.box(-W2,W2,D2,D2+2.1,0.28,0.5,mat='trim')  # porch deck
    s.column(-3.0,D2+1.85,0.5,2.95,0.12)
    s.column(-1.8,D2+1.85,0.5,2.95,0.12)
    s.column(-0.6,D2+1.85,0.5,2.95,0.12)
    s.column(0.6,D2+1.85,0.5,2.95,0.12)
    s.column(1.8,D2+1.85,0.5,2.95,0.12)
    s.column(3.0,D2+1.85,0.5,2.95,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
