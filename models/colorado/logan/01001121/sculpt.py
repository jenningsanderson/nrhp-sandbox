#!/usr/bin/env python3
"""Sterling Public Library (01001121), 210 S. 4th St., Sterling.
Evidence (text+photos): Classical 1-story+raised basement library approx 61x31ft, two-tone brick dark basement tan main, hipped asphalt roof central cross-gable pedimented entry, boxed eaves modillion cornice, 3 entrances. Photo1 viewed (trees).
MATCH: candidate#0 score26.8 dist13.2m area252m2 name=None evidence=['dist 13.2m']; problem: assumptive nearest 13.2m; footprint larger/L-shaped vs text rectangle. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.6m at 101.6deg, v depth 9.4m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01001121'; NAME='Sterling Public Library'; GERS='75124251-4858-47ca-8871-6d5411784b6d'
ANG=101.6; EAVE=4.8; TOTAL=7.0; W=18.6; D=9.4
WALL=[0.75, 0.6, 0.42, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.21126784444444, 40.62319338888889)
FOOTPRINTS=[{"gersId":'75124251-4858-47ca-8871-6d5411784b6d',"version":4,"outline":[[-103.2111578, 40.6231364], [-103.2112047, 40.6233071], [-103.211329, 40.6232874], [-103.2113173, 40.6232445], [-103.2113625, 40.6232373], [-103.2113336, 40.623132], [-103.211277, 40.6231409], [-103.2112709, 40.6231185], [-103.2111578, 40.6231364]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e652019c83cd59c03d79fdeec24f4440bcd0b76084cd59c0abeeec86c84f444092ec116a86cd59c02381abe1c74f44400f25ff3886cd59c0b874cc79c64f4440744694f686cd59c0dc92663dc64f4440f1225d7d86cd59c0a88b14cac24f44406859f78f85cd59c06726bd14c34f44402d86617685cd59c02b84d558c24f4440e652019c83cd59c03d79fdeec24f4440',-103.21126784444444,40.62319338888889)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.6,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.5,'rect')
        s.win(Bk,t,1.05,0.9,3.5,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,3.5,'rect'); s.win(Rt,t,1.0,0.9,3.5,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(5.2,0,EAVE-0.4,TOTAL+0.9,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
