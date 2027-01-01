#!/usr/bin/env python3
"""Sculpt Swink School (100011578), 321 Columbia Ave., Swink.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Swink School), footprint 18.8x13.0m and photo sheet where available. Inference flagged.
MATCH: score 90.0 dist 0.0m area 244m2 margin 57.0; chosen GERS e15f262f-266b-4f89-a223-3e0628046df4 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.8m at 0.0deg, v depth 13.0m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011578'; NAME='Swink School'; GERS='e15f262f-266b-4f89-a223-3e0628046df4'
ANG=0.0; EAVE=6.8; TOTAL=11.2; W=18.8; D=13.0
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-103.628211625,38.013658324999994)
FOOTPRINTS=[{"gersId":'e15f262f-266b-4f89-a223-3e0628046df4',"version":2,"outline":[[-103.6281352, 38.0137041], [-103.628323, 38.013704], [-103.628323, 38.0136178], [-103.6282929, 38.0136178], [-103.6282929, 38.0135933], [-103.6280954, 38.0135934], [-103.6280954, 38.0137181], [-103.6281352, 38.0137181], [-103.6281352, 38.0137041]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000da5dfb5d33e859c01aa9520ec1014340c614ac7136e859c085e97b0dc1014340c614ac7136e859c05dd2623abe014340c7736cf335e859c05dd2623abe014340c7736cf335e859c0ec78dd6cbd01434028710cb732e859c08138b46dbd01434028710cb732e859c07f6ec383c1014340da5dfb5d33e859c07f6ec383c1014340da5dfb5d33e859c01aa9520ec1014340',-103.628211625,38.013658324999994)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'rect')
    s.win(Bk,0.1,1.0,0.9,2.8,'rect')
    s.win(F,0.3,1.05,0.9,2.8,'rect')
    s.win(Bk,0.3,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.7,1.05,0.9,2.8,'rect')
    s.win(Bk,0.7,1.0,0.9,2.8,'rect')
    s.win(F,0.9,1.05,0.9,2.8,'rect')
    s.win(Bk,0.9,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.1,1.05,4.05,5.95,'rect')
    s.win(Bk,0.1,1.0,4.05,5.95,'rect')
    s.win(F,0.3,1.05,4.05,5.95,'rect')
    s.win(Bk,0.3,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.7,1.05,4.05,5.95,'rect')
    s.win(Bk,0.7,1.0,4.05,5.95,'rect')
    s.win(F,0.9,1.05,4.05,5.95,'rect')
    s.win(Bk,0.9,1.0,4.05,5.95,'rect')
    s.win(Lf,0.125,1.0,4.05,5.95,'rect'); s.win(Rt,0.125,1.0,4.05,5.95,'rect')
    s.win(Lf,0.375,1.0,4.05,5.95,'rect'); s.win(Rt,0.375,1.0,4.05,5.95,'rect')
    s.win(Lf,0.625,1.0,4.05,5.95,'rect'); s.win(Rt,0.625,1.0,4.05,5.95,'rect')
    s.win(Lf,0.875,1.0,4.05,5.95,'rect'); s.win(Rt,0.875,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(5.3,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
