#!/usr/bin/env python3
"""Cotton Belt Railroad Office Building (08000727), 312 E. Broad St., Texarkana.
Evidence: c1910 two-story brick/stucco vernacular Italianate Cotton Belt office, flat tar roof stucco parapet dentil cornice, front center two-story bay with brick pilasters (also outer corners), entry + arched 2nd window center, plate-glass storefronts flanking, three arched bays each side second story with metal grills above, cornice band above first floor, blank NW side, rear arched windows + loading dock. Section 7 read.
MATCH: score 24.1 dist 15.9m area 1236m2 nearest, 42.2x30.4m; assumptive <=25m, oversize/possibly merged downtown block flagged identity_held.
Frame: u width 42.2m at -150deg, v depth 30.4m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000727"; NAME="Cotton Belt Railroad Office Building"; GERS="77f8ab9d-57b7-4ffd-885c-27f601ec2196"
ANG=-150; EAVE=8.0; TOTAL=8.9; W=42.2; D=30.4
U0=-24.9; U1=17.3; V0=-18.1; V1=12.3
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.45, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-94.03969867,33.42437717)
FOOTPRINTS=[
 {'gersId': '77f8ab9d-57b7-4ffd-885c-27f601ec2196', 'version': 2, 'outline': [[-94.0399537, 33.424442], [-94.0398607, 33.4243023], [-94.0397985, 33.4242088], [-94.0396157, 33.4242935], [-94.0394041, 33.4243916], [-94.0395593, 33.4246248], [-94.0399537, 33.424442]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000abb6f6998e8257c040868e1d54b6404053b9e4138d8257c00d0fab894fb6404083fb010f8c8257c0745655794cb640401ffa4910898257c0e333d93f4fb640400335c698858257c03b59c57652b640402bf0ba23888257c00789fe1a5ab64040abb6f6998e8257c040868e1d54b64040",-94.03969867,33.42437717)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,8.0)
    s.box(U0,U1,V0,V1,8.0,8.25,mat='roof')
    s.band(U0,U1,V0,V1,8.0,8.9,mat='wall',off=0.05)
# STAGE2
    s.win(F,0.5,1.8,0.2,3.6,'door'); s.win(F,0.5,1.5,4.8,7.6,'arch')
    for t in (0.14,0.26,0.38,0.62,0.74,0.86): s.win(F,t,1.6,4.8,7.6,'arch')
    for t in (0.22,0.36,0.64,0.78): s.win(F,t,3.2,0.5,3.8)
    for t in (0.25,0.45,0.65,0.85): s.win(B,t,1.5,4.8,7.5,'arch')
    s.win(B,0.4,2.6,0.2,3.4,'door')
    for t in (0.3,0.6): s.win(R,t,1.3,4.8,7.4,'arch')
# STAGE3
    for u in (U0+0.6,-7.5,-1.0,5.5,U1-0.6):
        s.box(u-0.45,u+0.45,V1,V1+0.35,0,8.0,mat='accent')  # brick pilasters
    s.band(U0,U1,V0,V1,4.15,4.5,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,8.55,8.9,mat='trim',off=0.16)
    s.brackets(F,8.55,n=24)
    for t in (0.14,0.26,0.38,0.5,0.62,0.74,0.86):
        u=U0+t*(U1-U0); s.box(u-0.9,u+0.9,V1,V1+0.14,7.65,8.15,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.9m from nomination form, storey count and photo proportion; Overture height 4.52m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
