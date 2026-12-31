#!/usr/bin/env python3
"""Clover Hotel (84003034), Main St. and Oklahoma Ave., Laverne.
Evidence read/viewed: 1912 two-story L-plan Clover Hotel, 50 ft Main St facade and 100 ft Oklahoma Ave facade, stucco walls, Spanish clay tile hipped roofs joined at L corner, arcaded porch with wrought-iron balcony above, repeated double-hung sash, 4x5-light doors, courtyard with river-rock wall, one-story 40x25 ft keeper addition; photos show arched arcade, balcony, tile hip roof, corner tower-like sign structure.
MATCH: score 35.2 dist 4.8 m, L footprint 25.7x15.9 m area 305 m2 (one wing/partial vs L facades); identity_held footprint partial. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.7m at 91.0deg, v depth 15.9m, centre offset (-1.14,-0.53) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003034"; NAME="Clover Hotel"; GERS="3b1e62c6-3ec1-477a-ab2f-2549d993b2e6"
ANG=91.0; EAVE=6.4; TOTAL=8.4; W=25.7; D=15.9; CU=-1.14; CV=-0.53
WALL=[0.93, 0.89, 0.8, 1]; ROOF=[0.62, 0.3, 0.18, 1]; ACCENT=[0.3, 0.26, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-99.89523652,36.70943943)
FOOTPRINTS=[
 {'gersId': '3b1e62c6-3ec1-477a-ab2f-2549d993b2e6', 'version': 1, 'outline': [[-99.8951439, 36.7095468], [-99.8953218, 36.7095443], [-99.8953199, 36.7094588], [-99.895249, 36.7094598], [-99.8952457, 36.7093127], [-99.8951388, 36.7093142], [-99.8951439, 36.7095468]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b0eda3094af958c0a07df66dd25a42405699cef34cf958c017c8fd58d25a4240507dd6eb4cf958c001eec38bcf5a4240b63176c24bf958c0d1692794cf5a42409ed89eb44bf958c0989130c2ca5a42405dd83ff449f958c051cbc5ceca5a4240b0eda3094af958c0a07df66dd25a4240",-99.89523652,36.70943943)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2)
    for t in [.12,.28,.44,.60,.76,.90]: s.win(F,t,.95,3.9,5.9); s.win(Bk,t,.95,3.9,5.9); s.win(Bk,t,.95,.95,2.9)
    for t in (.18,.38,.62,.82): s.win(F,t,1.25,.25,3.0,'arch')
    s.win(F,.5,1.35,.15,3.1,'door')
    for seg in (Lf,Rt):
     for t in (.3,.7): s.win(seg,t,.95,3.9,5.9); s.win(seg,t,.95,.95,2.9)
    s.box(U0+.5,U1-.5,V1,V1+1.5,3.15,3.35,mat='trim')
    s.rail(((U0+.5,V1+1.42),(U1-.5,V1+1.42)),3.35,4.25,n=17)
    for u in [U0+1.2+i*(W-2.4)/5 for i in range(6)]: s.column(u,V1+1.3,0,3.15,.13)
    s.band(U0,U1,V0,V1,6.1,6.4,mat='accent',off=.07)
    s.chimney(CU-6,CV,7.4,8.9,.65); s.chimney(CU+6,CV,7.4,8.9,.65)
    # stage-5 fix: arcaded porch piers, iron balcony, courtyard rock wall, corner sign
    for u in [U0+.7+i*(W-1.4)/6 for i in range(7)]: s.box(u-.34,u+.34,V1+.55,V1+1.25,0,3.25,mat='wall')
    for t in [.17,.33,.5,.67,.83]: s.win(((U0,V1+1.25),(U1,V1+1.25)),t,1.7,.25,3.05,'arch')
    s.rail(((U0+.5,V1+1.5),(U1-.5,V1+1.5)),3.35,4.35,n=25)
    s.box(U0,U1,V1+3.2,V1+3.65,0,1.15,mat='accent')
    s.box(U1-1.1,U1+.1,V1+.4,V1+1.5,0,7.6,mat='wall'); s.pyramid(U1-.5,V1+.95,.85,.75,7.6,8.9,mat='roof')
    s.box(U1-1.0,U1,V1+1.5,V1+1.68,5.6,7.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.4m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
