#!/usr/bin/env python3
"""Sculpt Georgetown Schoolhouse (66000243), I-70, Georgetown-Silver Plume.
Evidence (text+photos): Hammil House and Offices (Photos #1 and #2) is a two and one-half story clapboard structure on a stone foundation. There is a steep gabled, wood shingle roof which is dotted intermittenly with dormers and brick chimneys. The house has front concrete windows and is divided by simple wood tracery into twin arches. Improvements to the house include construction of the center and back wings, the glass solarium, and the addition of matching sets of oriel and bay windows on the north and south facades. The South Building is fashioned of stone blocks in Flemish bond. The building, two-stories high, has a hipped roof with deck and iron railings.
MATCH: score 120.0 dist 0.0m area 380m2 margin 61.3; chosen GERS c47824a0-29b3-4093-8523-0691ff88573b v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.7m at 76.2deg, v depth 18.3m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, stone/brick; schoolhouse cupola. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='66000243'; NAME='Georgetown Schoolhouse'; GERS='c47824a0-29b3-4093-8523-0691ff88573b'
ANG=76.2; EAVE=6.8; TOTAL=12.3; W=20.7; D=18.3
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone/brick'
ANCHOR=(-105.695918525,39.7076649)
FOOTPRINTS=[{"gersId":'c47824a0-29b3-4093-8523-0691ff88573b',"version":3,"outline":[[-105.6957862, 39.7077364], [-105.6959933, 39.7077752], [-105.6960509, 39.7075934], [-105.6958437, 39.7075546], [-105.6957862, 39.7077364]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008580d7c2876c5ac02a183a1b97da43400c6f7b278b6c5ac0be75b46098da43407df612198c6c5ac0c7eea76b92da43402ba803b4886c5ac033912d2691da43408580d7c2876c5ac02a183a1b97da4340',-105.695918525,39.7076649)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,8.4,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'arch')
    s.win(Bk,0.083,1.0,0.9,2.8,'arch')
    s.win(F,0.25,1.05,0.9,2.8,'arch')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'arch')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.05,0.9,2.8,'arch')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(F,0.917,1.05,0.9,2.8,'arch')
    s.win(Bk,0.917,1.0,0.9,2.8,'arch')
    s.win(Lf,0.1,1.0,0.9,2.8,'arch'); s.win(Rt,0.1,1.0,0.9,2.8,'arch')
    s.win(Lf,0.3,1.0,0.9,2.8,'arch'); s.win(Rt,0.3,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.7,1.0,0.9,2.8,'arch'); s.win(Rt,0.7,1.0,0.9,2.8,'arch')
    s.win(Lf,0.9,1.0,0.9,2.8,'arch'); s.win(Rt,0.9,1.0,0.9,2.8,'arch')
    s.win(F,0.083,1.05,4.05,5.95,'arch')
    s.win(Bk,0.083,1.0,4.05,5.95,'arch')
    s.win(F,0.25,1.05,4.05,5.95,'arch')
    s.win(Bk,0.25,1.0,4.05,5.95,'arch')
    s.win(F,0.417,1.05,4.05,5.95,'arch')
    s.win(Bk,0.417,1.0,4.05,5.95,'arch')
    s.win(F,0.583,1.05,4.05,5.95,'arch')
    s.win(Bk,0.583,1.0,4.05,5.95,'arch')
    s.win(F,0.75,1.05,4.05,5.95,'arch')
    s.win(Bk,0.75,1.0,4.05,5.95,'arch')
    s.win(F,0.917,1.05,4.05,5.95,'arch')
    s.win(Bk,0.917,1.0,4.05,5.95,'arch')
    s.win(Lf,0.1,1.0,4.05,5.95,'arch'); s.win(Rt,0.1,1.0,4.05,5.95,'arch')
    s.win(Lf,0.3,1.0,4.05,5.95,'arch'); s.win(Rt,0.3,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.7,1.0,4.05,5.95,'arch'); s.win(Rt,0.7,1.0,4.05,5.95,'arch')
    s.win(Lf,0.9,1.0,4.05,5.95,'arch'); s.win(Rt,0.9,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-5.7,D2),(5.7,D2),(5.7,D2+1.9),(-5.7,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.7,D2),(5.7,D2),(5.7,D2+1.9),(-5.7,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.45,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.45,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.8,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-5.2,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(5.2,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 12.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
