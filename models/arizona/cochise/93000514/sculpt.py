#!/usr/bin/env python3
"""Cima Park Fire Guard Station (93000514), In Chiricahua Wilderness NE of Douglas, Coronado NF, Douglas.
Evidence: c.1935 Cima Park cabin: 1-story rectangular horizontal corner-notched log, rubble stone foundation, open porch NE side, high gable roof (wood shingle orig., rolled asphalt), panelled door 6 panes top, 4/4 DH + 6-pane casement windows (Section 7 + photo). Complex of 4, modelled named cabin only.
MATCH: exact-name 'Cima Park Fire Guard Station' 73.3m2 at 69.5m (NRHP point offset in canyon); barn candidate rejected as secondary. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.7m at -145.9deg, v depth 7.6m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000514"; NAME="Cima Park Fire Guard Station"; GERS="45d787be-0e7d-4289-b6ac-c79a5681ed89"
ANG=-145.87; EAVE=3.0; TOTAL=5.4; W=9.7; D=7.6; OX=0.0
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="log"
ANCHOR=(-109.28323728,31.86187660)
FOOTPRINTS=[
 {'gersId': '45d787be-0e7d-4289-b6ac-c79a5681ed89', 'version': 1, 'outline': [[-109.2832176, 31.8619294], [-109.2833023, 31.8618803], [-109.283257, 31.8618238], [-109.2831722, 31.8618729], [-109.2832176, 31.8619294]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b469b63c20525bc0fe75b867a7dc3f406c58f89f21525bc01191f52fa4dc3f403dd7f7e120525bc019ea0b7ca0dc3f40ba884a7e1f525bc006cfceb3a3dc3f40b469b63c20525bc0fe75b867a7dc3f40",-109.28323728,31.86187660)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.win(F,0.22,1.0,1.05,2.75)
    s.win(F,0.78,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.333,0.95,1.05,2.75); s.win(Rt,0.333,0.95,1.05,2.75)
    s.win(Lf,0.667,0.95,1.05,2.75); s.win(Rt,0.667,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+0.5,W2-0.5,D2,D2+1.8,0,0.35,mat='trim')
    for u in (-W2+0.8,W2-0.8): s.column(u,D2+1.6,0.35,2.8,0.12,mat='wall')
    s.roof_shed_v(-W2+0.3,W2-0.3,D2-0.4,D2+2.0,3.55,2.95)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.07)
    for i in range(5): s.band(-W2,W2,-D2,D2,0.7+i*0.45,0.79+i*0.45,mat='accent',off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
