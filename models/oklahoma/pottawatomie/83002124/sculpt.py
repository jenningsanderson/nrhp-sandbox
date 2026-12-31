#!/usr/bin/env python3
"""Nuckolls House (83002124), 200 E. Federal St., Shawnee.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1929 two-story yellow-brick Mediterranean house ~90x55 ft, Spanish-tile roof, rounded-arch first-story windows keystones, Palladian windows E/W ends front/back and centre-back second, main entrance round+square columns broken pediment fanlight/sidelights, east porte-cochere decorative brick, front second paired-in-threes windows, triple E/W, two brick double-stack chimneys. Photo: south front, hip tile roof, central portico.
MATCH: score34.5 dist5.5 area290.8, 25.8x14.7m vs nomination 27.4x16.8m (porte-cochere/porches outside). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.9m at 0deg, v depth 14.8m, centre offset (-2.45,-0.9) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002124"; NAME='Nuckolls House'; GERS="58284576-fded-46b3-a4a4-7e6bd164d687"
ANG=0; EAVE=7.5; TOTAL=10.2; W=25.9; D=14.8; CU=-2.45; CV=-0.9
WALL=[0.78, 0.64, 0.42, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.92050060,35.35484306)
FOOTPRINTS=[
 {'gersId': '58284576-fded-46b3-a4a4-7e6bd164d687', 'version': 4, 'outline': [[-96.9206702, 35.3548643], [-96.9206692, 35.354768], [-96.920385, 35.3547699], [-96.9203856, 35.3548368], [-96.9204323, 35.3548365], [-96.9204329, 35.3549021], [-96.920515, 35.3549016], [-96.9205146, 35.3548653], [-96.9206702, 35.3548643]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b7d9b342ec3a58c04c8281316cad4140cf1b823eec3a58c06bd5ae0969ad4140a7ae7c96e73a58c0770d9f1969ad414066ed0099e73a58c06ab5d14a6bad4140a7abe05ce83a58c0ab764d486bad414065ea645fe83a58c00f64986e6dad41408e1ebfb7e93a58c027a6666a6dad4140659f11b6e93a58c01cfee4396cad4140b7d9b342ec3a58c04c8281316cad4140",-96.92050060,35.35484306)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.0,over=0.65)
    # Stage 2
    for t in (0.1,0.24,0.38,0.62,0.76,0.9): s.win(F,t,1.35,1.1,3.4,'arch')
    for t in (0.14,0.3,0.7,0.86): s.win(F,t,2.0,4.7,6.9)
    s.win(F,0.5,1.7,0.15,3.4,'arch'); s.win(F,0.5,1.8,4.7,6.9)
    for seg in (Lf,Rt): s.win(seg,0.5,2.0,1.1,3.6,'arch'); s.win(seg,0.5,2.0,4.7,6.9)
    for t in (0.16,0.34,0.66,0.84): s.win(Bk,t,1.1,1.2,3.3); s.win(Bk,t,1.1,4.8,6.8)
    s.win(Bk,0.5,1.5,0.15,3.2,'door'); s.win(Bk,0.5,1.9,4.7,6.9)
    # Stage 3
    s.band(U0,U1,V0,V1,4.35,4.65,mat='trim',off=0.07)
    s.box(CU-2.2,CU+2.2,V0-1.8,V0,3.85,4.15,mat='trim')
    for u in (CU-1.9,CU-1.2,CU+1.2,CU+1.9): s.column(u,V0-1.55,0,3.85,0.16,mat='trim')
    s.box(U1,U1+4.2,CV-2.6,CV+2.6,3.4,3.75,mat='roof')
    for v in (CV-2.3,CV+2.3): s.column(U1+3.9,v,0,3.4,0.2,mat='wall')
    s.chimney(CU-7,CV,8.6,10.6,1.1); s.chimney(CU+7,CV,8.6,10.6,1.1)
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 10.2m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
