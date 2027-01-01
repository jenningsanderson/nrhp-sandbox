#!/usr/bin/env python3
"""Bonner, William, House (110 E. Main, Midway).
Evidence: 1877 William Bonner House, John Watkins: 1.5-story brick cross-wing L-plan, forward projecting gable intersected by side wing, central hall, rear kitchen ell, scroll-cut bargeboards and small dormer on north front of side wing, decorative round-arch paired windows on principal gables at ground and upper levels, front/side porches with classical posts, brick painted dark red, white cut-sandstone quoins; barn and stone granary outbuildings NOT modelled. Photos p.1 viewed (northwest corner). Section 7 read. Front modelled south to Main St; orientation inference labelled.
MATCH: Top candidate score 34.5 but margin only 2.1 over 59 m2 outbuilding candidate; house-size convergence (146 m2) over barn/granary-scale traces. Identity held (small margin).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86001361"; NAME='Bonner, William, House'; GERS="c47f9df3-b4e3-40a0-97d9-d9cac4791d1d"
ANG=0; EAVE=4.6; TOTAL=8.2
WALL=[0.6, 0.26, 0.2, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.469858675, 40.51186665)
FOOTPRINTS=[
 {'gersId': 'c47f9df3-b4e3-40a0-97d9-d9cac4791d1d', 'version': 2, 'outline': [[-111.4697928, 40.5118831], [-111.469793, 40.5119379], [-111.4699354, 40.5119376], [-111.469935, 40.5118337], [-111.4698943, 40.5118338], [-111.4698942, 40.5118119], [-111.4698122, 40.5118121], [-111.4698125, 40.5118831], [-111.4697928, 40.5118831]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005cf9d11511de5bc003f0aa6285414440f1b8a81611de5bc09d0a5d2e87414440e48eed6b13de5bc0dfcbd82b87414440bb0f406a13de5bc0ce3e45c483414440ebc48abf12de5bc063fe1bc58341444020651fbf12de5bc0101a660d83414440c290306711de5bc03a99130f8341444021b0726811de5bc003f0aa62854144405cf9d11511de5bc003f0aa6285414440",-111.469858675,40.51186665)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(CU-2.6,CU+2.6,V0,CV+1.5,0.55,4.6)
    s.walls(U0,U1,CV+1.5,V1,0.55,4.6)
    s.roof_gable(CU-2.6,CU+2.6,V0,CV+2.5,4.6,8.2,axis='v',over=0.5)
    s.roof_gable(U0,U1,CV+1.5,V1,4.6,7.8,axis='u',over=0.5)
    W((CU-2.6,V0),(CU+2.6,V0),[0.5],1.1,0.55,2.9,'door')
    W((CU-2.6,V0),(CU+2.6,V0),[0.18,0.82],0.95,1.05,2.95,'arch'); W((CU-2.6,V0),(CU+2.6,V0),[0.36,0.64],0.75,3.8,5.6,'arch')
    W((U0,CV+1.5),(U1,CV+1.5),[0.14,0.86],1.0,1.05,2.95,'arch'); W((U0,CV+1.5),(U1,CV+1.5),[0.14,0.86],0.9,3.6,4.9)
    W((U0,CV+1.5),(U0,V1),[0.5],0.95,1.05,2.95); W((U1,CV+1.5),(U1,V1),[0.5],0.95,1.05,2.95)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.95)
    s.dormer(CU-4.2,CV+3.2,'S',4.3,w=1.4,h=1.7,depth=1.5)
    for u,v in [(CU-2.35,V0+0.3),(CU+2.35,V0+0.3),(U0+0.3,V1-0.3),(U1-0.3,V1-0.3)]:
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.55,4.6,mat='trim')
    s.roof_shed_v(CU-2.9,CU+2.9,V0-1.9,V0,2.95,3.45,over=0.2)
    for t in (0.08,0.5,0.92): s.column(CU-2.9+5.8*t,V0-1.65,0.55,3.0,0.1)
    s.chimney(CU+3.4,CV+3,6.4,8.6,0.72,mat='wall'); s.chimney(CU-3.4,CV+3,6.4,8.6,0.72,mat='wall')
    s.brackets(((CU-2.6,V0-0.25),(CU+2.6,V0-0.25)),4.45,n=7)
    s.roof_shed_u(U1,U1+1.8,CV-1,CV+2.5,3.0,3.45,over=0.2)
    for t in (0.1,0.9): s.column(U1+1.55,CV-1+3.5*t,0.55,3.05,0.1)

    # stage-5: supported side porch, front capitals/rail, east bay
    s.box(U1,U1+1.8,CV-1,CV+2.5,0.28,0.57,mat='trim')
    s.rail(((U1+1.55,CV-0.75),(U1+1.55,CV+2.25)),0.57,1.45,n=8)
    for t in (0.1,0.5,0.9):
        v=CV-1+3.5*t; s.column(U1+1.55,v,0.57,3.05,0.11)
        s.box(U1+1.37,U1+1.73,v-0.18,v+0.18,2.82,3.06,mat='trim')
    for t in (0.08,0.5,0.92):
        u=CU-2.9+5.8*t; s.box(u-0.18,u+0.18,V0-1.83,V0-1.47,2.76,3.0,mat='trim')
    s.rail(((CU-2.7,V0-1.65),(CU+2.7,V0-1.65)),0.55,1.42,n=12)
    s.box(U1,U1+1.1,CV+3.1,V1-0.7,0.9,3.4,mat='wall')
    W((U1+1.1,CV+3.1),(U1+1.1,V1-0.7),[0.3,0.7],0.8,1.15,3.0,'arch')
    s.roof_hip(U1-0.15,U1+1.4,CV+2.85,V1-0.45,3.4,4.2,0.72,over=0.2)
    s.brackets(((U1+0.95,CV+3.1),(U1+0.95,V1-0.7)),0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
