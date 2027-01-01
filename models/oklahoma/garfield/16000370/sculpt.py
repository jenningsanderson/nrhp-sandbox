#!/usr/bin/env python3
"""Carrier Congregational Church (16000370), , Enid.
Evidence: 1928 red-brick Colonial Revival church house, white trim/cornice, flat roof with parapet, octagonal cupola with arched openings and dome, arched windows, pedimented east entry, side wing. Photos viewed (east, north).
MATCH: score 90 point-in-footprint, 370m2; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (21.2m at -89.3deg), v depth 17.4m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000370"; NAME='Carrier Congregational Church'; GERS="9bdea85a-7f80-47f7-ae8c-8c5773fa8249"
ANG=-89.27; EAVE=7.4; TOTAL=12.6; W=21.2; D=17.4
WALL=[0.58, 0.26, 0.2, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-98.022908125, 36.47708595)
FOOTPRINTS=[{'gersId': "9bdea85a-7f80-47f7-ae8c-8c5773fa8249", 'version': 4, 'outline': [[-98.0228124, 36.4771829], [-98.0230069, 36.4771809], [-98.0230039, 36.476989], [-98.0228093, 36.476991], [-98.0228124, 36.4771829]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005ffc23c2758158c0f0da4a54143d424045c5eef1788158c04fe38343143d42408d8b59e5788158c0a0c6bdf90d3d4240dc6223b5758158c040be840a0e3d42405ffc23c2758158c0f0da4a54143d4240",-98.022908125,36.47708595)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.45,mat='trim')
    # Stage 2: openings/features
    s.win(Rt,0.25,1.5,2.0,5.6,'arch')
    s.win(Rt,0.5,1.5,2.0,5.6,'arch')
    s.win(Rt,0.75,1.5,2.0,5.6,'arch')
    s.win(Rt,0.5,1.8,0.2,3.4,'door')
    s.win(F,0.2,1.4,2.0,5.4,'arch')
    s.win(F,0.4,1.4,2.0,5.4,'arch')
    s.win(F,0.6,1.4,2.0,5.4,'arch')
    s.win(F,0.8,1.4,2.0,5.4,'arch')
    s.win(Bk,0.2,1.4,2.0,5.4,'arch')
    s.win(Bk,0.4,1.4,2.0,5.4,'arch')
    s.win(Bk,0.6,1.4,2.0,5.4,'arch')
    s.win(Bk,0.8,1.4,2.0,5.4,'arch')
    s.win(Lf,0.35,1.4,2.0,5.4,'arch')
    s.win(Lf,0.65,1.4,2.0,5.4,'arch')
    # Stage 3: materials/refinement
    s.cyl(2,0,2.3,EAVE+0.4,10.6,mat='trim',seg=8)  # cupola
    s.cone(2,0,2.5,10.6,12.6,mat='accent',seg=8)
    s.band(u0,u1,v0,v1,6.9,7.4,mat='trim',off=0.1)
    s.steps(Rt,0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 12.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
