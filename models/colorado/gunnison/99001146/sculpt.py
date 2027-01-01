#!/usr/bin/env python3
"""Sculpt Marble City State Bank Building (99001146), 105 W. Main St., Marble.
Evidence (text+photos): Its rectangular plan measures 18 feet in width by 32 feet in depth The foundation is rubble limestone with marble veneer. The steeply pitched, front gable roof is covered with metal sheathing that replaced the original wood shingles at an unknown date. A red brick chimney pierces the east slope of the roof. On the south facade, the original first floor storefront was compromised sometime in the 1940s after the property began to serve as a storage area for Gunnison County's department of roads and bridges. The original storefront was carefully restored in 1993. There are two 2/2 windows on the second floor, and a 4/4 window is centered in the gable end.
MATCH: score 22.6 dist 17.4m area 64m2 margin 1.7; chosen GERS 16c724ba-1937-44d9-8177-ba87d7d63842 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.4m at 91.7deg, v depth 6.8m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; arched storefront openings, steep gable. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99001146'; NAME='Marble City State Bank Building'; GERS='16c724ba-1937-44d9-8177-ba87d7d63842'
ANG=91.7; EAVE=7.7; TOTAL=10.0; W=9.4; D=6.8
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.1884798,39.072004825)
FOOTPRINTS=[{"gersId":'16c724ba-1937-44d9-8177-ba87d7d63842',"version":1,"outline":[[-107.1884422, 39.072048], [-107.1885207, 39.0720462], [-107.1885174, 39.0719616], [-107.1884389, 39.0719635], [-107.1884422, 39.072048]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ec8bdf6f0fcc5ac001df6dde388943409e4720b910cc5ac08a6654cf3889434086ee48ab10cc5ac0af48a70936894340d43208620fcc5ac0bb80971936894340ec8bdf6f0fcc5ac001df6dde38894340',-107.1884798,39.072004825)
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
    s.win(F,0.25,1.05,4.5,6.4,'rect')
    s.win(Bk,0.25,1.0,4.5,6.4,'rect')
    s.win(F,0.75,1.05,4.5,6.4,'rect')
    s.win(Bk,0.75,1.0,4.5,6.4,'rect')
    s.win(Lf,0.25,1.0,4.5,6.4,'rect'); s.win(Rt,0.25,1.0,4.5,6.4,'rect')
    s.win(Lf,0.75,1.0,4.5,6.4,'rect'); s.win(Rt,0.75,1.0,4.5,6.4,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.chimney(2.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 10.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
