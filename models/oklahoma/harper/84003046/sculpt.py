#!/usr/bin/env python3
"""M.K. and T. Depot in Laverne (84003046), Main St., Laverne.
Evidence read/viewed: 1912 one-story MKT depot 35x100 ft, vertical/horizontal wood siding Stick style, millwork brackets, slate-tile hipped roof wide eaves, bay projection with king-post gable ticket window east, paired 2x3 sash, panelled doors with transoms, plank freight doors, U-shaped freight dock north, two interior brick chimneys, LAVERNE roof sign south; white paint charcoal trim; photos confirm long hip roof, bracketed eaves, dock.
MATCH: nearest 27.4 m score 12.6 BUT footprint 31.5x10.1 m = nomination 100x35 ft almost exactly, long axis depot form north of Main St; size convergence reassignment; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.5m at -75.2deg, v depth 10.1m, centre offset (0.0,0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003046"; NAME="M.K. and T. Depot in Laverne"; GERS="04b76677-a1e6-4c38-9712-a52b4d63d28c"
ANG=-75.2; EAVE=3.9; TOTAL=6.1; W=31.5; D=10.1; CU=0.0; CV=0.0
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.32, 0.3, 0.32, 1]; ACCENT=[0.22, 0.2, 0.19, 1]; TEXTURE="clapboard"
ANCHOR=(-99.89117778,36.71007405)
FOOTPRINTS=[
 {'gersId': '04b76677-a1e6-4c38-9712-a52b4d63d28c', 'version': 2, 'outline': [[-99.8911682, 36.7102233], [-99.8912773, 36.7102004], [-99.8911874, 36.7099248], [-99.8910782, 36.7099477], [-99.8911682, 36.7102233]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d8f58e608f958c0b92ddb98e85a4240b3caf1af0af958c095cdc1d8e75a4240de66e03609f958c0474fdbd0de5a42406dcbdb6c07f958c06aaff490df5a42400d8f58e608f958c0b92ddb98e85a4240",-99.89117778,36.71007405)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.0)
    for t in [.10,.20,.68,.80,.90]: s.win(F,t,1.15,1.05,2.95); s.win(Bk,t,1.15,1.05,2.95)
    s.win(F,.38,1.25,.12,3.0,'door'); s.win(Bk,.38,1.25,.12,3.0,'door')
    s.win(F,.55,2.0,.25,3.2,'door')
    for seg in (Lf,Rt): s.win(seg,.5,1.1,1.05,2.95)
    s.box(CU-1.6,CU+1.6,V0-1.05,V0,0,3.35,mat='wall')
    s.roof_gable(CU-1.6,CU+1.6,V0-1.05,V0,3.35,4.75,axis='v',over=.2)
    s.win(((CU-1.6,V0-1.05),(CU+1.6,V0-1.05)),.5,1.7,1.0,2.8)
    s.brackets(F,3.85,n=15); s.brackets(Bk,3.85,n=15)
    s.box(U0,U1,V1,V1+1.6,.85,1.05,mat='accent')
    s.chimney(CU-7,CV,5.2,6.7,.65); s.chimney(CU+7,CV,5.2,6.7,.65)
    s.box(CU-1.7,CU+1.7,V1-1.2,V1-.9,5.15,5.75,mat='accent')
    # stage-5 fix: LAVERNE roof sign, Stick brackets, bay ticket window
    s.box(CU-3.4,CU+3.4,V1-1.35,V1-.95,5.05,6.15,mat='accent')
    for i in range(7):
     u=CU-2.85+i*.95; s.box(u-.3,u+.3,V1-1.0,V1-.82,5.3,5.9,mat='trim')
    s.brackets(F,3.7,n=21); s.brackets(Bk,3.7,n=21)
    s.box(CU-1.95,CU+1.95,V0-1.3,V0-1.05,.7,3.1,mat='accent')
    s.win(((CU-1.6,V0-1.32),(CU+1.6,V0-1.32)),.5,2.2,.95,2.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.1m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
