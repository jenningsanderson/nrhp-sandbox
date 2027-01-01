#!/usr/bin/env python3
"""Sculpt Mancos High School (91001740), 350 Grand Ave., Mancos.
Evidence (text+photos): The roof is 4-12 pitch, hip style with boxed eaves. On the roof at the front of the building is a bell tower that is pyramid shape with openings on all sides containing the bell from the old schoolhouse. There is one interior brick chimney on the east side of the roof. The center key stone has the date 1909 cut into it. The ceilings have been lowered to nine feet to allow new wiring and plumbing to be installed above. When the new high school was constructed in 1909, the building measured 36 x 86 feet and was two stories high with a basement.
MATCH: score 90.0 dist 0.0m area 258m2 margin 64.4; chosen GERS f4c6705c-1f00-4768-84a5-8f8baa5f2749 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.4m at 179.4deg, v depth 12.7m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, stone; central tower/cupola. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='91001740'; NAME='Mancos High School'; GERS='f4c6705c-1f00-4768-84a5-8f8baa5f2749'
ANG=179.4; EAVE=6.8; TOTAL=11.0; W=20.4; D=12.7
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-108.292835375,37.34551125)
FOOTPRINTS=[{"gersId":'f4c6705c-1f00-4768-84a5-8f8baa5f2749',"version":3,"outline":[[-108.292716, 37.345582], [-108.292975, 37.345584], [-108.292977, 37.345455], [-108.292854, 37.345455], [-108.292854, 37.345487], [-108.292795, 37.345487], [-108.292795, 37.34552], [-108.292717, 37.34552], [-108.292716, 37.345582]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000005c1e3dbbb125bc00b0bee073cac4240ebe2361ac0125bc0ac02b5183cac4240bb5e9a22c0125bc0ae9e93de37ac42402e20b41ebe125bc0ae9e93de37ac42402e20b41ebe125bc0b91803eb38ac4240ab5b3d27bd125bc0b91803eb38ac4240ab5b3d27bd125bc0950ed6ff39ac4240ed7e15e0bb125bc0950ed6ff39ac424005c1e3dbbb125bc00b0bee073cac4240',-108.292835375,37.34551125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.8,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'rect')
    s.win(Bk,0.083,1.0,0.9,2.8,'rect')
    s.win(F,0.25,1.05,0.9,2.8,'rect')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'rect')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.05,0.9,2.8,'rect')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.917,1.05,0.9,2.8,'rect')
    s.win(Bk,0.917,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.083,1.05,4.05,5.95,'rect')
    s.win(Bk,0.083,1.0,4.05,5.95,'rect')
    s.win(F,0.25,1.05,4.05,5.95,'rect')
    s.win(Bk,0.25,1.0,4.05,5.95,'rect')
    s.win(F,0.417,1.05,4.05,5.95,'rect')
    s.win(Bk,0.417,1.0,4.05,5.95,'rect')
    s.win(F,0.583,1.05,4.05,5.95,'rect')
    s.win(Bk,0.583,1.0,4.05,5.95,'rect')
    s.win(F,0.75,1.05,4.05,5.95,'rect')
    s.win(Bk,0.75,1.0,4.05,5.95,'rect')
    s.win(F,0.917,1.05,4.05,5.95,'rect')
    s.win(Bk,0.917,1.0,4.05,5.95,'rect')
    s.win(Lf,0.167,1.0,4.05,5.95,'rect'); s.win(Rt,0.167,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.833,1.0,4.05,5.95,'rect'); s.win(Rt,0.833,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(5.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
