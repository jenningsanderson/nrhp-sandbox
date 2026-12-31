#!/usr/bin/env python3
"""Aldridge Hotel (00000622), 20-24 E. 9th St., Shawnee.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). Ten-story (9 + setback penthouse) Commercial Style/Neo-Classical Aldridge Hotel, yellow-brown brick, limestone stringcourses/sills/cornice/portico, tripartite base2/shaft6/crown, flat roof; rectangular lower, L-plan above 2nd with NW corner open, south side100 ft east110 ft; eight bays each street elevation (south/east), arcaded 2-story lower openings round-arched mezzanine, south limestone portico paired Tuscan columns over central 2 bays, arched canopy entry. Photo viewed.
MATCH: score90 point-in-footprint area765.8, 32.3x29.8m bounds, height15.97 in Overture not used (10 stories modelled). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.3m at 0deg, v depth 29.8m, centre offset (3.25,1.4) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000622"; NAME='Aldridge Hotel'; GERS="c88d61cc-681c-4346-8025-29a139cc5e0e"
ANG=0; EAVE=32.0; TOTAL=34.0; W=32.3; D=29.8; CU=3.25; CV=1.4
WALL=[0.68, 0.52, 0.34, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-96.92257260,35.32894147)
FOOTPRINTS=[
 {'gersId': 'c88d61cc-681c-4346-8025-29a139cc5e0e', 'version': 3, 'outline': [[-96.9227103, 35.3288191], [-96.9223588, 35.3288254], [-96.9223659, 35.329089], [-96.9225756, 35.3290853], [-96.9225725, 35.3289694], [-96.9227143, 35.3289669], [-96.9227108, 35.3288352], [-96.9227103, 35.3288191]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000ac8b80af0d3b58c06b6688be16aa4140614b34ed073b58c00c8c61f316aa414085dcfb0a083b58c0973c9e961faa41409b85877a0b3b58c0148c94771faa414018ec866d0b3b58c03f3157ab1baa41404c8347c00d3b58c0b67b5e961baa4140a06a99b10d3b58c006e3964517aa4140ac8b80af0d3b58c06b6688be16aa4140",-96.92257260,35.32894147)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,7.5)
    s.walls(U0,U1,V0,CV+1.0,7.5,EAVE); s.walls(CU+1.0,U1,CV+1.0,V1,7.5,EAVE)
    s.box(U0,U1,V0,CV+1.0,EAVE,EAVE+0.5,mat='roof'); s.box(CU+1.0,U1,CV+1.0,V1,EAVE,EAVE+0.5,mat='roof')
    s.box(U1-9,U1-1,V0+1,V0+8,EAVE,TOTAL,mat='wall')
    # Stage 2
    for fl in range(7):
     h=8.6+fl*3.35
     for i in range(8): s.win(F,(i+0.5)/8,1.15,h,h+1.9); s.win(Rt,(i+0.5)/8,1.15,h,h+1.9)
     for i in range(5): s.win(Bk,(i+0.5)/8,1.15,h,h+1.9); s.win(Lf,(i+0.5)/8,1.15,h,h+1.9)
    for i in range(8):
     s.win(F,(i+0.5)/8,2.0,0.4,3.4); s.win(F,(i+0.5)/8,1.7,4.2,6.9,'arch')
     s.win(Rt,(i+0.5)/8,2.0,0.4,3.4); s.win(Rt,(i+0.5)/8,1.7,4.2,6.9,'arch')
    s.win(F,0.5,2.4,0.1,3.8,'arch')
    # Stage 3
    for h in (7.3,29.2,31.5): s.band(U0,U1,V0,V1,h,h+0.45,mat='trim',off=0.1)
    s.box(CU-4.2,CU+4.2,V0-1.7,V0,6.9,7.7,mat='trim')
    for u in (CU-3.6,CU-2.9,CU+2.9,CU+3.6): s.column(u,V0-1.45,0,6.9,0.28,mat='trim')
    s.box(CU-1.8,CU+1.8,V0-1.3,V0,3.9,4.25,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 32.0m/total 34.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
