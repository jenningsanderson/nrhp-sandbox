#!/usr/bin/env python3
"""Heber Second Ward Meetinghouse (1st West and Center Sts., Heber City).
Evidence: 1913-15 Heber Second Ward Meetinghouse, now Catholic church: English Gothic parish style, brick trimmed in stone, large square buttressed crenellated vestry tower with corbelled Gothic arches and doorway arch, deep eaves, hammer/collar-beam front gable, large Gothic stained-glass window on north gable, recessed Gothic chapel windows, recessed wall panels and buttresses, rectangle plan. Photos p.1 viewed (west side looking north). Section 7 read.
MATCH: Top candidate named 'Saint Lawrence Catholic Church' score 36.2, 333 m2, 3.8 m; nomination states now used by Catholic Church, name convergence outweighs small 2.6 margin over unnamed south neighbour. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="78002706"; NAME='Heber Second Ward Meetinghouse'; GERS="83d3fbcd-9140-445d-91b3-af2a11e28c38"
ANG=0; EAVE=7.2; TOTAL=11.9
WALL=[0.6, 0.28, 0.22, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.28, 0.22, 0.48, 1]; TEXTURE="brick"
ANCHOR=(-111.414952625, 40.507430575)
FOOTPRINTS=[
 {'gersId': '83d3fbcd-9140-445d-91b3-af2a11e28c38', 'version': 2, 'outline': [[-111.4148691, 40.5075399], [-111.4150301, 40.5075425], [-111.4150361, 40.5073212], [-111.4148752, 40.5073187], [-111.4148691, 40.5075399]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be2720378dda5bc022f54311f7404440c29668da8fda5bc0406a1327f7404440330a93f38fda5bc0a348ade6ef404440f9fab5508dda5bc01a93b4d1ef404440be2720378dda5bc022f54311f7404440",-111.414952625,40.507430575)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.7,mat='trim')
    s.walls(U0,U1,V0,V1,0.7,7.2)
    s.roof_gable(U0,U1,V0,V1,7.2,10.6,axis='v',over=0.55)
    W((U0,V1),(U1,V1),[0.5],2.0,2.6,6.6,'gothic')
    W((U0,V1),(U1,V1),[0.5],1.5,0.7,2.8,'gothic')
    for t in (0.16,0.38,0.62,0.84):
        W((U0,V0),(U0,V1),[t],1.15,2.2,6.2,'gothic'); W((U1,V0),(U1,V1),[t],1.15,2.2,6.2,'gothic')
    W((U0,V0),(U1,V0),[0.3,0.7],1.1,2.2,6.0,'gothic')
    s.box(U0-0.4,U0+3.6,V1-4.2,V1+0.2,0,11.2,mat='wall')
    s.band(U0-0.4,U0+3.6,V1-4.2,V1+0.2,10.7,11.25,mat='trim',off=0.15)
    for t in (0.05,0.3,0.55,0.8,0.97): s.box(U0-0.4+4.0*t-0.28,U0-0.4+4.0*t+0.28,V1-0.15,V1+0.45,11.25,11.9,mat='trim')
    W((U0-0.4,V1+0.2),(U0+3.6,V1+0.2),[0.5],1.3,0.7,3.2,'gothic')
    W((U0-0.4,V1+0.2),(U0+3.6,V1+0.2),[0.5],0.9,5.8,8.6,'gothic')
    for t in (0.05,0.27,0.5,0.73,0.95):
        for (h0,h1,off) in ((0,2.4,0.85),(2.4,4.6,0.62),(4.6,6.4,0.4)):
            s.box(U0-off,U0+0.15,V0+Dp*t-0.42,V0+Dp*t+0.42,h0,h1,mat='trim')
            s.box(U1-0.15,U1+off,V0+Dp*t-0.42,V0+Dp*t+0.42,h0,h1,mat='trim')
    s.brackets(((U0,V1+0.3),(U1,V1+0.3)),7.0,n=8)
    s.steps(((U0,V1),(U1,V1)),0.5,w=3.0,top=0.7,n=4)

    # stage-5: hammer-beam gable, tower emphasis, deep eaves
    s.box(U0+1.2,U1-1.2,V1-0.05,V1+0.22,7.55,7.9,mat='trim')
    s.box(CU-0.16,CU+0.16,V1-0.05,V1+0.22,7.9,10.35,mat='trim')
    for i in range(7):
        t=i/6
        s.box(CU-3.4+3.4*t-0.14,CU-3.4+3.4*t+0.14,V1-0.02,V1+0.2,7.85+1.55*t,8.12+1.55*t,mat='trim')
        s.box(CU+3.4-3.4*t-0.14,CU+3.4-3.4*t+0.14,V1-0.02,V1+0.2,7.85+1.55*t,8.12+1.55*t,mat='trim')
        s.box(U0+0.2+(Wd/2-0.2)*t-0.12,U0+0.2+(Wd/2-0.2)*t+0.12,V1+0.35,V1+0.6,7.1+3.5*t,7.38+3.5*t,mat='trim')
        s.box(U1-0.2-(Wd/2-0.2)*t-0.12,U1-0.2-(Wd/2-0.2)*t+0.12,V1+0.35,V1+0.6,7.1+3.5*t,7.38+3.5*t,mat='trim')
    s.cone(CU,V1+0.48,0.16,10.55,11.35,mat='trim',seg=8)
    s.brackets(((U0,V1+0.45),(U1,V1+0.45)),7.05,n=12)
    W((U0-0.4,V1+0.2),(U0+3.6,V1+0.2),[0.5],1.45,3.55,5.55,'gothic')
    for (h0,h1,off) in ((0,3.2,0.75),(3.2,6.4,0.52),(6.4,9.2,0.32)):
        s.box(U0-0.4-off,U0-0.15,V1-0.3,V1+0.45,h0,h1,mat='trim')
        s.box(U0+3.35,U0+3.6+off,V1-0.3,V1+0.45,h0,h1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m, tower total 11.9 m from photo proportion; Overture height 5.33 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
