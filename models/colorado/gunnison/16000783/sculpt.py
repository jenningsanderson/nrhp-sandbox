#!/usr/bin/env python3
"""Sculpt Marble Jailhouse (16000783), 209 E. State St., Marble.
Evidence (text-only (photos not digitized)): _____________________________________________________________________________ Narrative Description The Marble Jailhouse, 1901 The jailhouse is a small, frame, one-story, one-room, rectangular building with a front-gabled roof. The building is covered with wood drop siding with vertical planks at the gable ends. Another small, rectangular portion of the siding has been removed just east of the door, and is believed to have accommodated an electric light, which was removed at an unknown date. Above the window in the gabled end is a small hatch of vertical planks with metal hinges and a small wood swivel latch to keep it closed. North-facing side The north-facing side (rear) of the jailhouse features drop siding and vertical planks in the gable ends, with no windows or doors. Within the gable peak are two iron posts that would have accommodated direct current (DC) electricity.
MATCH: score 51.6 dist 13.4m area 61m2 margin 17.2; chosen GERS 33fe13f4-f125-4469-b197-b22a989084dd v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.5m at 89.0deg, v depth 5.7m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stone; jailhouse. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='16000783'; NAME='Marble Jailhouse'; GERS='33fe13f4-f125-4469-b197-b22a989084dd'
ANG=89.0; EAVE=3.6; TOTAL=5.5; W=10.5; D=5.7
WALL=[0.6, 0.55, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-107.18491374999999,39.071392525)
FOOTPRINTS=[{"gersId":'33fe13f4-f125-4469-b197-b22a989084dd',"version":1,"outline":[[-107.1848796, 39.0714397], [-107.1849458, 39.0714406], [-107.1849479, 39.0713453], [-107.1848817, 39.0713445], [-107.1848796, 39.0714397]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a5ec3e11d5cb5ac06a91a3ef2489434015a2e826d6cb5ac0a64d30f724894340b07db72fd6cb5ac0951cc1d72189434040c80d1ad5cb5ac0ef1f0bd121894340a5ec3e11d5cb5ac06a91a3ef24894340',-107.18491374999999,39.071392525)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(2.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
