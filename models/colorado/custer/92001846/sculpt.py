#!/usr/bin/env python3
"""Westcliffe Jail (92001846), 116 Second St., Westcliffe.
Evidence (text+photos): c.1888 small one-story detached fieldstone jail, roughly squared courses with quoins, stone/concrete walls, wood/metal tin roof, faces east set back 60ft. Photo 1 viewed: tiny flat-roofed stone cell block, single door.
MATCH: nearest 10.5m assumptive; chosen GERS c49aaa6d-71da-46b3-acb1-869524d37431 v1 score29.5 dist10.5m area144.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at 90.0deg, v depth 12.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='92001846'; NAME='Westcliffe Jail'; GERS='c49aaa6d-71da-46b3-acb1-869524d37431'
ANG=90.0; EAVE=3.4; TOTAL=4.0; W=13.0; D=12.5
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-105.46833600000001, 38.136828)
FOOTPRINTS=[{"gersId":'c49aaa6d-71da-46b3-acb1-869524d37431',"version":1,"outline":[[-105.468399, 38.136892], [-105.468399, 38.136818], [-105.468353, 38.136818], [-105.468353, 38.136774], [-105.468256, 38.136774], [-105.468256, 38.136892], [-105.468399, 38.136892]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000aa9ecc3ffa5d5ac0c28a53ad85114340aa9ecc3ffa5d5ac087c0914083114340f17edc7ef95d5ac087c0914083114340f17edc7ef95d5ac0b87878cf81114340f88903e8f75d5ac0b87878cf81114340f88903e8f75d5ac0c28a53ad85114340aa9ecc3ffa5d5ac0c28a53ad85114340',-105.46833600000001,38.136828)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(Bk,0.12,1.05,0.9,2.95,"rect")
    s.win(Bk,0.88,1.05,0.9,2.95,"rect")
    s.win(Lf,0.18,1.0,0.9,2.95,"rect"); s.win(Rt,0.18,1.0,0.9,2.95,"rect")
    s.win(Lf,0.393,1.0,0.9,2.95,"rect"); s.win(Rt,0.393,1.0,0.9,2.95,"rect")
    s.win(Lf,0.607,1.0,0.9,2.95,"rect"); s.win(Rt,0.607,1.0,0.9,2.95,"rect")
    s.win(Lf,0.82,1.0,0.9,2.95,"rect"); s.win(Rt,0.82,1.0,0.9,2.95,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
