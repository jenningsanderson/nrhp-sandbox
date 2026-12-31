#!/usr/bin/env python3
"""Windermere (79000195), SW of Moultonborough on Long Island, Moultonborough.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 3-story Victorian mansion, handcut shingles/clapboards colonial yellow, white trim, black shutters, red roofs, nearly surrounded by covered columned porches; gatehouse/stable/poultry/tee/boathouse separate. Photo1 SW elevation: central gable, 3-story round turret with conical roof at right, wraparound porch, dormers, chimney. Photo3 is a smaller house (gatehouse/caretaker), aerial shows mansion+turret in clearing.
MATCH: Chosen 4df019e7 v4 score1.7 dist38.3m area428.6, by far nearest and largest mansion-scale footprint; next candidates 185-294m south are outbuilding-scale cluster, rejected. 25-50m band with size/isolation convergence only, so assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.34275774699995, 43.63452136500007].
Frame: u at -45deg, U -14.95..12.7, V -12.36..13.129999999999999 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000195"; NAME='Windermere'; GERS="4df019e7-67b4-4583-8092-614055070658"
ANG=-45; EAVE=8.5; TOTAL=15.5
U0=-14.95; U1=12.7; V0=-12.36; V1=13.129999999999999
WALL=[0.92, 0.78, 0.42, 1]; ROOF=[0.62, 0.22, 0.18, 1]; ACCENT=[0.18, 0.18, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.34218777, 43.63459523)
FOOTPRINTS=[
 {'gersId': '4df019e7-67b4-4583-8092-614055070658', 'version': 4, 'outline': [[-71.3422456, 43.6344946], [-71.3422572, 43.6344864], [-71.3421874, 43.6344349], [-71.3419958, 43.6345708], [-71.342132, 43.6346714], [-71.3420958, 43.634697], [-71.3422023, 43.6347757], [-71.3423083, 43.6347006], [-71.3421715, 43.6345996], [-71.3422818, 43.6345213], [-71.3422456, 43.6344946]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000cbcc165ae7d551c08a3e7a1e37d145408434be8ae7d551c0dee0b0d936d145409c06fb65e6d551c07478ad2935d14540a4175a42e3d551c08f7fb09d39d1454091ba9d7de5d551c0705a95e93cd145405546c8e5e4d551c046ef54c03dd145406cc779a4e6d551c0d3e5835440d145408f691261e8d551c034e087de3dd14540e4874a23e6d551c00007488f3ad145400641ecf1e7d551c0c60e74fe37d14540cbcc165ae7d551c08a3e7a1e37d14540",-71.34218777,43.63459523)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: identity remains assumptive (38m, unfixable in geometry - noted in
    # README); mansion modelled at documented scale inside the footprint.
    A0,A1,B0,B1=U0+3,U1-3,V0+3,V1-3  # main block; front is B0 side (turret corner)
    s.walls(A0,A1,B0,B1,0,EAVE)
    s.roof_hip(A0,A1,B0,B1,EAVE,12.6,4.5,over=0.4)
    # central front gable intersecting the front roof slope
    s.roof_gable(-4.3,2.1,B0,B0+5.6,EAVE,11.9,axis='v',over=0.3)
    s.win(((-4.3,B0-0.05),(2.1,B0-0.05)),0.5,1.05,8.9,10.9,'arch')  # gable window
    s.cyl(U1-3.2,V0+3.2,2.6,0,10.8)  # round turret, front corner
    s.cone(U1-3.2,V0+3.2,3.0,10.8,15.5,seg=14)
    # open wraparound porch (front + both sides): shed roofs on regular columns,
    # rails between, NO solid porch mass
    s.roof_shed_v(A0-1.6,A1+0.6,V0+0.9,B0,3.45,3.95,over=0.12)  # front porch roof
    s.roof_shed_u(U0+0.8,A0,B0,B1-0.6,3.45,3.95,over=0.12)  # west side porch roof
    s.roof_shed_u(A1,U1-0.8,B0+2.6,B1-0.6,3.95,3.45,over=0.12)  # east side porch roof
    s.box(A0-1.6,A1+0.6,V0+0.9,B0,0.25,0.55,mat='trim')  # front porch deck
    for u in (-13.2,-9.7,-6.2,-2.7,0.8,4.3): s.column(u,V0+1.25,0.55,3.45,0.13)
    for v in (-4.5,-1.0,2.5,6.0,9.0): s.column(U0+1.15,v,0.3,3.45,0.13)
    for v in (0.5,4.0,7.5,9.5): s.column(U1-1.15,v,0.3,3.45,0.13)
    s.rail(((-13.2,V0+1.25),(-6.2,V0+1.25)),0.55,1.4,n=12)
    s.rail(((0.8,V0+1.25),(4.3,V0+1.25)),0.55,1.4,n=6)
    s.rail(((U0+1.15,-4.5),(U0+1.15,6.0)),0.3,1.15,n=16)
    F=((A0,B0),(A1,B0)); Bk=((A1,B1),(A0,B1)); Lf=((A0,B1),(A0,B0)); Rt=((A1,B0),(A1,B1))
    for t in (0.14,0.32,0.68,0.86):  # regular 3-story front bay rhythm
        s.win(F,t,1.0,4.2,6.6); s.win(F,t,1.0,7.0,8.3)
    for t in (0.14,0.32,0.68): s.win(F,t,1.0,1.1,3.3)
    s.win(F,0.5,1.5,0.55,3.3,'door')  # center door under central gable
    for t in (0.2,0.4,0.6,0.8):
        s.win(Bk,t,1.0,1.1,3.3); s.win(Bk,t,1.0,4.2,6.6); s.win(Bk,t,1.0,7.0,8.3)
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.0,4.2,6.6); s.win(Lf,t,1.0,7.0,8.3)
        s.win(Rt,t,1.0,1.1,3.3); s.win(Rt,t,1.0,4.2,6.6); s.win(Rt,t,1.0,7.0,8.3)
    s.dormer(-7.6,B0+1.4,'S',8.2,w=1.8,h=1.8,depth=1.7)
    s.dormer(5.6,B0+1.4,'S',8.2,w=1.8,h=1.8,depth=1.7)
    s.band(A0,A1,B0,B1,3.55,3.85,mat='trim',off=0.08)
    s.band(A0,A1,B0,B1,6.75,7.0,mat='trim',off=0.08)
    s.chimney(-6,2,10.5,13.4,0.95,mat='accent')
    s.steps(((A0,V0+0.9),(A1,V0+0.9)),0.5,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 15.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
