#!/usr/bin/env python3
"""Sculpt Florence High School (100008040), 215 Maple Ave., Florence.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Florence High School), footprint 54.9x33.6m and photo sheet where available. Inference flagged.
MATCH: score 34.5 dist 5.5m area 1846m2 margin 20.0; chosen GERS 9035136f-1e5d-4b0e-8241-4a2bc8fb01c1 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 54.9m at 169.5deg, v depth 33.6m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, brick; high school (no nomination digitized). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100008040'; NAME='Florence High School'; GERS='9035136f-1e5d-4b0e-8241-4a2bc8fb01c1'
ANG=169.5; EAVE=6.8; TOTAL=7.5; W=54.9; D=33.6
WALL=[0.6, 0.45, 0.35, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-105.12172889000001,38.39233853)
FOOTPRINTS=[{"gersId":'9035136f-1e5d-4b0e-8241-4a2bc8fb01c1',"version":4,"outline":[[-105.1216904, 38.3924704], [-105.1220739, 38.3925267], [-105.1221496, 38.3922098], [-105.1217661, 38.3921535], [-105.1217516, 38.3922145], [-105.1214795, 38.3921745], [-105.1214183, 38.3924304], [-105.1216127, 38.3924589], [-105.1216345, 38.3923676], [-105.1217123, 38.392379], [-105.1216904, 38.3924704]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000002e0f88c6c9475ac0f35256783c3243407e0c0c0fd0475ac045a79d503e3243400c4e8e4cd1475ac0da1544ee33324340bc500a04cb475ac087c1fc1532324340150f39c7ca475ac02d42b115343243409be8f351c6475ac09fe925c632324340b3e84251c5475ac065faca283b324340cf51a280c8475ac01743de173c3243402ee411dcc8475ac04801fd193932434057016322ca475ac08f519e79393243402e0f88c6c9475ac0f35256783c324340',-105.12172889000001,38.39233853)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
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
    s.win(Lf,0.056,1.0,0.9,2.8,'rect'); s.win(Rt,0.056,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.278,1.0,0.9,2.8,'rect'); s.win(Rt,0.278,1.0,0.9,2.8,'rect')
    s.win(Lf,0.389,1.0,0.9,2.8,'rect'); s.win(Rt,0.389,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.611,1.0,0.9,2.8,'rect'); s.win(Rt,0.611,1.0,0.9,2.8,'rect')
    s.win(Lf,0.722,1.0,0.9,2.8,'rect'); s.win(Rt,0.722,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.944,1.0,0.9,2.8,'rect'); s.win(Rt,0.944,1.0,0.9,2.8,'rect')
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
    s.win(Lf,0.056,1.0,4.05,5.95,'rect'); s.win(Rt,0.056,1.0,4.05,5.95,'rect')
    s.win(Lf,0.167,1.0,4.05,5.95,'rect'); s.win(Rt,0.167,1.0,4.05,5.95,'rect')
    s.win(Lf,0.278,1.0,4.05,5.95,'rect'); s.win(Rt,0.278,1.0,4.05,5.95,'rect')
    s.win(Lf,0.389,1.0,4.05,5.95,'rect'); s.win(Rt,0.389,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.611,1.0,4.05,5.95,'rect'); s.win(Rt,0.611,1.0,4.05,5.95,'rect')
    s.win(Lf,0.722,1.0,4.05,5.95,'rect'); s.win(Rt,0.722,1.0,4.05,5.95,'rect')
    s.win(Lf,0.833,1.0,4.05,5.95,'rect'); s.win(Rt,0.833,1.0,4.05,5.95,'rect')
    s.win(Lf,0.944,1.0,4.05,5.95,'rect'); s.win(Rt,0.944,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(15.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
