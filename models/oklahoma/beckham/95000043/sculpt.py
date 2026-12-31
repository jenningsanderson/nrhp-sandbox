#!/usr/bin/env python3
"""Casa Grande Hotel (95000043), 103 E. Third St., Elk City.
Evidence read/viewed: 1928 four-story Spanish Eclectic Casa Grande Hotel 100x140ft buff brick, corner Third St/Route 66, arched windows, double-door arched side entry south with Bedford stone surround carved shields rope design, arched metal canopy on chains, small central window segmental arch + wrought iron balconet above, 50ft one-story buff brick section adjacent north with storefronts, front ground storefronts + flat metal awning + clerestory, basket-weave brick panel above clerestory, upper zone three bays two windows each (centre small, outer large) limestone sills soldier lintels, plain cornice recessed patterned brick, stepped parapet centre cast concrete coping, south row five arched casements limestone rope surrounds carved urn/floral, row 6/6 double-hung above. Photo looking E viewed.
MATCH: score 90.0 point-in-footprint, area 1505.9m2, L-shaped 44.1x42.6m incl. one-story north section; identity confident, merged L flagged in massing.
Frame: u at 89.41deg from east, u -23.62..20.5m, v -21.34..21.25m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000043"; NAME="Casa Grande Hotel"; GERS="83fc422a-59f4-423f-9673-29386e9fecea"
ANG=89.41; EAVE=13.6; TOTAL=14.7; U0=-23.62; U1=20.5; V0=-21.34; V1=21.25; W=U1-U0; D=V1-V0
WALL=[0.7,0.58,0.42,1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-99.40451355,35.41203745)
FOOTPRINTS=[
 {'gersId': '83fc422a-59f4-423f-9673-29386e9fecea', 'version': 2, 'outline': [[-99.4047504, 35.4118258], [-99.4042811, 35.4118219], [-99.404278, 35.4120636], [-99.4045142, 35.4120657], [-99.4045122, 35.4122229], [-99.4047454, 35.4122248], [-99.4047504, 35.4118258]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bfc2386ee7d958c0145333b5b6b4414005b9d5bddfd958c067237c94b6b44140821fd5b0dfd958c09fef0280beb4414020f1868fe3d958c0d4a6a091beb4414050752387e3d958c0c61451b8c3b44140360d4059e7d958c0d14c41c8c3b44140bfc2386ee7d958c0145333b5b6b44140",-99.40451355,35.41203745)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U0+30.5,V0,V1,0,EAVE)
    s.walls(U0+30.5,U1,V1-19.5,V1,0,4.35)
    s.box(U0,U0+30.5,V0,V1,EAVE-0.2,EAVE,mat='roof')
    s.box(U0+30.5,U1,V1-19.5,V1,4.18,4.38,mat='roof')
    # Stage 2: openings/features
    segF=((U0,V1),(U0+30.5,V1))
    for t in (0.16,0.30,0.46,0.54,0.70,0.84):
        for h0 in (5.3,8.1,10.9): s.win(segF,t,1.15 if t not in (0.46,0.54) else 0.85,h0,h0+1.85)
    for t in (0.22,0.62): s.win(segF,t,4.6,0.25,3.25)
    segS=((U0,V0),(U0,V1))
    for t in (0.18,0.34,0.50,0.66,0.82): s.win(segS,t,1.15,1.35,3.35,'arch')
    for t in (0.18,0.34,0.50,0.66,0.82): s.win(segS,t,1.1,4.35,6.15)
    for t in (0.25,0.5,0.75):
        for h0 in (8.1,10.9): s.win(segS,t,1.15,h0,h0+1.85)
    s.win(segS,0.5,1.9,0.15,3.45,'arch')
    # Stage 3: materials/refinement
    s.box(U0-0.15,U1,V1+0.02,V1+1.05,3.42,3.62,mat='accent')
    s.band(U0,U0+30.5,V0,V1,4.55,5.05,mat='accent',off=0.08)
    s.band(U0,U0+30.5,V0,V1,13.05,13.6,mat='trim',off=0.12)
    s.box(U0+12.2,U0+18.3,V1-0.1,V1+0.18,13.6,14.35,mat='wall')
    s.box(U0-1.05,U0+0.05,(V0+V1)/2-1.65,(V0+V1)/2+1.65,3.55,3.78,mat='accent')
    s.win(((U0-0.02,(V0+V1)/2-1.1),(U0-0.02,(V0+V1)/2+1.1)),0.5,0.95,4.65,6.05,'arch')
    segN=((U0+30.5,V1),(U1,V1))
    for t in (0.28,0.72): s.win(segN,t,4.2,0.25,3.2)
# Stage 5 fix: blank slab swallows hotel three-bay upper zone + north storefront section
    for i in range(7):
        uu=U0+i*30.5/6; s.box(uu-0.45,uu+0.45,V1-0.05,V1+0.4,4.55,13.6,mat='trim')
    for t in (0.16,0.3,0.46,0.54,0.7,0.84):
        uu=U0+t*30.5
        for h0 in (5.3,8.1,10.9): s.win(((uu-1.1,V1+0.02),(uu+1.1,V1+0.02)),0.5,1.45,h0-0.15,h0+2.0)
    s.band(U0,U0+30.5,V0,V1,4.45,5.2,mat='accent',off=0.2)
    s.band(U0,U0+30.5,V0,V1,12.95,13.75,mat='trim',off=0.22)
    s.box(U0+30.5,U1,V1,V1+1.1,3.35,3.68,mat='accent')
    s.box(U0+33,U1-3,V1+0.02,V1+0.3,3.75,4.45,mat='accent')
    for t in (0.28,0.72): s.win(((U0+30.5,V1+0.02),(U1,V1+0.02)),t,5.2,0.2,3.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.6m/total 14.7m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
