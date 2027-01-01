#!/usr/bin/env python3
"""Duncan Armory (96001490), 100 ft. from jct. of 14th St. and unmarked alley between Fuqua Park and Ash Ave., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1935-37 WPA Duncan Armory, one-story 120x140 ft native sandstone, south barrel-roof drill hall roll roofing, flat tar/gravel north admin/garage, parapeted north entrance bay with piers, corner pilasters arched towers at drill-hall corners, narrow vertical steel hopper windows, overhead vehicle doors, 1992 concrete steps/ramp. Photo viewed: stone entry bay with MUSEUM sign, steps, barrel behind.
MATCH: REJECTED small 77 m2 neighbour; chose 1839 m2 footprint named 'Stephens County Historical Museum' (armory's museum reuse, photo MUSEUM sign), bbox 45x43 m vs documented 42.7x36.6 m. Score 4.7 dist 35.3 m; identity by name+size convergence, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 83.9deg, u -22.5..22.4 m, v -20.8..21.8 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001490"; NAME="Duncan Armory"; GERS="e5bf57f5-ca1f-48a6-8a8b-edd0e48a91e3"
ANG=83.85; EAVE=5.6; TOTAL=9.0; W=44.9; D=42.6
U0=-22.51; U1=22.43; V0=-20.80; V1=21.84
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.28, 0.27, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-97.96580790,34.50566340)
FOOTPRINTS=[
 {'gersId': 'e5bf57f5-ca1f-48a6-8a8b-edd0e48a91e3', 'version': 2, 'outline': [[-97.9655571, 34.505839], [-97.9659958, 34.5058843], [-97.9660699, 34.5054895], [-97.9656088, 34.5054408], [-97.9655571, 34.505839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ebba01b0cb7d58c04b051555bf404140b2440ce0d27d58c0a90716d1c04041409989d816d47d58c0577c43e1b3404140b52eda88cc7d58c03408bd48b2404140ebba01b0cb7d58c04b051555bf404140",-97.96580790,34.50566340)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: modelled at documented 120x140 ft inside oversize bbox;
    # faceted barrel drill-hall roof, arched corner towers, enlarged
    # parapeted entry bay with sign panel, overhead doors, pilasters.
    s=UVSculptor(PTS,T,_th)
    A,B=U0,U0+36.6              # 120 ft; v span 42.6 m = 140 ft
    J=A+25.0                    # barrel drill hall A..J, flat admin J..B
    F1=((A,V1),(B,V1)); B1=((B,V0),(A,V0)); Lf1=((A,V1),(A,V0)); Rt1=((B,V0),(B,V1))
    s.walls(A,J,V0,V1,0,5.6); s.walls(J,B,V0,V1,0,6.0)
    prof=[(V0,5.6),(V0+8.5,7.6),(V0+17.0,8.65),((V0+V1)/2,9.0),(V1-17.0,8.65),(V1-8.5,7.6),(V1,5.6)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):                # faceted barrel
        s.roof_shed_v(A,J,v0,v1,h0,h1,over=0.06)
    for u in (A,J):                                           # arched end walls
        for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
            s.seg((u,v0),(u,v1),5.6,min(h0,h1),mat='wall')
            s.box(u-0.14,u+0.14,v0,v1,min(h0,h1),max(h0,h1),mat='wall')
    s.box(J,B,V0,V1,6.0,6.35,mat='roof')                      # flat admin/garage
    s.band(J,B,V0,V1,6.0,6.6,mat='wall',off=0.1)              # parapet
    for t in [i/10 for i in range(1,10)]:                     # narrow steel windows
        s.win(F1,t,0.8,1.8,4.8); s.win(B1,t,0.8,1.8,4.8)
    for t in (0.16,0.34,0.66,0.84): s.win(Rt1,t,0.9,1.7,4.7)
    s.win(Rt1,0.5,1.7,0.55,3.6,'door')
    for t in (0.25,0.5,0.75): s.win(Lf1,t,0.8,1.8,4.8)
    s.win(F1,0.86,3.2,0.1,3.5,'door'); s.win(B1,0.14,3.2,0.1,3.5,'door')
    # parapeted entry bay with piers + sign panel (museum reuse sign)
    s.box(B-0.5,B+0.85,-2.6,2.6,0,7.35,mat='wall')
    s.box(B-0.5,B+1.0,-1.9,1.9,7.35,7.95,mat='trim')
    s.box(B+0.82,B+1.0,-1.55,1.55,4.3,5.05,mat='accent')
    s.box(B+0.5,B+0.9,-3.1,-2.55,0,6.4,mat='wall'); s.box(B+0.5,B+0.9,2.55,3.1,0,6.4,mat='wall')
    for u,v in [(A,V0),(A,V1),(J,V0),(J,V1)]:                 # arched corner towers
        s.cyl(u,v,1.25,0,6.9,mat='wall',seg=12)
        s.cone(u,v,1.35,6.9,7.9,mat='roof',seg=12)
    for u in [A+4.2*i for i in range(1,9)]:                   # pilasters, long sides
        s.box(u-0.4,u+0.4,V1-0.28,V1+0.28,0,5.9,mat='wall')
        s.box(u-0.4,u+0.4,V0-0.28,V0+0.28,0,5.9,mat='wall')
    s.steps(Rt1,0.5,w=3.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.0m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
