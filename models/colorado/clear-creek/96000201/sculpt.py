#!/usr/bin/env python3
"""Sculpt Dumont School (96000201), 150 Co. Rd. 260, Dumont.
Evidence (text+photos): The light tan brick, one story school building is a t-shaped plan with hipped roof and a two-story entry bell tower with pyramidal roof. The tall narrow windows have brick sills and are topped by half-round triple rowlock arches. The roof eaves are decorated by brackets and a single, hipped roof dormer occupies the east elevation. Dumont School faces to the north and sits back approximately 35 feet from Clear Creek County Road 260. School Building The schoolhouse is constructed of light tan brick on a concrete foundation. A hipped roof storage addition is attached to the southwest corner of the building.
MATCH: score 59.0 dist 1.3m area 204m2 margin 30.6; chosen GERS 37780e53-67e8-447e-b2e1-0a3b776f9708 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.6m at 82.4deg, v depth 13.1m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; school bell tower. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96000201'; NAME='Dumont School'; GERS='37780e53-67e8-447e-b2e1-0a3b776f9708'
ANG=82.4; EAVE=3.6; TOTAL=8.1; W=15.6; D=13.1
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.60413861666666,39.765617166666665)
FOOTPRINTS=[{"gersId":'37780e53-67e8-447e-b2e1-0a3b776f9708',"version":2,"outline":[[-105.6040392, 39.7656993], [-105.6041932, 39.765717], [-105.604218, 39.7655727], [-105.6041631, 39.7655659], [-105.6041596, 39.7655795], [-105.6040586, 39.7655686], [-105.6040392, 39.7656993]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000021600894a8665ac0f908466f02e24340cc9df419ab665ac0e17ec00303e24340e469f981ab665ac0ef9a4649fee14340ccfcb49baa665ac066b73b10fee1434020e4068daa665ac0787e5182fee1434086f766e5a8665ac019ece126fee1434021600894a8665ac0f908466f02e24340',-105.60413861666666,39.765617166666665)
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
    s.win(F,0.125,1.05,0.9,2.8,'arch')
    s.win(Bk,0.125,1.0,0.9,2.8,'arch')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'arch')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'arch')
    s.win(F,0.875,1.05,0.9,2.8,'arch')
    s.win(Bk,0.875,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(4.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-3.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(3.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
