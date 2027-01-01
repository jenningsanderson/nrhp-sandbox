#!/usr/bin/env python3
"""Public Library of Enid and Garfield County (15000869), , Enid.
Evidence: 1964 New Formalism library, documented ~100x150ft, flat roof, scalloped/ribbed precast concrete upper story overhanging inset dark-glass ground floor on round concrete columns, PUBLIC LIBRARY lettering (not modelled). Photos viewed (south/east elevations).
MATCH: nomination coordinates wrong (no candidates); rematched in Overture dump to named 'Enid Public Library' 46x36m footprint, identity confident by name/size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (46.2m at 0.3deg), v depth 36.0m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000869"; NAME='Public Library of Enid and Garfield County'; GERS="86b0aedc-8ae7-40cf-a1ae-12073b4f3de1"
ANG=0.26; EAVE=9.2; TOTAL=9.6; W=46.2; D=36.0
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="concrete"
ANCHOR=(-97.8791446, 36.3958523125)
FOOTPRINTS=[{'gersId': "86b0aedc-8ae7-40cf-a1ae-12073b4f3de1", 'version': 2, 'outline': [[-97.8792188, 36.3959099], [-97.879409, 36.3959092], [-97.8794074, 36.3956304], [-97.8788916, 36.3956323], [-97.8788932, 36.3959112], [-97.8790587, 36.3959105], [-97.879059, 36.3959578], [-97.8792191, 36.3959572], [-97.8792188, 36.3959099]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d101ee1e457858c0d154f42cad324240b7b3af3c487858c0bf171527ad32424011b7f935487858c0d6a65604a4324240aaae8dc23f7858c0e2de4614a432424050ab43c93f7858c0600fdc37ad324240eaf06b7f427858c04ed2fc31ad3242404910ae80427858c04dccc4beae32424030213020457858c0d04ebcb9ae324240d101ee1e457858c0d154f42cad324240",-97.8791446,36.3958523125)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0+1.2,u1-1.2,v0+1.0,v1-1.0,0,4.2)
    s.box(u0,u1,v0,v1,4.2,EAVE,mat='wall')  # overhanging scalloped upper story
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.4,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.08333333333333333,2.6,0.3,3.9,'rect')
    s.win(F,0.16666666666666666,2.6,0.3,3.9,'rect')
    s.win(F,0.25,2.6,0.3,3.9,'rect')
    s.win(F,0.3333333333333333,2.6,0.3,3.9,'rect')
    s.win(F,0.4166666666666667,2.6,0.3,3.9,'rect')
    s.win(F,0.5,2.6,0.3,3.9,'rect')
    s.win(F,0.5833333333333334,2.6,0.3,3.9,'rect')
    s.win(F,0.6666666666666666,2.6,0.3,3.9,'rect')
    s.win(F,0.75,2.6,0.3,3.9,'rect')
    s.win(F,0.8333333333333334,2.6,0.3,3.9,'rect')
    s.win(F,0.9166666666666666,2.6,0.3,3.9,'rect')
    s.win(Bk,0.08333333333333333,2.6,0.3,3.9,'rect')
    s.win(Bk,0.16666666666666666,2.6,0.3,3.9,'rect')
    s.win(Bk,0.25,2.6,0.3,3.9,'rect')
    s.win(Bk,0.3333333333333333,2.6,0.3,3.9,'rect')
    s.win(Bk,0.4166666666666667,2.6,0.3,3.9,'rect')
    s.win(Bk,0.5,2.6,0.3,3.9,'rect')
    s.win(Bk,0.5833333333333334,2.6,0.3,3.9,'rect')
    s.win(Bk,0.6666666666666666,2.6,0.3,3.9,'rect')
    s.win(Bk,0.75,2.6,0.3,3.9,'rect')
    s.win(Bk,0.8333333333333334,2.6,0.3,3.9,'rect')
    s.win(Bk,0.9166666666666666,2.6,0.3,3.9,'rect')
    s.win(F,0.5,2.6,0.2,3.8,'door')
    # Stage 3: materials/refinement
    for i in range(25):
     u=u0+1+i*(u1-u0-2)/24; s.box(u-0.28,u+0.28,v0-0.28,v0+0.15,4.2,EAVE,mat='trim')  # scallop ribs
    for t in (0.08,0.25,0.42,0.58,0.75,0.92): s.column(u0+(u1-u0)*t,v0-0.2,0,4.2,0.3,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 9.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
