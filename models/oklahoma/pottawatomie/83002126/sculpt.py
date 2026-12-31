#!/usr/bin/env python3
"""Walker House (83002126), 1801 N. Broadway, Shawnee.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1898 Queen Anne Walker House ~50x60 ft, 2.5 stories, 2.5-story conical-roofed tower fish-scale/diamond shingles triple windows all floors, carved brackets eaves, clapboard, top gables arched/square windows, single sash second floor, three porches (front west Tuscan columns open rail, south side, east back screened), south bay window. Photo: SW tower, wraparound porch, shingled tower.
MATCH: chosen score15.9 dist24.1 area192.8 15.8x12.2m; nearest 89.4m2 rejected garage/outbuilding, 290.3m2 east rejected; size vs nomination 15.2x18.3m incl porches; identity_held size-reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.2m at 0deg, v depth 12.7m, centre offset (0,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002126"; NAME='Walker House'; GERS="22a8a46e-905f-41f4-8e55-2c3c0af519b3"
ANG=0; EAVE=8.0; TOTAL=13.0; W=16.2; D=12.7; CU=0; CV=0
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-96.92341615,35.35077123)
FOOTPRINTS=[
 {'gersId': '22a8a46e-905f-41f4-8e55-2c3c0af519b3', 'version': 4, 'outline': [[-96.923501, 35.3507138], [-96.9233268, 35.3507185], [-96.9233313, 35.3508287], [-96.9235055, 35.3508239], [-96.923501, 35.3507138]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b134f0a31a3b58c0c1a09630e4ac41404d614ac9173b58c014cd0358e4ac4140e2372adc173b58c0c57f70f4e7ac4140460bd0b61a3b58c0dd932ccce7ac4140b134f0a31a3b58c0c1a09630e4ac4140",-96.92341615,35.35077123)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,11.0,4.5,over=0.55)
    s.cyl(U0+1.2,V0+1.4,2.5,0,10.2,mat='wall',seg=14); s.cone(U0+1.2,V0+1.4,2.85,10.2,TOTAL,mat='roof',seg=14)
    # Stage 2
    for t in (0.35,0.55,0.75,0.92): s.win(Lf,t,1.0,1.2,3.4); s.win(Lf,t,1.0,4.8,7.0)
    for t in (0.25,0.5,0.75): s.win(F,t,1.0,4.8,7.0); s.win(Bk,t,1.0,1.2,3.4); s.win(Bk,t,1.0,4.8,7.0); s.win(Rt,t,1.0,4.8,7.0)
    s.win(F,0.62,2.2,1.1,3.6); s.win(Lf,0.28,1.3,0.15,3.2,'door')
    for h in (1.3,4.9,8.2): s.win(((U0-1.3,V0+1.4),(U0+3.7,V0-1.1)),0.5,1.5,h,h+2.0)
    # Stage 3
    s.box(U0-2.0,U0,V0,V1-2.0,3.75,4.05,mat='roof'); s.box(U0,U1-3.0,V0-1.9,V0,3.75,4.05,mat='roof')
    for v in (V0+0.6,CV-1,CV+2,V1-2.6): s.column(U0-1.75,v,0,3.75,0.13,mat='trim')
    for u in (CU-3,CU,CU+3): s.column(u,V0-1.65,0,3.75,0.13,mat='trim')
    s.rail(((U0-1.75,V0+0.4),(U0-1.75,V1-2.4)),0.25,1.05,n=12); s.rail(((U0-1.75,V0-1.65),(U1-3.4,V0-1.65)),0.25,1.05,n=12)
    s.dormer(CU+2,V0+1.6,'S',8.3,w=1.5,h=1.7); s.dormer(CU,V1-1.6,'N',8.3,w=1.5,h=1.7)
    s.brackets(Lf,7.85,n=8); s.brackets(F,7.85,n=8)
    s.chimney(CU+4.5,CV+2,9.2,11.6,0.85)
# Stage 5 fix: fish-scale tower shingles/brackets/porches/stained glass barely read (identity_held unchanged)
    for i in range(6): s.cyl(U0+1.2,V0+1.4,2.95-i*0.16,10.05+i*0.42,10.35+i*0.42,mat='accent',seg=14)
    s.brackets(Lf,7.8,n=12); s.brackets(F,7.8,n=12); s.brackets(Bk,7.8,n=12)
    for v in (V0+0.6,CV-1,CV+2,V1-2.6): s.column(U0-1.85,v,0,3.9,0.2,mat='trim')
    for u in (CU-3,CU,CU+3): s.column(u,V0-1.8,0,3.9,0.2,mat='trim')
    s.box(U0-2.25,U0,V0-0.2,V1-1.8,3.85,4.25,mat='roof'); s.box(U0-0.2,U1-2.8,V0-2.15,V0,3.85,4.25,mat='roof')
    s.win(F,0.62,2.7,1.0,3.85,'arch')
    for h in (1.3,4.9,8.2): s.win(((U0-1.35,V0+1.4),(U0+3.75,V0-1.15)),0.5,1.15,h+0.25,h+1.75,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 13.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
