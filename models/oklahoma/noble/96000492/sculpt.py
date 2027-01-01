#!/usr/bin/env python3
"""Sumner School (96000492), Co. Rd. N3300, 2 mi. N of US 64, Morrison.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. Sumner School L-shaped one-story partial basement, four sections: 1920-21 red-brick Commercial classroom/auditorium approx 75x75 ft north-facing gable centre flanked flat-roof parapet sections, Mission pediment, large windows, chimney; 1940-41 WPA buff sandstone gym 93x72 ft hipped barrel roof SE at right angle; 1945 brick connector, 1954 concrete-block shed addition. Photos N/W viewed.
MATCH: score90 point-in area1319m2 L footprint 52.8x44.8 fits complex; model brick north + stone gym SE + connector within footprint, complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 44m at 0deg, v depth 52m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000492"; NAME="Sumner School"; GERS="6303cb7e-68d3-461d-a7ac-1ab5516a2e94"
ANG=0; EAVE=5.4; TOTAL=8.2; W=44; D=52; OU=0; OV=0
WALL=[0.46, 0.22, 0.17, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-97.1229744,36.31844983)
FOOTPRINTS=[{'gersId': '6303cb7e-68d3-461d-a7ac-1ab5516a2e94', 'version': 4, 'outline': [[-97.1227255, 36.3184186], [-97.1228811, 36.318419], [-97.12288, 36.3187064], [-97.1232233, 36.3187072], [-97.123224, 36.3185279], [-97.1231087, 36.3185276], [-97.1231091, 36.3184217], [-97.1229267, 36.3184213], [-97.1229268, 36.3183953], [-97.1229804, 36.3183955], [-97.122981, 36.318229], [-97.1227262, 36.3182284], [-97.1227255, 36.3184186]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a8380ebcda4758c014b8d0f0c1284240fa72b048dd4758c067b62bf4c128424047551344dd4758c051830e5fcb284240bce6fae3e24758c0f77fc465cb2842404485eae6e24758c089aeb085c528424099165003e14758c0cb6f2c83c5284240c295fd04e14758c01aebd10ac22842408813f307de4758c0c6ec7607c228424053735e08de4758c09d595c2dc128424023032fe9de4758c0c7d8092fc1284240e141b3ebde4758c0c4d155babb28424031d7fdbeda4758c047544db5bb284240a8380ebcda4758c014b8d0f0c1284240",-97.1229744,36.31844983)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U0+22,V1-21,V1,0,5.6); s.box(U0,U0+22,V1-21,V1,5.6,5.95,mat='roof')
    s.walls(U0+6,U0+16,V1-21,V1,5.6,7.0); s.roof_gable(U0+6,U0+16,V1-21,V1,7.0,8.2,axis='v',over=0.3)
    s.walls(U1-23,U1,V0,V0+21,0,6.2,mat='trim'); s.roof_hip(U1-23,U1,V0,V0+21,6.2,8.0,5.0,over=0.3)
    s.walls(U0+16,U1-14,V0+16,V1-14,0,4.2,mat='accent'); s.box(U0+16,U1-14,V0+16,V1-14,4.2,4.5,mat='roof')
    # Stage 2: openings/features
    s.win(((U0,V1),(U0+22,V1)),.5,2.0,0.25,3.4,'door')
    for t in (.14,.3,.7,.86): s.win(((U0,V1),(U0+22,V1)),t,2.9,0.95,4.65)
    for t in (.18,.38,.58,.78):
     s.win(((U1-23,V0+21),(U1,V0+21)),t,1.95,1.9,5.55); s.win(((U1,V0),(U1-23,V0)),t,1.95,1.9,5.55)
    for t in (.3,.6,.85): s.win(((U0,V1-21),(U0,V1)),t,1.7,1.3,4.2)
    # Stage 3: materials/refinement
    s.chimney(U0+20.5,V1-2,5.6,10.2,0.95)
    s.band(U0,U0+22,V1-21,V1,5.15,5.6,mat='trim',off=0.12)
    s.box(U0+8,U0+14,V1,V1+0.25,6.2,7.3,mat='trim')
    s.steps(((U0,V1),(U0+22,V1)),.5,w=3.2,top=0.55,n=3)
    # Stage 5 fix: differentiate four sections - deep red-brick classroom
    # block, buff trim-material WPA stone gym, accent concrete connector
    # (above), Mission pediment enlarged, shed addition, gym stone band.
    s.box(U0+7.2,U0+14.8,V1-0.1,V1+0.55,5.55,6.35,mat='trim')
    s.pyramid(U0+11,V1+0.2,3.9,0.55,6.35,7.35,mat='trim')
    s.band(U1-23,U1,V0,V0+21,5.55,6.05,mat='accent',off=0.16)
    s.walls(U1-12,U1,V0+21,V0+28,0,3.3,mat='accent'); s.roof_shed_v(U1-12,U1,V0+21,V0+28,3.3,3.85,over=0.25)
    for t in (.3,.55,.8): s.win(((U0+16,V1-14),(U1-14,V1-14)),t,1.7,1.35,3.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.2m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
