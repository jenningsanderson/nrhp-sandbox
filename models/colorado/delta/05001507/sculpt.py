#!/usr/bin/env python3
"""First Presbyterian Church of Eckert (05001507), 13011 and 13025 CO 65, Eckert, Colorado.
Evidence: Section7: 1915-21 basalt rubble stone church 35x72ft raised basement+tall main floor, south facade wide stair raised entry tall bell tower, side-gable exposed rafters brackets stickwork shaped shingles, concrete water table, arched stone lintels.
MATCH: northern candidate2 chosen by site layout (church north, manse south); top candidates are addition/manse.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.3deg, W=21.9m D=10.7m centred CU=0.0 CV=0.0 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05001507"; NAME='First Presbyterian Church of Eckert'; GERS="370f843f-6b2c-43f8-8623-31dbff7ef438"
ANG=-89.3; EAVE=7.2; TOTAL=11.0; W=21.9; D=10.7; CU=0.0; CV=0.0
WALL=[0.38, 0.36, 0.34, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-107.97123523333333,38.82890546666667)
FOOTPRINTS=[
 {'gersId': '370f843f-6b2c-43f8-8623-31dbff7ef438', 'version': 4, 'outline': [[-107.971308, 38.828927], [-107.9713065, 38.8288351], [-107.9711751, 38.8288364], [-107.971177, 38.8289534], [-107.9712226, 38.828953], [-107.9712222, 38.8289279], [-107.971308, 38.828927]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f69507e929fe5ac0bde2a9471a6a43401af9bce229fe5ac07123c044176a4340214c9bbb27fe5ac000dea74f176a4340276893c327fe5ac03a741f251b6a4340b608d68228fe5ac0e675c4211b6a43408c89288128fe5ac0f89e364f1a6a4340f69507e929fe5ac0bde2a9471a6a4340",-107.97123523333333,38.82890546666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.55)
    s.walls(CU+W2-4.6,CU+W2+0.6,CV-2.6,CV+2.6,0,12.6)
    s.pyramid(CU+W2-2.0,CV,3.0,3.0,12.6,15.2)
    # STAGE2 openings/features
    s.win(F,0.5,2.2,2.2,5.6,'door')
    for t in (0.2,0.8):
        s.win(F,t,1.2,0.7,2.2,'arch'); s.win(F,t,1.3,3.2,6.2,'gothic')
    s.win(F,0.5,1.4,8.6,11.4,'gothic')
    for seg in (Lf,Rt):
        for t in (0.2,0.42,0.64,0.86):
            s.win(seg,t,1.3,3.0,6.4,'gothic'); s.win(seg,t,1.1,0.7,2.1,'arch')
    s.win(Bk,0.5,1.6,3.2,6.4,'gothic')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,2.35,2.65,mat='trim',off=0.1)
    s.steps(F,0.5,w=4.2,top=2.2,n=8)
    s.brackets(Lf,7.0,n=10); s.brackets(Rt,7.0,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 11.0m ridge, tower taller in features; raised basement+tall floor per text.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
