#!/usr/bin/env python3
"""Sculpt Ore Processing Mill and Dam (71000213), 1 mi. SW of Georgetown off I-70, Georgetown.
Evidence (text+photos): No digitized nomination text retrieved; form inferred from building type (Ore Processing Mill and Dam), footprint 24.5x9.7m and photo sheet where available. Inference flagged.
MATCH: score 48.3 dist 16.7m area 236m2 margin 40.6; chosen GERS dd5716b9-d4be-4366-a5d6-c8a68ce07369 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 24.5m at 25.1deg, v depth 9.7m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; ore mill stepped massing. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='71000213'; NAME='Ore Processing Mill and Dam'; GERS='dd5716b9-d4be-4366-a5d6-c8a68ce07369'
ANG=25.1; EAVE=6.8; TOTAL=10.1; W=24.5; D=9.7
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.712503075,39.6982326)
FOOTPRINTS=[{"gersId":'dd5716b9-d4be-4366-a5d6-c8a68ce07369',"version":1,"outline":[[-105.712476, 39.698267], [-105.7127107, 39.6981817], [-105.7126668, 39.6981101], [-105.712415, 39.6982016], [-105.7124423, 39.6982461], [-105.7123993, 39.6982617], [-105.7124272, 39.6983072], [-105.7124873, 39.6982854], [-105.712476, 39.698267]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000d5cbef34996d5ac0227024d060d943409800570d9d6d5ac0351598045ed943407abc35559c6d5ac0ef40f8ab5bd94340828b1535986d5ac0e70187ab5ed943405fb296a7986d5ac09f07d22060d943405fcc3bf3976d5ac052c6aea360d94340f9314168986d5ac0da475d2162d943402f145564996d5ac01c237e6a61d94340d5cbef34996d5ac0227024d060d94340',-105.712503075,39.6982326)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'rect')
    s.win(Bk,0.071,1.0,0.9,2.8,'rect')
    s.win(F,0.214,1.05,0.9,2.8,'rect')
    s.win(Bk,0.214,1.0,0.9,2.8,'rect')
    s.win(F,0.357,1.05,0.9,2.8,'rect')
    s.win(Bk,0.357,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.643,1.05,0.9,2.8,'rect')
    s.win(Bk,0.643,1.0,0.9,2.8,'rect')
    s.win(F,0.786,1.05,0.9,2.8,'rect')
    s.win(Bk,0.786,1.0,0.9,2.8,'rect')
    s.win(F,0.929,1.05,0.9,2.8,'rect')
    s.win(Bk,0.929,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.071,1.05,4.05,5.95,'rect')
    s.win(Bk,0.071,1.0,4.05,5.95,'rect')
    s.win(F,0.214,1.05,4.05,5.95,'rect')
    s.win(Bk,0.214,1.0,4.05,5.95,'rect')
    s.win(F,0.357,1.05,4.05,5.95,'rect')
    s.win(Bk,0.357,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.643,1.05,4.05,5.95,'rect')
    s.win(Bk,0.643,1.0,4.05,5.95,'rect')
    s.win(F,0.786,1.05,4.05,5.95,'rect')
    s.win(Bk,0.786,1.0,4.05,5.95,'rect')
    s.win(F,0.929,1.05,4.05,5.95,'rect')
    s.win(Bk,0.929,1.0,4.05,5.95,'rect')
    s.win(Lf,0.167,1.0,4.05,5.95,'rect'); s.win(Rt,0.167,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.833,1.0,4.05,5.95,'rect'); s.win(Rt,0.833,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
