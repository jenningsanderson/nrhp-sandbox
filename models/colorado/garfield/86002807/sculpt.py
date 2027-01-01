#!/usr/bin/env python3
"""Sculpt Taylor, Edward T., House (86002807), 903 Bennett Ave., Glenwood Springs.
Evidence (text+photos): The rectangular frame block is capped by a deeply overhanging hipped roof, supported by brackets. A large dormer is set into each of the four gables. The building rests on a rusticated stone foundation, interrupted on the front by frame grills. Among the major stylistic features of the facade is a prominent one-story Colonial Revival porch with denticulated cornice and a central projecting gable. The porch, supported by ..Doric columns, extends: across the full length of the front (east) elevation. Steps lead up to the porch from the east side as well as from the front of the house.
MATCH: score 31.5 dist 8.5m area 265m2 margin 17.5; chosen GERS 6972ead8-38de-4ca1-bb45-cfc9afc3a6a1 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.9m at 0.0deg, v depth 13.9m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, wood; full porch with pediment. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86002807'; NAME='Taylor, Edward T., House'; GERS='6972ead8-38de-4ca1-bb45-cfc9afc3a6a1'
ANG=0.0; EAVE=6.8; TOTAL=11.0; W=18.9; D=13.9
WALL=[0.4, 0.3, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.32200900000001,39.545112)
FOOTPRINTS=[{"gersId":'6972ead8-38de-4ca1-bb45-cfc9afc3a6a1',"version":2,"outline":[[-107.321899, 39.545175], [-107.322119, 39.545175], [-107.322119, 39.545049], [-107.321899, 39.545049], [-107.321899, 39.545175]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005e6743fe99d45ac064cc5d4bc8c54340e59a02999dd45ac064cc5d4bc8c54340e59a02999dd45ac0d7db662ac4c543405e6743fe99d45ac0d7db662ac4c543405e6743fe99d45ac064cc5d4bc8c54340',-107.32200900000001,39.545112)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.4,over=0.45)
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
    s.prism([(-5.2,D2),(5.2,D2),(5.2,D2+1.9),(-5.2,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.2,D2),(5.2,D2),(5.2,D2+1.9),(-5.2,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.95,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.95,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.3,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-4.7,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(4.7,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
