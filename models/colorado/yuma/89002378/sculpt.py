#!/usr/bin/env python3
"""Lett Hotel (89002378), 204 S. Ash, Yuma.
Evidence (text+photos): 2-story hipped-roof frame clapboard hotel rectangular 2400sqft/floor, long wraparound porch east+north shed roof Tuscan columns wood floor/steps brick piers, tall narrow 1/1 windows brown trim cornices, central door sidelights. Photo1 viewed.
MATCH: candidate#0 score39.2 dist0.8m area266m2 name=None evidence=['dist 0.8m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.0m at 178.4deg, v depth 10.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89002378'; NAME='Lett Hotel'; GERS='f4899dea-8910-422f-89e6-b95cbb54bc91'
ANG=178.4; EAVE=7.2; TOTAL=9.4; W=30.0; D=10.7
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-102.72565305714285, 40.1240584)
FOOTPRINTS=[{"gersId":'f4899dea-8910-422f-89e6-b95cbb54bc91',"version":4,"outline":[[-102.7257035, 40.1240211], [-102.7254406, 40.1240217], [-102.725441, 40.1241119], [-102.7257897, 40.1241112], [-102.7257895, 40.1240608], [-102.7257036, 40.124061], [-102.7257035, 40.1240211]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000efc517ed71ae59c0c94164ecdf0f4440330c699e6dae59c046bf6cf1df0f44405d8b16a06dae59c0b0c513e6e20f44408451a45673ae59c09e8834e0e20f4440ef91cd5573ae59c0995b6b39e10f4440ba2583ed71ae59c0c2da183be10f4440efc517ed71ae59c0c94164ecdf0f4440',-102.72565305714285,40.1240584)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.0,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,2.95,'rect')
        s.win(Bk,t,1.05,0.9,2.95,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,2.95,'rect'); s.win(Rt,t,1.0,0.9,2.95,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.2,6.25,'rect')
        s.win(Bk,t,1.05,4.2,6.25,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,4.2,6.25,'rect'); s.win(Rt,t,1.0,4.2,6.25,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.3,3.52,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(8.4,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-W2,W2,D2,D2+2.1,2.95,3.18,mat='roof')  # porch roof
    s.box(-W2,W2,D2,D2+2.1,0.28,0.5,mat='trim')  # porch deck
    s.column(-12.5,D2+1.85,0.5,2.95,0.12)
    s.column(-7.5,D2+1.85,0.5,2.95,0.12)
    s.column(-2.5,D2+1.85,0.5,2.95,0.12)
    s.column(2.5,D2+1.85,0.5,2.95,0.12)
    s.column(7.5,D2+1.85,0.5,2.95,0.12)
    s.column(12.5,D2+1.85,0.5,2.95,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
