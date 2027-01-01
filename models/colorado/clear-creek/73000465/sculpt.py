#!/usr/bin/env python3
"""Sculpt Grace Episcopal Church (73000465), Taos St., between 4th and 5th Sts., Georgetown.
Evidence (text+photos): The original structure was built with the bell tower on top, however wind and weather caused the tower to collapse and the structure was rebuilt with the bell tower as a separate structure on the northeast corner on the building. The portal has its own gable roof covering the double door with its lancet fanlight. It has a gable roof and is marked by a plain door on the north side and a window in the rear (east). The base of the tower is plain board laid diagonally/ The open tapered tower is supported, by four corner posts and crossed diagonal braces on each side topped by a cross bar. The inscribed bell hanging from the top of the tower is still rung on Sunday mornings vrith the rope from below. The pinnacle roof is only slightly above the base of the gable roof of the church.
MATCH: REJECT merged 1631m2 top candidate (shared with Alpine Hose); chosen 136m2 footprint fits small steep-gable church in photo vs 291m2 neighbour; chosen GERS 742c4a2c-ef95-4f7a-b1d2-d59b57acd309 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 16.4m at 162.6deg, v depth 8.2m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; steep gothic church, cross. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='73000465'; NAME='Grace Episcopal Church'; GERS='742c4a2c-ef95-4f7a-b1d2-d59b57acd309'
ANG=162.6; EAVE=3.6; TOTAL=7.8; W=16.4; D=8.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.69637374999999,39.70512905)
FOOTPRINTS=[{"gersId":'742c4a2c-ef95-4f7a-b1d2-d59b57acd309',"version":3,"outline":[[-105.6962679, 39.7051424], [-105.6964505, 39.7051867], [-105.6964796, 39.7051157], [-105.696297, 39.7050714], [-105.6962679, 39.7051424]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004bf03ca78f6c5ac0f0822d1b42da43401a321ea5926c5ac07e09cb8e43da434032152c1f936c5ac0b5b2333b41da434063d34a21906c5ac0272c96c73fda43404bf03ca78f6c5ac0f0822d1b42da4340',-105.69637374999999,39.70512905)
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
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
