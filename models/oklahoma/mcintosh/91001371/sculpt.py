#!/usr/bin/env python3
"""Checotah MKT Depot (91001371), Paul Carr Dr., Checotah.
Evidence read/viewed: Checotah MKT Depot 24x104 ft one-story balloon-frame wood siding, red ceramic tile side-gabled roof flared wide eaves 5.5-6 ft, Stick vernacular, west front door+2 windows, square projecting bay 5 windows, door+2 windows, freight wall 3 freight doors; east 2 freight doors, small windows, door, 3-window bay; drop siding over beveled siding, vertical trim, eave brackets, decorative north gable truss, freight docks both sides; moved building.
MATCH: point-in-footprint score 90.0 area 395.6 m2 33.1x12.0 m incl docks/bays vs 31.7x7.3 m body. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.1m at -110.1deg, v depth 12.0m, centre offset (-0.0,0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001371"; NAME="Checotah MKT Depot"; GERS="a445a69a-d164-42af-9d03-bf253a281be1"
ANG=-110.1; EAVE=4.1; TOTAL=6.4; W=33.1; D=12.0; CU=-0.0; CV=0.0
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.58, 0.24, 0.16, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-95.53694085,35.47119625)
FOOTPRINTS=[
 {'gersId': 'a445a69a-d164-42af-9d03-bf253a281be1', 'version': 2, 'outline': [[-95.5369413, 35.4710376], [-95.5368161, 35.4713181], [-95.5369404, 35.4713549], [-95.5370656, 35.4710744], [-95.5369413, 35.4710376]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cad70a3f5de257c0da97c7f54abc4140d75dea315be257c0a5c1c82654bc4140ad79443b5de257c099277c5b55bc4140a0f364485fe257c0cdfd7a2a4cbc4140cad70a3f5de257c0da97c7f54abc4140",-95.53694085,35.47119625)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+2.2,V1-2.2,0,EAVE); s.roof_gable(U0,U1,V0+2.2,V1-2.2,EAVE,TOTAL,axis='u',over=.9)
    FF=((U0,V1-2.2),(U1,V1-2.2)); BF=((U1,V0+2.2),(U0,V0+2.2))
    for t in [.08,.16,.44,.52]: s.win(FF,t,1.0,1.05,3.0)
    s.win(FF,.28,1.2,.12,3.05,'door')
    for t in [.68,.82,.95]: s.win(FF,t,1.9,.35,3.3,'door')
    for t in [.14,.62,.78,.9]: s.win(BF,t,1.0,1.05,3.0)
    for t in [.3,.45]: s.win(BF,t,1.9,.35,3.3,'door')
    s.box(CU-8.2,CU-4.6,V1-2.2,V1-1.0,0,3.7,mat='wall')
    s.box(CU-8.2,CU-4.6,V0+1.0,V0+2.2,0,3.7,mat='wall')
    for t in (.2,.5,.8): s.win(((CU-8.2,V1-1.0),(CU-4.6,V1-1.0)),t,.8,1.05,3.0)
    s.brackets(FF,4.05,n=16); s.brackets(BF,4.05,n=16)
    s.box(U0+14,U1,V1-1.15,V1,1.0,1.22,mat='accent')
    s.box(U0,U0+15,V0,V0+1.15,1.0,1.22,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 6.4m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
