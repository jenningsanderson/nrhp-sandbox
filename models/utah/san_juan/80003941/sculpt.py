#!/usr/bin/env python3
"""Goulding's Trading Post (Off UT 47, Gouldings).
Evidence: Goulding's Trading Post (1924): two-story flat-roofed locally quarried coursed sandstone block, porch most of front width open on top/enclosed below, smaller 1923 gable-roofed stone storage building behind not modelled; 1960s motel complex excluded (Section 7; Photos pp.1-4 viewed).
MATCH: Nearest 755c33bc 84 m2 at 16.1 m (<=25 m convergence, assumptive); named Goulding's Lodge traces (751/1312 m2, 115+ m) rejected as motel complex. Identity held, anchor unverified.
Frame u at -26 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="80003941"; NAME="Goulding's Trading Post"; GERS="755c33bc-b652-4ee7-a64c-2d9f09ee9660"
ANG=-26; EAVE=6.4; TOTAL=6.8
WALL=[0.62, 0.45, 0.33, 1]; ROOF=[0.4, 0.32, 0.26, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-110.20346380000001, 37.006574275)
FOOTPRINTS=[
 {'gersId': '755c33bc-b652-4ee7-a64c-2d9f09ee9660', 'version': 1, 'outline': [[-110.2033748, 37.0065652], [-110.2035254, 37.0066286], [-110.2035499, 37.0065866], [-110.2034051, 37.0065167], [-110.2033748, 37.0065652]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000028b5bc17048d5bc056a5e320d7804240f139668f068d5bc0f01bba34d9804240a9e628f6068d5bc0c1cb67d4d7804240bc15d396048d5bc05db00a8ad580424028b5bc17048d5bc056a5e320d7804240",-110.20346380000001,37.006574275)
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
    s.box(a-0.25,b+0.25,c0-0.25,d0+0.25,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # regular front openings both floors; sides two per floor
    W(((a,c0),(b,c0)),[0.14,0.38,0.62,0.86],0.95,3.9,5.6,'rect')
    W(((a,d0),(b,d0)),[0.25,0.5,0.75],0.95,1.0,2.5,'rect')
    W(((a,d0),(b,d0)),[0.25,0.5,0.75],0.95,3.9,5.6,'rect')
    for seg in (((b,c0),(b,d0)),((a,c0),(a,d0))):
        W(seg,[0.3,0.7],0.9,1.0,2.5,'rect'); W(seg,[0.3,0.7],0.9,3.9,5.6,'rect')
    # porch most of front width: enclosed below, open balcony above
    pa,pb=a+0.6,b-0.6
    s.walls(pa,pb,c0-2.1,c0,0.4,3.0,sides='SEW')
    s.box(pa-0.1,pb+0.1,c0-2.2,c0,3.0,3.18,mat='trim')  # balcony deck
    W(((pa,c0-2.1),(pb,c0-2.1)),[0.18,0.82],0.95,1.0,2.5,'rect')
    W(((pa,c0-2.1),(pb,c0-2.1)),[0.5],1.2,0.4,2.55,'door')
    s.steps(((pa,c0-2.1),(pb,c0-2.1)),0.5,w=2.0,top=0.4,n=3)
    s.rail(((pa,c0-2.05),(pb,c0-2.05)),3.18,4.1,n=14)
    s.rail(((pa,c0-2.05),(pa,c0)),3.18,4.1,n=4)
    s.rail(((pb,c0-2.05),(pb,c0)),3.18,4.1,n=4)
    W(((a,c0),(b,c0)),[0.5],1.1,3.18,5.4,'door')  # balcony door
    s.band(a,b,c0,d0,EAVE-0.35,EAVE-0.05,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m, total 7.6 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
