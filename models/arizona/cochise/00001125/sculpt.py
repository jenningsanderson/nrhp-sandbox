#!/usr/bin/env python3
"""Douglas, Walter, House (00001125), 201 Cole Ave., Bisbee.
Evidence read/viewed: Mission/Spanish Colonial Revival + Craftsman, 3-story stucco-on-cast-concrete house on low hill; tin roof simulating mission tile, broad covered veranda curling around front (east/south) with arched openings and Sullivanesque plaster spandrels, two covered stairways, porte-cochere, arched upper windows, chimneys visible in aerial photos 5/7. Photos 1,3,5-8 viewed.
MATCH: Nearest 61.5m2 footprint rejected as far too small for the documented 3-story mansion (ancillary/pergola-scale); chosen 278.4m2 footprint 11.8m away, 18.2x16.7m, size-convergent with main block in aerials. Score 28.2 <34, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.2m at 170.8deg, v depth 16.7m, modelled block offset (0.4,1.1) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001125"; NAME='Douglas, Walter, House'; GERS="dfdc181f-57d7-4d33-b0e1-4a4cc7715ac6"
ANG=170.8; EAVE=9.0; TOTAL=11.4; W=18.2; D=16.7; OX=0.4; OY=1.1
WALL=[0.92, 0.88, 0.8, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-109.87754309,31.41802950)
FOOTPRINTS=[
 {'gersId': 'dfdc181f-57d7-4d33-b0e1-4a4cc7715ac6', 'version': 1, 'outline': [[-109.877629, 31.4181082], [-109.8776576, 31.4179588], [-109.8775025, 31.4179372], [-109.8774888, 31.4180085], [-109.8774548, 31.4180038], [-109.8774399, 31.4180818], [-109.877629, 31.4181082]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005b41d3122b785bc07e309523096b3f407f45c88a2b785bc04e131159ff6a3f4021ea3e0029785bc025c8adeefd6a3f40cda6c8c628785bc034f3e49a026b3f40f76d2d3828785bc08e9a0a4c026b3f4027adaef927785bc0850daa68076b3f405b41d3122b785bc07e309523096b3f40",-109.87754309,31.41802950)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY,D2+OY,0,EAVE)
    s.roof_hip(-W2+OX,W2+OX,-D2+OY,D2+OY,EAVE,TOTAL,3.2,over=0.55)
    # Stage 2: openings/features on modelled walls
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(F,t,1.5,0.3,3.1,'arch'); s.win(F,t,1.1,4.0,6.2,'arch'); s.win(F,t,0.95,7.0,8.6,'arch')
    for t in (0.2,0.45,0.7):
        s.win(Rt,t,1.1,1.0,3.0,'arch'); s.win(Rt,t,1.0,4.2,6.4,'arch')
        s.win(Lf,t,1.0,1.1,3.0); s.win(Lf,t,1.0,4.2,6.4); s.win(Bk,t,1.0,1.1,3.0); s.win(Bk,t,1.0,4.2,6.4)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # Stage 5 fix: broad veranda curls around front AND right (east/south) side,
    # 3.2m deep, arched openings in its outer spandrel wall plane, Sullivanesque band above
    s.box(-W2+OX+0.3,W2+OX+3.2,D2+OY,D2+OY+3.2,0,0.4,mat='trim')
    s.box(W2+OX,W2+OX+3.2,-D2+OY+2.0,D2+OY,0,0.4,mat='trim')
    VF=((-W2+OX+0.3,D2+OY+3.2),(W2+OX+3.2,D2+OY+3.2)); VS=((W2+OX+3.2,D2+OY+3.2),(W2+OX+3.2,-D2+OY+2.0))
    for t in (0.09,0.25,0.41,0.57,0.73,0.89): s.win(VF,t,1.9,0.4,3.35,'arch')
    for t in (0.14,0.38,0.62,0.86): s.win(VS,t,1.9,0.4,3.35,'arch')
    for u in (-8.2,-5.0,-1.8,1.4,4.6,7.8,11.4): s.column(OX+u,D2+OY+3.05,0.4,3.9,0.19)
    for v in (-4.5,-1.0,2.5,6.0,9.2): s.column(W2+OX+3.05,OY+v,0.4,3.9,0.19)
    s.box(-W2+OX+0.2,W2+OX+3.35,D2+OY+2.95,D2+OY+3.35,3.35,3.95,mat='wall')  # spandrel band
    s.box(W2+OX+2.95,W2+OX+3.35,-D2+OY+1.9,D2+OY+3.35,3.35,3.95,mat='wall')
    s.roof_shed_v(-W2+OX,W2+OX+3.4,D2+OY,D2+OY+3.5,4.75,3.95,over=0.15)
    s.roof_shed_u(W2+OX,W2+OX+3.5,-D2+OY+1.8,D2+OY+3.5,4.75,3.95,over=0.15)
    # two covered entry stairways protruding from front veranda (documented)
    for cu in (OX-5.2,OX+4.2):
        s.steps(((cu-1.1,D2+OY+3.2),(cu+1.1,D2+OY+3.2)),0.5,w=2.0,top=0.4,n=2)
        for du in (-1.05,1.05): s.column(cu+du,D2+OY+4.6,0,3.3,0.13)
        s.roof_gable(cu-1.35,cu+1.35,D2+OY+3.1,D2+OY+4.9,3.3,4.15,axis='v',over=0.12)
    s.box(W2+OX+3.2,W2+OX+7.6,D2+OY-1.0,D2+OY+3.2,0,0.3,mat='trim')  # porte-cochere off side veranda
    for u,v in ((W2+OX+7.3,D2+OY-0.7),(W2+OX+7.3,D2+OY+2.9)): s.column(u,v,0.3,3.1,0.16)
    s.roof_gable(W2+OX+3.1,W2+OX+7.8,D2+OY-1.2,D2+OY+3.4,3.1,4.0,axis='u',over=0.2)
    s.chimney(OX-4.5,OY+1.5,9.6,11.9,0.8); s.chimney(OX+5.0,OY-2.0,9.6,11.9,0.8)
    s.band(-W2+OX,W2+OX,-D2+OY,D2+OY,8.75,9.05,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 11.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
