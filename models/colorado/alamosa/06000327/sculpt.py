#!/usr/bin/env python3
"""Mt. Pleasant School (06000327), Jct. of Cty Rd. 3 S and Rd. 103 S, Alamosa.
Evidence (text+photos): 1911 one-room rural school main 38.5x27.5ft +8x23ft west extension, stone foundation beige stucco quarry stone trim beltcourse/lintels, moderately pitched hipped standing-seam metal roof overhanging eaves exposed rafters, open belfry SW corner. Photo 1 viewed: stucco hip-roof school belfry tower.
MATCH: point-in+name score63; chosen GERS e835eee2-a297-4e60-aac3-f05119838fab v2 score63.0 dist0.0m area171.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.3m at 90.4deg, v depth 11.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='06000327'; NAME='Mt. Pleasant School'; GERS='e835eee2-a297-4e60-aac3-f05119838fab'
ANG=90.4; EAVE=4.0; TOTAL=6.0; W=14.3; D=11.9
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/stone'
ANCHOR=(-105.9842617, 37.531306225)
FOOTPRINTS=[{"gersId":'e835eee2-a297-4e60-aac3-f05119838fab',"version":2,"outline":[[-105.9841947, 37.5313715], [-105.9843299, 37.5313706], [-105.9843287, 37.531241], [-105.9841935, 37.5312418], [-105.9841947, 37.5313715]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006159c40bfd7e5ac0634337fb03c44240663ed642ff7e5ac02887aaf303c44240e9c0cd3dff7e5ac0ada580b4ffc34240e4dbbb06fd7e5ac053a236bbffc342406159c40bfd7e5ac0634337fb03c44240',-105.9842617,37.531306225)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,6.6,3.8,over=0.45)
    s.prism([(-0.85,D2-2.0),(0.85,D2-2.0),(0.85,D2-0.3),(-0.85,D2-0.3)],EAVE-0.4,5.0,mat="wall",cap="wall")  # belfry
    s.pyramid(0,D2-1.15,1.05,1.05,5.0,6.0,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.55,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.55,"rect")
    s.win(Bk,0.12,1.05,0.9,3.55,"rect")
    s.win(Bk,0.88,1.05,0.9,3.55,"rect")
    s.win(Lf,0.18,1.0,0.9,3.55,"rect"); s.win(Rt,0.18,1.0,0.9,3.55,"rect")
    s.win(Lf,0.5,1.0,0.9,3.55,"rect"); s.win(Rt,0.5,1.0,0.9,3.55,"rect")
    s.win(Lf,0.82,1.0,0.9,3.55,"rect"); s.win(Rt,0.82,1.0,0.9,3.55,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-5.1,D2),(5.1,D2),(5.1,D2+1.9),(-5.1,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-5.1,D2),(5.1,D2),(5.1,D2+1.9),(-5.1,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-5.1,D2+1.65,0.48,3.05,0.12)
    s.column(-1.7,D2+1.65,0.48,3.05,0.12)
    s.column(1.7,D2+1.65,0.48,3.05,0.12)
    s.column(5.1,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
