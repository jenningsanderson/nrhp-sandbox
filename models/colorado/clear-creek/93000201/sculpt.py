#!/usr/bin/env python3
"""Sculpt Peck House (93000201), 83 Sunny Ave., Empire.
Evidence (text+photos): Some areas of the site have been graded and store terrace walls built. The original house is a two-story, four room structure with front gable. This section is a two-story, frame building with a rectangular plan, side gables, and a large veranda along the south and east sides. There is a random rubble stone foundation under the entire building, and the roof is now covered with asphalt shingles. It is an end-gabled structure built with vertical board siding and a wood shingle roof. Original 1862 House: This is a small two-story, front gabled, rectangular structure 15 feet by approximately 30 feet.
MATCH: score 16.1 dist 23.9m area 89m2 margin 7.4; chosen GERS 46818dba-c786-4591-8325-417e57e2d53b v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.1m at 82.9deg, v depth 5.9m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; long house/hotel porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='93000201'; NAME='Peck House'; GERS='46818dba-c786-4591-8325-417e57e2d53b'
ANG=82.9; EAVE=6.8; TOTAL=8.8; W=15.1; D=5.9
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.68339166666668,39.762751083333335)
FOOTPRINTS=[{"gersId":'46818dba-c786-4591-8325-417e57e2d53b',"version":4,"outline":[[-105.6834324, 39.7626979], [-105.6834099, 39.7626958], [-105.683406, 39.7627201], [-105.6833558, 39.7627154], [-105.6833366, 39.7628352], [-105.6834093, 39.7628421], [-105.6834324, 39.7626979]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000b7c13f5bbd6b5ac02b9db415a0e14340cf90e0fcbc6b5ac0f6e51604a0e14340f9f884ecbc6b5ac03dc0eecfa0e143400b22f719bc6b5ac0e99381a8a0e143403b4a6fc9bb6b5ac06a1e7695a4e1434010525cfabc6b5ac088c157cfa4e14340b7c13f5bbd6b5ac02b9db415a0e14340',-105.68339166666668,39.762751083333335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.125,1.05,4.05,5.95,'rect')
    s.win(Bk,0.125,1.0,4.05,5.95,'rect')
    s.win(F,0.375,1.05,4.05,5.95,'rect')
    s.win(Bk,0.375,1.0,4.05,5.95,'rect')
    s.win(F,0.625,1.05,4.05,5.95,'rect')
    s.win(Bk,0.625,1.0,4.05,5.95,'rect')
    s.win(F,0.875,1.05,4.05,5.95,'rect')
    s.win(Bk,0.875,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-4.15,D2),(4.15,D2),(4.15,D2+1.9),(-4.15,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-4.15,D2),(4.15,D2),(4.15,D2+1.9),(-4.15,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.9,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.9,D2+1.65,0.45,2.95,0.12)
    s.chimney(4.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-3.8,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(3.8,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
