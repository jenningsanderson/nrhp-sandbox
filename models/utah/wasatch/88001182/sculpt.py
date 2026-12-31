#!/usr/bin/env python3
"""Huber, John, House and Creamery (Off Snake Creek Rd., Midway).
Evidence: 1878 John Huber House: one-story frame hall-parlor house, gable roof, board-and-batten walls, symmetrical facade doorway flanked by two windows, pot-rock foundation, balloon frame infilled with soft-fired brick, one-story lean-to on north side with clapboard siding, front porch removed; c.1880s 1.5-story pot-rock creamery is second building, NOT modelled. Photos p.1 viewed (northeast corner, deteriorated house). Section 7 read.
MATCH: REASSIGNED/pair convergence: candidates 76964e58 (69 m2, 45.7 m) and e8e4bd60 (53 m2, 57.2 m) west-northwest form house+creamery pair at farmstead scale; chosen larger southern trace for house, creamery trace not modelled. Identity held (distance, score 0).
Frame u at -24 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="88001182"; NAME='Huber, John, House and Creamery'; GERS="76964e58-a793-45ab-8db3-15fc318f0c25"
ANG=-24; EAVE=3.3; TOTAL=5.8
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.34, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-111.49928116666666, 40.54216503333333)
FOOTPRINTS=[
 {'gersId': '76964e58-a793-45ab-8db3-15fc318f0c25', 'version': 5, 'outline': [[-111.4993047, 40.542219], [-111.4993216, 40.54219], [-111.4992817, 40.5421761], [-111.4993156, 40.5421191], [-111.4992567, 40.5421], [-111.4992067, 40.542186], [-111.4993047, 40.542219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004d4fb39bf4df5bc08a22a46e67454440ee8b95e2f4df5bc0ef1b5f7b66454440713f3b3bf4df5bc01f16c506664544407d186bc9f4df5bc0bb849e2864454440c5b35fd2f3df5bc0af946588634544406c9ca800f3df5bc0ae2cd159664544404d4fb39bf4df5bc08a22a46e67454440",-111.49928116666666,40.54216503333333)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,CV-2.6,V1,0,0.45,mat='trim')
    s.walls(U0,U1,CV-2.6,V1,0.45,3.3)
    s.walls(U0+0.8,U1-0.8,V0,CV-2.6,0.45,2.7)
    s.roof_gable(U0,U1,CV-2.6,V1,3.3,5.8,axis='u',over=0.45)
    s.roof_shed_v(U0+0.8,U1-0.8,V0,CV-2.4,2.55,3.25,over=0.35)
    W((U1,CV-2.6),(U1,V1),[0.5],1.05,0.45,2.55,'door')
    W((U1,CV-2.6),(U1,V1),[0.18,0.82],0.9,1.0,2.5)
    W((U0,CV-2.6),(U1,CV-2.6),[0.3,0.7],0.9,1.0,2.5)
    W((U0,V1),(U1,V1),[0.3,0.7],0.9,1.0,2.5)
    W((U0+0.8,V0),(U1-0.8,V0),[0.5],0.9,1.0,2.35)
    for i in range(9): s.box(U0+Wd*i/9,U0+Wd*i/9+0.14,V1-0.05,V1+0.1,0.45,3.3,mat='accent')
    s.chimney(CU,CV+0.6,4.8,6.5,0.7,mat='trim')
    s.steps(((U1,CV-2.6),(U1,V1)),0.5,w=1.8,top=0.45,n=3)

    # stage-5: board-and-batten all walls, clapboard lean-to, foundation
    for i in range(11):
        u=U0+Wd*i/10
        s.box(u-0.07,u+0.07,V1-0.04,V1+0.12,0.45,3.3,mat='accent')
        s.box(u-0.07,u+0.07,CV-2.72,CV-2.56,0.45,3.3,mat='accent')
    for i in range(9):
        v=CV-2.6+(V1-CV+2.6)*i/8
        s.box(U0-0.12,U0+0.04,v-0.07,v+0.07,0.45,3.3,mat='accent')
        s.box(U1-0.04,U1+0.12,v-0.07,v+0.07,0.45,3.3,mat='accent')
    for i in range(6):
        h=0.72+i*0.36
        s.band(U0+0.8,U1-0.8,V0,CV-2.6,h,h+0.12,mat='accent',off=0.04)
    s.band(U0,U1,CV-2.6,V1,0.45,0.95,mat='trim',off=0.1)
    s.band(U0+0.8,U1-0.8,V0,CV-2.6,0.45,0.9,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3/ridge 5.8 m one-story hall-parlor; Overture height 2.15 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
