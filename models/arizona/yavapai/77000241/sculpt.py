#!/usr/bin/env python3
"""Yavapai County Courthouse (77000241), Courthouse Sq., Prescott.
Evidence: 1916-18 Classical Revival courthouse, granite/terra-cotta clad, four monumental temple-front facades with Doric columns on rusticated base, broad grand staircases, pediments on long east/west elevations, entablature with central clock, regular tall windows, copper-toned roof behind parapet. Text not digitized; Photos entrance+statue viewed, SAH Archipedia description consulted.
MATCH: Named exact match score 66.3, 1352.8m2 (90x150ft=1254m2 plus porticos), clear margin. GERS 1dd32777-bfad-4a27-b822-de61ece8e2ae v3 score 66.3 dist 13.7m area 1352.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=44m at 90deg, v depth 27m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77000241"; NAME='Yavapai County Courthouse'; GERS="1dd32777-bfad-4a27-b822-de61ece8e2ae"
ANG=90; EAVE=13.5; TOTAL=16.5; W=44; D=27; CU=0; CV=0
WALL=[0.62, 0.64, 0.66, 1]; ROOF=[0.38, 0.44, 0.46, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-112.46944593,34.54091918)
FOOTPRINTS=[{'gersId': '1dd32777-bfad-4a27-b822-de61ece8e2ae', 'version': 3, 'outline': [[-112.469456, 34.5411272], [-112.469615, 34.5411294], [-112.469619, 34.5409337], [-112.4696237, 34.5407012], [-112.4694695, 34.5406991], [-112.4693121, 34.5406969], [-112.469308, 34.5408996], [-112.4693067, 34.5409604], [-112.4693034, 34.5411251], [-112.469456, 34.5411272]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000004dba2d910b1e5cc0ef7cf5a74345414082ad122c0e1e5cc0baf369ba4345414022a5d93c0e1e5cc0f266c3503d4541404c3b90500e1e5cc0387469b2354541400c3ecdc90b1e5cc002bdcba0354541407e479e35091e5cc03846578e3545414013f06b24091e5cc0b235b6323c454140cc12f81e091e5cc02e37bd303e454140b4b92011091e5cc0bac55796434541404dba2d910b1e5cc0ef7cf5a743454140",-112.46944593,34.54091918)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.box(u0,u1,v0,v1,EAVE,TOTAL-1.2,mat='wall')
    s.roof_hip(u0+4,u1-4,v0+3,v1-3,TOTAL-1.2,TOTAL,6,over=0.2)
    # Stage 2 openings/features on modelled walls
    for t in (0.12,0.28,0.72,0.88):
     s.win(F,t,1.8,4.2,8.2); s.win(F,t,1.8,9.2,12.4); s.win(Bk,t,1.8,4.2,8.2); s.win(Bk,t,1.8,9.2,12.4)
    s.win(F,0.5,2.6,2.2,6.4,'door'); s.win(Bk,0.5,2.6,2.2,6.4,'door')
    for t in (0.16,0.34,0.5,0.66,0.84):
     s.win(Lf,t,1.8,4.2,8.2); s.win(Lf,t,1.8,9.2,12.4); s.win(Rt,t,1.8,4.2,8.2); s.win(Rt,t,1.8,9.2,12.4)  # side-facade Doric bay rhythm, both floors
    s.win(Lf,0.5,2.6,2.2,6.4,'door'); s.win(Rt,0.5,2.6,2.2,6.4,'door')
    # Stage 3 materials/refinement
    s.band(u0,u1,v0,v1,0,3.6,mat='accent',off=0.14)  # rusticated base
    s.band(u0,u1,v0,v1,12.7,13.5,mat='trim',off=0.16)
    for sgn in (1,-1):
     vv=v1 if sgn>0 else v0
     for u in (-9,-5.4,-1.8,1.8,5.4,9): s.column(u,vv+sgn*1.7,3.6,12.7,0.55)
     s.box(-11,11,min(vv,vv+sgn*2.6),max(vv,vv+sgn*2.6),12.7,13.6,mat='trim')
    def ped(a,b,c):  # pediment triangle only, no roof planes swamping facade
     pts=[]
     for u,v,h in (a,b,c):
      x,y=s.T(u,v); pts.append([x,h,-y])
     s.B.g.triangle('trim',*pts)
    ped((-11.5,v1+2.6,13.6),(11.5,v1+2.6,13.6),(0,v1+2.6,15.3))  # front pediment
    ped((11.5,v0-2.6,13.6),(-11.5,v0-2.6,13.6),(0,v0-2.6,15.3))  # rear pediment
    for sgn in (1,-1):  # temple-front porticos on long side facades too (four facades)
     uu=u1 if sgn>0 else u0
     for v in (-7.5,-4.5,-1.5,1.5,4.5,7.5): s.column(uu+sgn*1.7,v,3.6,12.7,0.55)
     s.box(min(uu,uu+sgn*2.6),max(uu,uu+sgn*2.6),-9.5,9.5,12.7,13.6,mat='trim')
     ped((uu+sgn*2.6,-10,13.6),(uu+sgn*2.6,10,13.6),(uu+sgn*2.6,0,15.3)) if sgn>0 else ped((uu+sgn*2.6,10,13.6),(uu+sgn*2.6,-10,13.6),(uu+sgn*2.6,0,15.3))  # side pediment
    s.steps(F,0.5,w=11,top=2.4,n=8); s.steps(Bk,0.5,w=11,top=2.4,n=8)  # grand staircases
    s.steps(Lf,0.5,w=9,top=2.4,n=8); s.steps(Rt,0.5,w=9,top=2.4,n=8)
    s.win(F,0.5,2.1,13.7,15.5,'disc'); s.win(Bk,0.5,2.1,13.7,15.5,'disc')  # entablature clocks, both pediments
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 16.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
