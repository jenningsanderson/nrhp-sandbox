#!/usr/bin/env python3
"""Sculpt St. Paul's Church (89000990), 123 State St., Marble.
Evidence (text+photos): Paul's Church is typical of the nineteenth century, one-story, Gothicstyle churches which can be found in small towns throughout Colorado. Paul's Church was a rectangular, front-gabled chapel. Paul's Church The steeply-pitched, front-gabled portion of the church has clapboard siding. The side-gabled rear addition has board and batten siding. The church has five, narrow, Gothic-arched, stained-glass windows; two on the western elevation; three on the eastern elevation. The front-gabled belfry, which was added in 1911, has shiplap siding and rises up from the top of the vestibule.
MATCH: score 4.9 dist 35.1m area 160m2 margin 4.9; WEAK/assumptive match (nearest by far, next candidate 287.1m) flagged held-identity; chosen GERS ecb812e1-4f27-478f-9363-d96a67910cf7 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.2m at 178.6deg, v depth 11.3m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; steeple tower, gothic windows. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89000990'; NAME="St. Paul's Church"; GERS='ecb812e1-4f27-478f-9363-d96a67910cf7'
ANG=178.6; EAVE=3.6; TOTAL=7.8; W=14.2; D=11.3
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.18922545,39.0712477375)
FOOTPRINTS=[{"gersId":'ecb812e1-4f27-478f-9363-d96a67910cf7',"version":1,"outline":[[-107.1891133, 39.0713086], [-107.1893183, 39.0713124], [-107.1893203, 39.0712469], [-107.189264, 39.0712459], [-107.1892659, 39.0711843], [-107.1892044, 39.0711832], [-107.1892023, 39.0712511], [-107.1891151, 39.0712495], [-107.1891133, 39.0713086]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000046afab6e1acc5ac03776e4a32089434032c280ca1dcc5ac04ee6c4c320894340033ee4d21dcc5ac07fb8509e1e894340d993c0e61ccc5ac0af3ced951e894340dfafb8ee1ccc5ac08c3e30911c8943409890c5ec1bcc5ac02703f6871c894340feb4f6e31bcc5ac0ea268cc11e894340816b38761acc5ac09d2d20b41e89434046afab6e1acc5ac03776e4a320894340',-107.18922545,39.0712477375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.55,1.55,D2-3.1,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.55,1.8,1.8,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.125,1.0,0.9,2.8,'gothic')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'gothic')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'gothic')
    s.win(F,0.875,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.875,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.167,1.0,0.9,2.8,'gothic'); s.win(Rt,0.167,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.5,1.0,0.9,2.8,'gothic'); s.win(Rt,0.5,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.833,1.0,0.9,2.8,'gothic'); s.win(Rt,0.833,1.0,0.9,2.8,'gothic')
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
