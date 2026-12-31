#!/usr/bin/env python3
"""Loop D Comfort Station (N. Campground, Bryce Canyon National Park, Bryce Canyon).
Evidence: Loop D Comfort Station (HS-37), North Campground Bryce Canyon: one-story rectangular log on concrete foundation, ventral saddle notches flush ends, portland-cement daubing, side-facing gable wood-shingle roof doubled every fifth course, pipe vents, east utility entry with tongue-and-groove door + four hopper windows, north/south entries with privacy screens, west four hoppers (Section 7; Photos pp.1-2 viewed).
MATCH: Nearest 9b0f2781 47 m2 at 19.1 m (<=25 m convergence, assumptive). Identity held, anchor unverified.
Frame u at -64 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="95000429"; NAME='Loop D Comfort Station'; GERS="9b0f2781-11ba-4119-bfbc-fccb84b52ed7"
ANG=-64; EAVE=2.8; TOTAL=4.4
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.28, 0.2, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-112.167059425, 37.63496015)
FOOTPRINTS=[
 {'gersId': '9b0f2781-11ba-4119-bfbc-fccb84b52ed7', 'version': 1, 'outline': [[-112.1670624, 37.6350059], [-112.1671131, 37.6349773], [-112.1670564, 37.6349144], [-112.1670058, 37.634943], [-112.1670624, 37.6350059]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000b197e26b10a5cc02fa292df47d14240ecce24fbb10a5cc0e899a8ef46d142409aa5530db10a5cc036e103e044d14240824f1839b00a5cc07de9edcf45d142400b197e26b10a5cc02fa292df47d14240",-112.167059425,37.63496015)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')  # concrete foundation
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.55,gable='wall')
    # east utility door + four hoppers; west four hoppers; no overlaps
    W(((b,c0),(b,d0)),[0.5],1.05,0.4,2.55,'door')
    W(((b,c0),(b,d0)),[0.12,0.3,0.7,0.88],0.65,1.65,2.45,'rect')
    W(((a,c0),(a,d0)),[0.14,0.38,0.62,0.86],0.7,1.65,2.45,'rect')
    s.steps(((b,c0),(b,d0)),0.5,w=1.7,top=0.4,n=3)
    # north/south entries with privacy screens, hoppers flanking
    for vv,sgn in ((c0,-1),(d0,1)):
        W(((a,vv),(b,vv)),[0.5],1.05,0.4,2.55,'door')
        W(((a,vv),(b,vv)),[0.2,0.8],0.8,1.65,2.45,'rect')
        s.walls(CU+0.9,CU+1.05,min(vv,vv+sgn*1.5),max(vv,vv+sgn*1.5),0.4,2.2,sides='EW')
    for i in range(6): s.band(a,b,c0,d0,0.65+i*0.42,0.73+i*0.42,mat='accent',off=0.035)  # log courses/daubing
    for uu,vv in ((a,c0),(a,d0),(b,c0),(b,d0)):
        for i in range(5):
            s.box(uu-0.16,uu+0.16,vv-0.16,vv+0.16,0.55+i*0.48,0.78+i*0.48,mat='accent')
    for uu in (CU-Wd*0.22,CU+Wd*0.22):  # pipe vents, not chimney
        s.cyl(uu,CV,0.09,TOTAL-0.5,TOTAL+0.45,mat='accent',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8 m, total 4.4 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
