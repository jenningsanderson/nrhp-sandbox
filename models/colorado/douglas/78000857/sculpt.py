#!/usr/bin/env python3
"""Sculpt Indian Park School (78000857), 10 mi. (16 km) W of Sedalia on CO 67, Sedalia.
Evidence (text+photos): TOWN STATE Denver Colorado DESCRIPTION CONDITION CHECK ONE CHECK ONE —EXCELLENT —DETERIORATED X.UNALTERED ^.ORIGINAL SITE JS3OOD _RUINS _ALTERED —MOVED —FAIR _UNEXPOSED DATE________ DESCRIBE THE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE The Indian Park School is a single story one room frame structure topped by a steep gabled roof. The windows throughout are rectangular 4x4 double hung set in a plain wooden frame. At times there were as many as twenty children attending school at Indian Park.„Children came to school from Pine Creek Store area (now known as Sprucewood Inn), roughly 3% miles southwest of the schoolhouse.
MATCH: score 27.8 dist 12.2m area 47m2 margin 27.8; chosen GERS a3b6b265-8564-41dc-a078-6f33a4a84e17 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 8.4m at 36.0deg, v depth 5.6m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; one-room school. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78000857'; NAME='Indian Park School'; GERS='a3b6b265-8564-41dc-a078-6f33a4a84e17'
ANG=36.0; EAVE=3.6; TOTAL=5.5; W=8.4; D=5.6
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.08164239999999,39.380280875000004)
FOOTPRINTS=[{"gersId":'a3b6b265-8564-41dc-a078-6f33a4a84e17',"version":4,"outline":[[-105.0815839, 39.3802828], [-105.0816223, 39.3803234], [-105.0817009, 39.3802789], [-105.0816625, 39.3802384], [-105.0815839, 39.3802828]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005498adab38455ac09c9d561badb04340f547bd4c39455ac0a773ea6faeb04340716369963a455ac0ef6d9ffaacb04340d0b359f539455ac07957e2a6abb043405498adab38455ac09c9d561badb04340',-105.08164239999999,39.380280875000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(2.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
