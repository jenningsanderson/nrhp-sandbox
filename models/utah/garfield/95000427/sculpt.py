#!/usr/bin/env python3
"""Rainbow Point Comfort Station and Overlook Shelter (Bryce Canyon National Park, Bryce Canyon).
Evidence: Rainbow Point Comfort Station (HS-58) and Overlook Shelter (HS-59), Bryce Canyon: comfort station one-story rectangular wood frame on native-stone footings, horizontal V-joint shiplap with vertical half-log joint covers, hip wood-shingle roof, exposed log rafter ends, six-light hopper windows, entries north/east/south with plank doors; open log overlook shelter at rim not modelled (Section 7; Photos pp.1-4 viewed).
MATCH: Two-building record: candidates 9ddcdd36 (72 m2, 35.7 m NW) and 22cf1e48 (54 m2, 42.7 m S) flank point as comfort-station/shelter pair; larger trace taken as comfort station by size convergence, identity held, anchor unverified.
Frame u at -26 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="95000427"; NAME='Rainbow Point Comfort Station and Overlook Shelter'; GERS="9ddcdd36-bf4a-4e66-bbe8-4395bad58225"
ANG=-26; EAVE=2.9; TOTAL=4.2
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.4, 0.32, 0.25, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-112.24016602500001, 37.47559015)
FOOTPRINTS=[
 {'gersId': '9ddcdd36-bf4a-4e66-bbe8-4395bad58225', 'version': 2, 'outline': [[-112.2400914, 37.475585], [-112.2402025, 37.4756421], [-112.2402406, 37.4755953], [-112.2401296, 37.4755382], [-112.2400914, 37.475585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000041c351a85d0f5cc0edbb22f8dfbc4240b77a4e7a5f0f5cc0e60c20d7e1bc4240f90a1c1a600f5cc0cfd0894ee0bc42404db38a485e0f5cc0d67f8c6fdebc424041c351a85d0f5cc0edbb22f8dfbc4240",-112.24016602500001,37.47559015)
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
    for uu in (a+0.4,b-0.4):  # native-stone footings
        for vv in (c0+0.4,d0-0.4): s.box(uu-0.45,uu+0.45,vv-0.45,vv+0.45,0,0.5,mat='trim')
    s.walls(a,b,c0,d0,0.45,EAVE)
    s.roof_hip(a,b,c0,d0,EAVE,TOTAL,2.0,over=0.45)  # wide eaves, lower ridge
    # six-light hopper windows, small, regular; plank doors N/E/S
    W(((a,c0),(b,c0)),[0.16,0.84],0.85,1.7,2.55,'rect')
    W(((a,d0),(b,d0)),[0.16,0.84],0.85,1.7,2.55,'rect')
    W(((a,c0),(a,d0)),[0.28,0.72],0.85,1.7,2.55,'rect')
    W(((a,c0),(b,c0)),[0.5],1.05,0.45,2.5,'door')
    W(((a,d0),(b,d0)),[0.5],1.05,0.45,2.5,'door')
    W(((b,c0),(b,d0)),[0.5],1.05,0.45,2.5,'door')
    s.steps(((a,c0),(b,c0)),0.5,w=1.7,top=0.45,n=3)
    # vertical half-log joint covers over V-joint shiplap
    for i in range(7):
        u=a+(b-a)*(i+0.5)/7
        s.box(u-0.07,u+0.07,c0-0.08,c0,0.45,EAVE,mat='accent')
        s.box(u-0.07,u+0.07,d0,d0+0.08,0.45,EAVE,mat='accent')
    # exposed log rafter ends under eaves
    s.brackets(((a,c0),(b,c0)),EAVE,n=11); s.brackets(((a,d0),(b,d0)),EAVE,n=11)
    s.brackets(((b,c0),(b,d0)),EAVE,n=7); s.brackets(((a,c0),(a,d0)),EAVE,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9 m, total 4.5 m from Section 7/photo proportion and footprint scale; Overture height 2.0218303203582764 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
