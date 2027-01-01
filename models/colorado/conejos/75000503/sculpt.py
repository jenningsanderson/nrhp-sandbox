#!/usr/bin/env python3
"""La Jara Depot (75000503), Broadway and Main Sts., La Jara.
Evidence (text+photos): Prairie-influenced depot: 2-story south end symmetrical porticos at SE/SW corners, stucco/stone veneer, hip roofs long 4ft eave projections, central chimney, large double-hung windows, low stone base band. Photo 1 viewed: long low hip-roof depot, 2-story end.
MATCH: nearest 15.3m assumptive; chosen GERS f4933c8b-6827-41db-bc0f-7cd12013b41b v2 score24.7 dist15.3m area236.7m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.4m at 78.9deg, v depth 10.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='75000503'; NAME='La Jara Depot'; GERS='f4933c8b-6827-41db-bc0f-7cd12013b41b'
ANG=78.9; EAVE=6.8; TOTAL=8.6; W=23.4; D=10.1
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/stone'
ANCHOR=(-105.96061595, 37.2753074)
FOOTPRINTS=[{"gersId":'f4933c8b-6827-41db-bc0f-7cd12013b41b',"version":2,"outline":[[-105.9606463, 37.27542], [-105.9606971, 37.2752121], [-105.9605856, 37.2751948], [-105.9605348, 37.2754027], [-105.9606463, 37.27542]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007f619e3a7b7d5ac008556af640a342402c77b00f7c7d5ac0537b6c263aa342408c40063c7a7d5ac0bf034d9539a34240e02af466797d5ac074dd4a6540a342407f619e3a7b7d5ac008556af640a34240',-105.96061595,37.2753074)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,8.6,3.2,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,2.95,"rect")
    s.win(F,0.31,1.25,0.9,2.95,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,2.95,"rect")
    s.win(F,0.88,1.25,0.9,2.95,"rect")
    s.win(Bk,0.12,1.05,0.9,2.95,"rect")
    s.win(Bk,0.373,1.05,0.9,2.95,"rect")
    s.win(Bk,0.627,1.05,0.9,2.95,"rect")
    s.win(Bk,0.88,1.05,0.9,2.95,"rect")
    s.win(Lf,0.18,1.0,0.9,2.95,"rect"); s.win(Rt,0.18,1.0,0.9,2.95,"rect")
    s.win(Lf,0.5,1.0,0.9,2.95,"rect"); s.win(Rt,0.5,1.0,0.9,2.95,"rect")
    s.win(Lf,0.82,1.0,0.9,2.95,"rect"); s.win(Rt,0.82,1.0,0.9,2.95,"rect")
    s.win(F,0.12,1.25,4.4,6.35,"rect")
    s.win(F,0.31,1.25,4.4,6.35,"rect")
    s.win(F,0.5,1.25,4.4,6.35,"rect")
    s.win(F,0.69,1.25,4.4,6.35,"rect")
    s.win(F,0.88,1.25,4.4,6.35,"rect")
    s.win(Bk,0.12,1.05,4.4,6.35,"rect")
    s.win(Bk,0.373,1.05,4.4,6.35,"rect")
    s.win(Bk,0.627,1.05,4.4,6.35,"rect")
    s.win(Bk,0.88,1.05,4.4,6.35,"rect")
    s.win(Lf,0.18,1.0,4.4,6.35,"rect"); s.win(Rt,0.18,1.0,4.4,6.35,"rect")
    s.win(Lf,0.5,1.0,4.4,6.35,"rect"); s.win(Rt,0.5,1.0,4.4,6.35,"rect")
    s.win(Lf,0.82,1.0,4.4,6.35,"rect"); s.win(Rt,0.82,1.0,4.4,6.35,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.22,3.45,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.chimney(10.3,0,6.4,9.2,0.8)
    s.chimney(-10.3,0,6.4,9.2,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
