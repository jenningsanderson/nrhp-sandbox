#!/usr/bin/env python3
"""Nogales Steam Laundry Building (85001868), 223--219 East, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1909-17 steam laundry, concrete brick/stucco, gable rocked roof, exposed rafters, stepped gable parapets, infilled original openings, central double door, pilasters/corbelling at structural bays, 85x35ft; photo stepped parapet gable end + long side doors/windows. Stories blank, modelled 1 tall story.
MATCH: GERS 35de5eae-0851-479d-8b3e-84922e4d494e v1 score 35.6 dist 4.4m area 258.5m2 margin 8.8; ['dist 4.4m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.93872928199994, 31.334010103000026].
Frame: u front width 25m at -35.4deg, v depth 10.5m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001868"; NAME='Nogales Steam Laundry Building'; GERS="35de5eae-0851-479d-8b3e-84922e4d494e"
ANG=-35.4; EAVE=4.6; TOTAL=6.4; W=25; D=10.5; CU=0; CV=0
WALL=[0.7, 0.6, 0.5, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.93877718,31.33416322)
FOOTPRINTS=[{'gersId': '35de5eae-0851-479d-8b3e-84922e4d494e', 'version': 1, 'outline': [[-110.9388384, 31.3342613], [-110.9388697, 31.3342316], [-110.9388474, 31.3341475], [-110.9387003, 31.3340416], [-110.9386301, 31.3341341], [-110.9388384, 31.3342613]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a70ea8ed15bc5bc086d1072692553f40242df07016bc5bc02d4abf3390553f40d1bb671316bc5bc0488ac8b08a553f40b44f6caa13bc5bc0e68013c083553f40a3a2fb8312bc5bc078faf7cf89553f40a70ea8ed15bc5bc086d1072692553f40",-110.93877718,31.33416322)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    s.win(F,.5,1.8,0.2,3.0,'door')
    for t in (.12,.25,.38,.65,.78,.9): s.win(F,t,1.0,1.2,3.6)
    for t in (.25,.5,.75): s.win(Bk,t,1.0,1.2,3.4)
    s.win(Lf,.5,1.2,0.2,2.8,'door'); s.win(Rt,.5,0.9,1.2,3.2)
    # features/materials refinement
    for i,h in enumerate((5.2,6.0,6.8,6.0,5.2)):
     v=V0+D*(.1+i*.2); s.box(U0-0.25,U0+0.15,v-1.0,v+1.0,EAVE,h,mat='wall')
    for t in (.06,.31,.56,.81,.96):
     u=U0+W*t; s.box(u-0.28,u+0.28,V1-0.05,V1+0.22,0,EAVE,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.4m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
