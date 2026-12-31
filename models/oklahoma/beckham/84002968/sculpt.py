#!/usr/bin/env python3
"""Beckham County Courthouse (84002968), Courthouse Sq., Sayre.
Evidence read/viewed: 1911 Beckham County Courthouse, three-story 65ft E-W x 99ft N-S tan brick and stone, first floor alternating raised/recessed brick horizontal lines, stone water table above first floor, wide stone jamb doorways north/east/west, no south entrance, east/west two massive Tuscan columns above entrances water table to cornice, north/south four stone pilasters flanked by wider brick pilasters, dentil/pearl cornice tan-painted copper, brick parapet stone edge, clock dome on octagonal base flat roof, flat clock panels four directions no faces, twelve Doric columns support copper dome roof painted brown, miniature dome also twelve Doric columns, modern metal fixed windows. Photo west view viewed.
MATCH: score 34.2, dist 5.8m, area 664.2m2; 31.0x21.4m footprint matches 99x65ft; identity confident.
Frame: u at -89.9deg from east, u -15.49..15.49m, v -10.72..10.72m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84002968"; NAME="Beckham County Courthouse"; GERS="65ae5457-b5da-40c7-8f98-a65e8a646432"
ANG=-89.9; EAVE=11.9; TOTAL=19.6; U0=-15.49; U1=15.49; V0=-10.72; V1=10.72; W=U1-U0; D=V1-V0
WALL=[0.68,0.56,0.4,1]; ROOF=[0.42, 0.28, 0.18, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-99.6367071,35.29129345)
FOOTPRINTS=[
 {'gersId': '65ae5457-b5da-40c7-8f98-a65e8a646432', 'version': 4, 'outline': [[-99.6368254, 35.2914334], [-99.6368248, 35.2911532], [-99.6365888, 35.2911535], [-99.6365894, 35.2914337], [-99.6368254, 35.2914334]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c79052bfc1e858c026fb8cb04da541400852cebcc1e858c01810108244a54140fe3ff3debde858c0d74e948444a54140bd7e77e1bde858c0e43911b34da54140c79052bfc1e858c026fb8cb04da54140",-99.6367071,35.29129345)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.2,EAVE,mat='roof')
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in (0.14,0.28,0.42,0.58,0.72,0.86):
            s.win(seg,t,1.25,4.6,7.0); s.win(seg,t,1.25,8.2,10.6)
    s.win(Bk,0.5,1.7,0.15,3.3,'door')
    for seg in (Lf,Rt):
        for t in (0.18,0.34,0.66,0.82):
            s.win(seg,t,1.25,4.6,7.0); s.win(seg,t,1.25,8.2,10.6)
    s.win(Rt,0.5,1.7,0.15,3.3,'door')
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.85,4.12,mat='trim',off=0.10)
    s.band(U0,U1,V0,V1,11.25,11.9,mat='trim',off=0.14)
    for vv in (V0-0.05,V1+0.05):
        for uu in (-2.0,2.0): s.column(uu,vv,4.12,11.25,0.42,mat='trim')
    s.cyl(0,0,4.35,EAVE,13.15,mat='wall',seg=8)
    for i in range(12):
        a=i*math.pi/6; s.column(3.55*math.sin(a),3.55*math.cos(a),13.15,15.65,0.20,mat='trim')
    s.cone(0,0,4.55,15.65,17.55,mat='roof',seg=12)
    s.cyl(0,0,1.55,17.35,17.85,mat='wall',seg=8)
    for i in range(12):
        a=i*math.pi/6; s.column(1.25*math.sin(a),1.25*math.cos(a),17.85,18.75,0.10,mat='trim')
    s.cone(0,0,1.75,18.75,19.6,mat='roof',seg=12)
# Stage 5 fix: clock dome tiny/sunk; Tuscan entrance columns/pilasters absent
    s.cyl(0,0,5.0,EAVE,13.35,mat='wall',seg=8)
    for i in range(12):
        a=i*math.pi/6; s.column(4.15*math.sin(a),4.15*math.cos(a),13.35,16.05,0.34,mat='trim')
    s.cyl(0,0,4.85,16.05,16.55,mat='trim',seg=8)
    s.cone(0,0,4.95,16.55,18.15,mat='roof',seg=12)
    s.cyl(0,0,1.85,17.95,18.45,mat='wall',seg=8)
    for i in range(12):
        a=i*math.pi/6; s.column(1.5*math.sin(a),1.5*math.cos(a),18.45,19.15,0.15,mat='trim')
    s.cone(0,0,2.05,19.15,19.6,mat='roof',seg=12)
    for seg,sgn in ((Bk,-1),(Rt,1)):
        pass
    for uu in (-2.3,2.3): s.column(uu,V0-0.75,0.3,7.6,0.52,mat='trim')
    s.box(-3.4,3.4,V0-1.15,V0+0.1,7.6,8.25,mat='trim'); s.pyramid(0,V0-0.5,3.4,0.65,8.25,9.4,mat='trim')
    for vv in (-2.3,2.3): s.column(U1+0.75,vv,0.3,7.6,0.52,mat='trim')
    s.box(U1-0.1,U1+1.15,-3.4,3.4,7.6,8.25,mat='trim')
    for i in range(7):
        uu=U0+2.2+i*(U1-U0-4.4)/6
        s.box(uu-0.4,uu+0.4,V0-0.22,V0+0.05,4.12,11.25,mat='trim')
        s.box(uu-0.4,uu+0.4,V1-0.05,V1+0.22,4.12,11.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.9m/total 19.6m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
