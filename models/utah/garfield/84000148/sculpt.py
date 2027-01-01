#!/usr/bin/env python3
"""Panguitch Carnegie Library (75 E. Center St., Panguitch).
Evidence: Panguitch Carnegie Library (c.1918), 75 E Center St: one-story rectangular brick, raised basement, flat roof, symmetrical facade, raised central entrance between two 3-panel window bands with elliptical transoms/stickwork, decorative ledges on brackets, paired basement double-hung windows, dark-brick relieving arches, brick-and-frame frontispiece with piers, truncated frame piers, dentilled entablature (Section 7; Photos pp.1-2 viewed).
MATCH: Point-in-footprint 92e6638a score 90, 148 m2; named Panguitch Social Hall candidate west is the neighbouring hall, rejected. Anchor verified.
Frame u at 6 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="84000148"; NAME='Panguitch Carnegie Library'; GERS="92e6638a-0fd3-4287-a179-a348d664a765"
ANG=6; EAVE=5.4; TOTAL=5.75
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-112.4345061, 37.8229847)
FOOTPRINTS=[
 {'gersId': '92e6638a-0fd3-4287-a179-a348d664a765', 'version': 3, 'outline': [[-112.4344052, 37.8230226], [-112.4346072, 37.8230223], [-112.434607, 37.8229468], [-112.434405, 37.8229471], [-112.4344052, 37.8230226]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000097cd774bcd1b5cc0386ff7cd58e94240cba6b79ad01b5cc0793073cb58e9424036e7e099d01b5cc0862c1c5256e94240020ea14acd1b5cc0456ba05456e9424097cd774bcd1b5cc0386ff7cd58e94240",-112.4345061,37.8229847)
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
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,1.6,mat='trim')  # raised basement
    s.walls(a,b,c0,d0,1.6,EAVE)
    s.box(a-0.25,b+0.25,c0-0.25,d0+0.25,EAVE,TOTAL,mat='roof')  # flat roof stays flat
    # symmetrical facade: 3-panel bands with elliptical transoms flanking entry
    for ts in ([0.13,0.21,0.29],[0.71,0.79,0.87]):
        W(((a,c0),(b,c0)),ts,0.85,2.3,4.55,'rect')
        W(((a,c0),(b,c0)),[sum(ts)/3],2.1,4.62,4.98,'disc')  # elliptical transom
        W(((a,c0),(b,c0)),[ts[0]+0.04,ts[2]-0.04],0.8,0.55,1.35,'arch')  # paired basement windows
    # raised central entrance in brick-and-frame frontispiece with piers
    for pu in (CU-1.15,CU+1.15):
        s.box(pu-0.28,pu+0.28,c0-0.55,c0,1.6,5.0,mat='wall')
        s.box(pu-0.36,pu+0.36,c0-0.62,c0,4.95,5.2,mat='trim')
    s.box(CU-1.7,CU+1.7,c0-0.55,c0,5.2,5.45,mat='trim')  # frontispiece entablature
    W(((a,c0),(b,c0)),[0.5],1.5,1.6,4.3,'door')
    W(((a,c0),(b,c0)),[0.5],1.3,4.38,4.72,'disc')
    s.steps(((a,c0),(b,c0)),0.5,w=2.4,top=1.6,n=6)
    # sides/rear: relieving-arch windows + basement pairs, regular
    W(((a,d0),(b,d0)),[0.18,0.38,0.62,0.82],0.95,2.3,4.55,'arch')
    W(((a,d0),(b,d0)),[0.28,0.72],0.8,0.55,1.35,'arch')
    for seg in (((b,c0),(b,d0)),((a,c0),(a,d0))):
        W(seg,[0.3,0.7],0.95,2.3,4.55,'arch'); W(seg,[0.3,0.7],0.8,0.55,1.35,'arch')
    # dentilled entablature all round, no porch canopy
    s.band(a,b,c0,d0,EAVE-0.42,EAVE-0.08,mat='trim',off=0.09)
    s.brackets(((a,c0),(b,c0)),EAVE-0.42,n=22)
    s.brackets(((a,d0),(b,d0)),EAVE-0.42,n=22)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4 m, total 6.0 m from Section 7/photo proportion and footprint scale; Overture height 6.687877655029297 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
