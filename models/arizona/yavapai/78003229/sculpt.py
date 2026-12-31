#!/usr/bin/env python3
"""Fredericks House (78003229), 202 S. Pleasant, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1902-03 Twentieth Century Transitional, 1.5-story wood frame 45ft wide x 70ft deep, roughly rectangular with niches/extensions, primarily gabled roofs with non-intersecting ridges, shingles on roof/gables, cut-stone foundation and porch, stucco major surfaces, decorative mullions, decorated gable beams. Photo viewed: large front cross-gable, dormer, screened porch, chimney, grouped windows.
MATCH: Chosen d0bdcbc1 (score 16.7, dist 23.3m, area 345.3m2, 17.4m front x 23.6m deep vs 45x70ft=13.7x21.3m plus extensions/porch, west side S Pleasant = even 202, irregular 11-vertex outline matches niches/extensions). identity_held assumptive nearest on correct road side. Anchor = footprint ring vertex-mean (-112.46498810,34.53963425), never NRHP point [-112.46465269999999, 34.53980809500007].
Frame: u along front facade (W=17.43m), v depth (D=23.58m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003229"; NAME="Fredericks House"; GERS="d0bdcbc1-6d4e-4e83-a752-c419a61a639b"
ANG=-90; EAVE=3.6; TOTAL=7.8; W=17.432; D=23.585
U0=-7.345; U1=10.087; V0=-11.416; V1=12.168
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.35, 0.28, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.46498810,34.53963425)
FOOTPRINTS=[
 {'gersId': 'd0bdcbc1-6d4e-4e83-a752-c419a61a639b', 'version': 2, 'outline': [[-112.4648554, 34.5396808], [-112.4649227, 34.5396839], [-112.4649219, 34.5396957], [-112.4650304, 34.5397007], [-112.4650318, 34.5396803], [-112.4651044, 34.5396837], [-112.4651126, 34.5395643], [-112.4650182, 34.5395599], [-112.4650188, 34.5395502], [-112.4648648, 34.539543], [-112.4648554, 34.5396808]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009e17dd30c01d5cc0ba23ad4214454140c1ea234bc11d5cc0c056ae5c144541406decc847c11d5cc05ba5aabf1445414055e9dd0ec31d5cc06c109ce9144541406726bd14c31d5cc0d2657b3e1445414072ce3e45c41d5cc096d7005b14454140487da367c41d5cc0694b677110454140de42b2dbc21d5cc0d45d7e4c104541409c8136dec21d5cc06fc61ffb0f454140f1434a58c01d5cc093e4b9be0f4541409e17dd30c01d5cc0ba23ad4214454140",-112.46498810,34.53963425)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: shrink to documented 45x70ft (13.7x21.3m) inside oversize footprint;
    # dominant front cross-gable, grouped windows, screened stone porch. Front east=+v.
    A0=U0+1.9; A1=A0+13.7; B1=V1-0.7; B0=B1-21.3
    s.walls(A0,A1-6.6,B0,B1-2.6,0,EAVE)
    s.roof_gable(A0,A1-6.6,B0,B1-2.6,EAVE,6.7,axis='v',over=0.5)
    s.walls(A1-6.6,A1,B0+1.5,B1,0,4.1)  # big front cross-gable wing
    s.roof_gable(A1-6.6,A1,B0+1.5,B1,4.1,7.8,axis='v',over=0.55)
    s.box(A0-0.12,A1+0.12,B0-0.12,B1-2.5,0,0.6,mat='accent')  # cut-stone foundation
    Fm=((A0,B1-2.6),(A1-6.6,B1-2.6))
    s.win(Fm,0.32,1.25,0.6,2.85,'door')
    for u in (A0+4.6,A0+5.75,A0+6.9):
        s.win(((A0,B1-2.6),(A1-6.6,B1-2.6)),(u-A0)/(A1-6.6-A0),0.95,1.05,2.85)
    Fw=((A1-6.6,B1),(A1,B1))
    for t in (0.22,0.5,0.78):
        s.win(Fw,t,1.25,1.05,2.95)
    s.win(Fw,0.5,1.35,4.5,6.5)
    s.brackets(Fw,4.0,n=7)
    for seg in (((A0,B0),(A0,B1-2.6)),((A1,B1),(A1,B0+1.5))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.0,1.05,2.8)
    BkM=((A1-6.6,B0),(A0,B0))
    s.win(BkM,0.35,1.0,1.05,2.8); s.win(BkM,0.7,1.1,0.45,2.6,'door')
    # screened porch: stone piers + screen panels (accent) attached to main front wall
    s.box(A0+0.2,A0+6.4,B1-2.6,B1-0.1,0,0.6,mat='accent')
    for u in (A0+0.55,A0+3.3,A0+6.05):
        s.box(u-0.28,u+0.28,B1-0.75,B1-0.15,0.6,3.15,mat='accent')
    for u in (A0+1.95,A0+4.7):
        s.box(u-1.05,u+1.05,B1-0.42,B1-0.3,0.75,2.95,mat='accent')  # screen panel
    s.box(A0+0.05,A0+6.55,B1-2.75,B1+0.05,3.15,3.45,mat='roof')
    s.dormer(A0+3.6,B1-4.2,'N',4.0,w=1.55,h=1.45,depth=1.6)
    s.chimney(A1-3.3,(B0+B1)/2,6.2,8.45,0.8)
    s.steps(((A0,B1-0.1),(A1-6.6,B1-0.1)),0.32,w=2.1,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
