#!/usr/bin/env python3
"""Loop C Comfort Station (N. Campground, Bryce Canyon National Park, Bryce Canyon).
Evidence: Loop C Comfort Station (HS-36), North Campground Bryce Canyon: one-story rectangular log building, ventral saddle notches flush ends, cement-mortar daubing, side-facing gable wood-shingle roof doubled every fifth course, exposed rafter ends, pipe vents, central utility entry with vertical tongue-and-groove door, hopper frosted windows (Section 7; Photos pp.1-2 viewed).
MATCH: Nearest 2400ccec 50 m2 at 68.0 m; size/type convergence with Loop D station (47 m2) and campground-loop pattern, and Bryce Inn (184 m from this trace, large irregular building) rejected as owner of this trace. Identity held, anchor unverified.
Frame u at -41 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="95000428"; NAME='Loop C Comfort Station'; GERS="2400ccec-51af-4322-bd52-5464a7991763"
ANG=-41; EAVE=2.8; TOTAL=4.4
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.28, 0.2, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-112.16645355, 37.63642345)
FOOTPRINTS=[
 {'gersId': '2400ccec-51af-4322-bd52-5464a7991763', 'version': 2, 'outline': [[-112.166397, 37.6364086], [-112.1664596, 37.6364704], [-112.1665101, 37.6364383], [-112.1664475, 37.6363765], [-112.166397, 37.6364086]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c3499a3fa60a5cc053f245d675d14240bc862a46a70a5cc09f6fb0dc77d14240097dfa19a80a5cc0ff356acf76d1424010406a13a70a5cc0b2b8ffc874d14240c3499a3fa60a5cc053f245d675d14240",-112.16645355,37.63642345)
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
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.55,gable='wall')
    # frosted hopper windows, regular; central utility door on end
    W(((a,c0),(b,c0)),[0.18,0.5,0.82],0.85,1.65,2.45,'rect')
    W(((a,d0),(b,d0)),[0.18,0.5,0.82],0.85,1.65,2.45,'rect')
    W(((a,c0),(a,d0)),[0.3,0.7],0.85,1.65,2.45,'rect')
    W(((b,c0),(b,d0)),[0.5],1.1,0.4,2.55,'door')
    W(((b,c0),(b,d0)),[0.16,0.84],0.8,1.65,2.45,'rect')
    s.steps(((b,c0),(b,d0)),0.5,w=1.8,top=0.4,n=3)
    s.walls(b+0.15,b+1.65,CV+0.8,CV+0.95,0.4,2.2,sides='NS')  # privacy screen, perpendicular
    for i in range(6): s.band(a,b,c0,d0,0.65+i*0.42,0.73+i*0.42,mat='accent',off=0.035)  # log courses/daubing
    for uu,vv in ((a,c0),(a,d0),(b,c0),(b,d0)):  # saddle-notch log ends
        for i in range(5):
            s.box(uu-0.16,uu+0.16,vv-0.16,vv+0.16,0.55+i*0.48,0.78+i*0.48,mat='accent')
    for uu in (CU-Wd*0.22,CU+Wd*0.22):  # pipe vents, not chimney
        s.cyl(uu,CV,0.09,TOTAL-0.5,TOTAL+0.45,mat='accent',seg=8)
    s.brackets(((a,c0),(b,c0)),EAVE,n=9); s.brackets(((a,d0),(b,d0)),EAVE,n=9)  # exposed rafter ends
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8 m, total 4.4 m from Section 7/photo proportion and footprint scale; Overture height 2.6307106018066406 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
