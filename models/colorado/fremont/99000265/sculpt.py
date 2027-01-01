#!/usr/bin/env python3
"""Sculpt Colorado Women's Prison (99000265), 201 N. 1st St., Canon City.
Evidence (text+photos): Stone walls mark the perimeter of the property. On the west is the 20-foot high stone wall built in 1895 that forms the eastern boundary of the Penitentiary. Guard Tower #6 rises above this wall at the southwest corner. These lower walls consist of rough-cut, irregularly coursed stone capped with concrete and topped with a chain link fence. Two large (four-foot square and twenty-two feet high) gate posts mark an oblique entrance at the southeast corner of the yard. The north pillar has a cast concrete plaque reading Erected 1935, Roy Best, Warden. The southern wall is broken by two other entrances~an original wire gate near the foot of Tower #6 and a steel turnstile gate midway.
MATCH: score 90.0 dist 0.0m area 603m2 margin 86.5; chosen GERS 750fb361-7adc-4986-9162-1686d1d730f1 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 42.4m at 121.1deg, v depth 14.2m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, concrete/brick; prison block, exterior stair. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99000265'; NAME="Colorado Women's Prison"; GERS='750fb361-7adc-4986-9162-1686d1d730f1'
ANG=121.1; EAVE=6.8; TOTAL=11.6; W=42.4; D=14.2
WALL=[0.7, 0.6, 0.5, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='concrete/brick'
ANCHOR=(-105.247077625,38.439254725)
FOOTPRINTS=[{"gersId":'750fb361-7adc-4986-9162-1686d1d730f1',"version":2,"outline":[[-105.2470502, 38.4392398], [-105.2472508, 38.4395006], [-105.2473633, 38.4394506], [-105.2470762, 38.4390748], [-105.2469668, 38.4391268], [-105.2469607, 38.4391889], [-105.24695, 38.439194], [-105.247003, 38.4392623], [-105.2470502, 38.4392398]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000195ea4abcf4f5ac0010d8002393843403bfa04f5d24f5ac044c93f8e41384340c3eee0ccd44f5ac0929ad1ea3f384340ada7b118d04f5ac0b63f619a33384340a84cd64dce4f5ac00866964e353843406d794034ce4f5ac01322855737384340d26f5f07ce4f5ac0ba4c4d8237384340e4c0abe5ce4f5ac0d16e3ebf39384340195ea4abcf4f5ac0010d800239384340',-105.247077625,38.439254725)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'rect')
    s.win(Bk,0.056,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.278,1.05,0.9,2.8,'rect')
    s.win(Bk,0.278,1.0,0.9,2.8,'rect')
    s.win(F,0.389,1.05,0.9,2.8,'rect')
    s.win(Bk,0.389,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.611,1.05,0.9,2.8,'rect')
    s.win(Bk,0.611,1.0,0.9,2.8,'rect')
    s.win(F,0.722,1.05,0.9,2.8,'rect')
    s.win(Bk,0.722,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.944,1.05,0.9,2.8,'rect')
    s.win(Bk,0.944,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.056,1.05,4.05,5.95,'rect')
    s.win(Bk,0.056,1.0,4.05,5.95,'rect')
    s.win(F,0.167,1.05,4.05,5.95,'rect')
    s.win(Bk,0.167,1.0,4.05,5.95,'rect')
    s.win(F,0.278,1.05,4.05,5.95,'rect')
    s.win(Bk,0.278,1.0,4.05,5.95,'rect')
    s.win(F,0.389,1.05,4.05,5.95,'rect')
    s.win(Bk,0.389,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.611,1.05,4.05,5.95,'rect')
    s.win(Bk,0.611,1.0,4.05,5.95,'rect')
    s.win(F,0.722,1.05,4.05,5.95,'rect')
    s.win(Bk,0.722,1.0,4.05,5.95,'rect')
    s.win(F,0.833,1.05,4.05,5.95,'rect')
    s.win(Bk,0.833,1.0,4.05,5.95,'rect')
    s.win(F,0.944,1.05,4.05,5.95,'rect')
    s.win(Bk,0.944,1.0,4.05,5.95,'rect')
    s.win(Lf,0.125,1.0,4.05,5.95,'rect'); s.win(Rt,0.125,1.0,4.05,5.95,'rect')
    s.win(Lf,0.375,1.0,4.05,5.95,'rect'); s.win(Rt,0.375,1.0,4.05,5.95,'rect')
    s.win(Lf,0.625,1.0,4.05,5.95,'rect'); s.win(Rt,0.625,1.0,4.05,5.95,'rect')
    s.win(Lf,0.875,1.0,4.05,5.95,'rect'); s.win(Rt,0.875,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-11.65,D2),(11.65,D2),(11.65,D2+1.9),(-11.65,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-11.65,D2),(11.65,D2),(11.65,D2+1.9),(-11.65,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-11.4,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(11.4,D2+1.65,0.45,2.95,0.12)
    s.chimney(11.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
