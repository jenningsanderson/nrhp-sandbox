#!/usr/bin/env python3
"""Budd, Charles H., House (77000726), 219 N. 3rd St., Montevideo.
Evidence: 1909 Budd House: vernacular Queen Anne, 2.5 stories on rusticated limestone base, full wrap-around colonnaded porch, two-story semicircular projecting bay on front (east) facade, shingles/wood spindles/stone/brick materials, hipped roof symmetry broken by central dormer on each facade. Section 7 read; Photos PDF viewed (east facade with porch and curved bay).
MATCH: Assumptive match: nearest footprint 16.0 m west of NRHP point on N 3rd St, score 24.0, area 243.3 m2, margin 12.3; large 18.6x13.2 m house footprint with porch fits documented massing. Identity_held flagged.
Frame: u width 18.6 m at -90 deg, v depth 13.4 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000726"; NAME="Budd, Charles H., House"; GERS="a3ef9fd4-9293-416d-8240-1b96561b5bd3"
ANG=-90; EAVE=7.0; TOTAL=10.2
U0=-9.3; U1=9.3; V0=-6.7; V1=6.7; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="wood"
ANCHOR=(-95.7233515, 44.9475355)
FOOTPRINTS=[
 {'gersId': 'a3ef9fd4-9293-416d-8240-1b96561b5bd3', 'version': 3, 'outline': [[-95.72327, 44.947451], [-95.723267, 44.947618], [-95.723433, 44.94762], [-95.723436, 44.947453], [-95.72327, 44.947451]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000630b410e4aee57c000c8091346794640abd1ab014aee57c0eb8cef8b4b79464038f6ecb94cee57c08c84b69c4b794640f12f82c64cee57c0a1bfd02346794640630b410e4aee57c000c8091346794640",-95.7233515,44.9475355)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2,over=0.45)
    s.cyl(CU,V1-0.6,2.5,0,6.9,mat='wall',seg=14)  # two-story semicircular front bay
    s.cone(CU,V1-0.6,2.85,6.9,8.3,mat='roof',seg=14)
 
    # Stage 2: openings/features
    for t in (0.14,0.3,0.7,0.86):
        s.win(F,t,0.95,1.4,3.7); s.win(F,t,0.95,4.3,6.5)
    s.win(F,0.42,1.15,0.35,3.1,'door')
    for seg in (Lf,Rt):
        for t in (0.28,0.58,0.84):
            s.win(seg,t,0.95,1.4,3.7); s.win(seg,t,0.95,4.3,6.5)
    for t in (0.3,0.55,0.8):
        s.win(Bk,t,0.95,1.5,3.7); s.win(Bk,t,0.95,4.4,6.5)
 
    # Stage 3: materials/refinement
    s.box(U0+0.4,U1-0.4,V1,V1+2.3,0.55,0.85,mat='trim')  # wrap-around porch deck, front
    s.box(U0-2.0,U0+0.4,V0+2,V1+2.3,0.55,0.85,mat='trim')
    for u in (U0+1.2,CU-3.4,CU+3.4,U1-1.2):
        s.column(u,V1+2.05,0.85,3.7,0.11)
    s.roof_shed_v(U0+0.4,U1-0.4,V1-0.2,V1+2.45,4.45,3.75)
    s.rail(((U0+0.6,V1+2.2),(U1-0.6,V1+2.2)),0.85,1.75,n=15)
    s.dormer(CU,V1-1.6,'N',7.3,w=2.2,h=1.7,depth=2.4)
    s.dormer(U0+1.6,CV,'W',7.3,w=2.0,h=1.6,depth=2.2)
    s.dormer(U1-1.6,CV,'E',7.3,w=2.0,h=1.6,depth=2.2)
    s.band(U0,U1,V0,V1,0,0.85,mat='accent',off=0.09)  # rusticated limestone base
    s.chimney(U1-2.2,CV-2,8.6,11.0,0.7)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m / hip total 10.2 m from 2.5 stories and photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
