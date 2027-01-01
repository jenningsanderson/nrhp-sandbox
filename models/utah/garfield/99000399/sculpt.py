#!/usr/bin/env python3
"""Owens Jr., William T. and Mary Isabell R., House (95 N 100 E, Panguitch).
Evidence: Owens House (c.1916), 95 N 100 E Panguitch: 1.5-story red-brick Craftsman Bungalow, full basement, raised pink sandstone foundation, brick chimney, wide eaves, front porch with steps (west elevation photo), triple casements, sandstone basement windows (Section 7; Photos pp.1-2 viewed, south + west elevations).
MATCH: Nearest 45852f33 232 m2 at 13.7 m (<=25 m convergence, assumptive; trace includes porch). Identity held, anchor unverified.
Frame u at 12 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="99000399"; NAME='Owens Jr., William T. and Mary Isabell R., House'; GERS="45852f33-3598-4329-99fc-c7d8df099062"
ANG=12; EAVE=4.1; TOTAL=6.7
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-112.43415062222223, 37.824059438888895)
FOOTPRINTS=[
 {'gersId': '45852f33-3598-4329-99fc-c7d8df099062', 'version': 3, 'outline': [[-112.4340274, 37.8240518], [-112.4340291, 37.8241171], [-112.4341078, 37.8241159], [-112.4341076, 37.8241091], [-112.4341253, 37.8241089], [-112.4341254, 37.824116], [-112.4342136, 37.8241147], [-112.4342134, 37.8241075], [-112.4342702, 37.8241066], [-112.4342679, 37.8240142], [-112.4342538, 37.8240144], [-112.4342537, 37.8240086], [-112.4341739, 37.8240098], [-112.4341737, 37.8240005], [-112.4341227, 37.8240013], [-112.4341229, 37.8240106], [-112.4340609, 37.8240116], [-112.4340619, 37.8240513], [-112.4340274, 37.8240518]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000005924dc1ac71b5cc0df9a85877ae94240ca80fd21c71b5cc085494cab7ce9424011fc146cc81b5cc08b4e3ba17ce942407c3c3e6bc81b5cc0026b30687ce9424070777bb5c81b5cc0d8eb82667ce942403ad7e6b5c81b5cc01f0e12a27ce942409fded627ca1b5cc091532a977ce942400a1f0027ca1b5cc0b471c45a7ce9424027a83c15cb1b5cc079b537537ce94240f70c970bcb1b5cc045381c4c79e942407a4a73d0ca1b5cc06fb7c94d79e94240b0ea07d0ca1b5cc0b64f221d79e94240b7515381c91b5cc0b04a332779e9424022927c80c91b5cc09eb12fd978e94240e1bc93aac81b5cc045aee5df78e94240767c6aabc81b5cc05747e92d79e942403b7e5ea7c71b5cc027c34c3679e94240233c90abc71b5cc0f7dc53837ae942405924dc1ac71b5cc0df9a85877ae94240",-112.43415062222223,37.824059438888895)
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

    # subdivide porch-inclusive trace to house mass, 1.5-story proportion
    a,b=CU-Wd*0.31,CU+Wd*0.31
    c0,d0=CV-Dp*0.36,CV+Dp*0.36
    s.box(a-0.18,b+0.18,c0-0.18,d0+0.18,0,1.15,mat='trim')  # raised pink sandstone foundation
    s.walls(a,b,c0,d0,1.15,EAVE)
    s.roof_hip(a,b,c0,d0,EAVE,TOTAL,2.6,over=0.85)  # wide eaves
    # basement windows in foundation, regular
    W(((a,c0),(b,c0)),[0.22,0.5,0.78],0.85,0.35,0.95,'rect')
    W(((a,d0),(b,d0)),[0.22,0.5,0.78],0.85,0.35,0.95,'rect')
    W(((a,c0),(a,d0)),[0.5],0.85,0.35,0.95,'rect')
    # triple casements front/back, regular groups
    for vv in (c0,d0):
        for ctr in (0.24,0.76):
            W(((a,vv),(b,vv)),[ctr-0.055,ctr,ctr+0.055],0.72,1.7,3.35,'rect')
    W(((b,c0),(b,d0)),[0.3,0.7],0.95,1.7,3.35,'rect')
    W(((a,c0),(a,d0)),[0.22,0.78],0.9,1.7,3.35,'rect')
    W(((a,c0),(a,d0)),[0.5],1.15,1.15,3.3,'door')
    # front porch west, open on columns, steps to raised entry
    s.roof_shed_u(a-2.4,a,c0+0.4,d0-0.4,3.35,3.85,over=0.35)
    s.box(a-2.4,a,c0+0.4,d0-0.4,0.9,1.15,mat='trim')
    for t in (0.08,0.5,0.92): s.column(a-2.2,c0+0.4+(d0-c0-0.8)*t,1.15,3.35,0.13)
    s.rail(((a-2.2,c0+0.4),(a-2.2,d0-0.4)),1.15,2.0,n=8)
    s.steps(((a-2.4,c0+0.4),(a-2.4,d0-0.4)),0.5,w=2.0,top=1.15,n=5)
    s.chimney(CU+Wd*0.12,CV,EAVE-0.5,TOTAL+0.7,0.8,mat='wall')  # brick chimney
    s.dormer(CU,c0+0.5,'S',EAVE-0.7,w=2.6,h=1.5,depth=1.5)
    s.dormer(CU,d0-0.5,'N',EAVE-0.7,w=2.6,h=1.5,depth=1.5)
    s.band(a,b,c0,d0,1.15,1.35,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m, total 6.2 m from Section 7/photo proportion and footprint scale; Overture height 4.870455265045166 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
