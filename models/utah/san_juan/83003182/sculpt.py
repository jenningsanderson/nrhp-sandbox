#!/usr/bin/env python3
"""Scorup, John Albert, House (UT 47, Bluff).
Evidence: Scorup House (1903-04), Bluff: large rambling 1.5-story coursed ashlar sandstone, hip-roofed central core with pedimented gabled wings projecting pinwheel-fashion west/north/east, wood-shingle gable siding, eight window/door dormers, segmentally arched windows with keystones, round-arched principal bay, veranda/balcony removed (Section 7; Photos pp.1-4 viewed).
MATCH: Point-in-footprint 81e94937 score 90, 195 m2, margin decisive. Anchor verified.
Frame u at 11 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="83003182"; NAME='Scorup, John Albert, House'; GERS="81e94937-beb0-4b79-a3a4-532d10cb3d64"
ANG=11; EAVE=4.8; TOTAL=7.8
WALL=[0.68, 0.52, 0.4, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="ashlar"
ANCHOR=(-109.549951325, 37.285935300000006)
FOOTPRINTS=[
 {'gersId': '81e94937-beb0-4b79-a3a4-532d10cb3d64', 'version': 1, 'outline': [[-109.5500478, 37.2858838], [-109.5498548, 37.2858838], [-109.5498549, 37.2859868], [-109.5500478, 37.2859868], [-109.5500478, 37.2858838]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000270fb0fb33635bc065ba21d797a442401de32fd230635bc065ba21d797a44240e7429bd230635bc03a8b28379ba44240270fb0fb33635bc03a8b28379ba44240270fb0fb33635bc065ba21d797a44240",-109.549951325,37.285935300000006)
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
    s.walls(a+Wd*0.18,b-Wd*0.18,c0+Dp*0.18,d0-Dp*0.18,0.4,EAVE)  # hip core
    s.roof_hip(a+Wd*0.18,b-Wd*0.18,c0+Dp*0.18,d0-Dp*0.18,EAVE,TOTAL-0.6,2.2,over=0.4)
    # pinwheel gabled wings, wood-shingle gable siding (roof mat on gables)
    s.walls(a,a+Wd*0.30,CV-Dp*0.22,CV+Dp*0.22,0.4,EAVE-0.5); s.roof_gable(a,a+Wd*0.30,CV-Dp*0.22,CV+Dp*0.22,EAVE-0.5,TOTAL-1.2,axis='u',over=0.35,gable='roof')
    s.walls(b-Wd*0.30,b,CV-Dp*0.22,CV+Dp*0.22,0.4,EAVE-0.5); s.roof_gable(b-Wd*0.30,b,CV-Dp*0.22,CV+Dp*0.22,EAVE-0.5,TOTAL-1.2,axis='u',over=0.35,gable='roof')
    s.walls(CU-Wd*0.16,CU+Wd*0.16,d0-Dp*0.32,d0,0.4,EAVE-0.5); s.roof_gable(CU-Wd*0.16,CU+Wd*0.16,d0-Dp*0.32,d0,EAVE-0.5,TOTAL-1.2,axis='v',over=0.35,gable='roof')
    # segmental-arch/keystone rhythm, regular, door bay clear
    W(((a,c0),(b,c0)),[0.1,0.28,0.72,0.9],0.95,1.0,2.7,'arch')
    W(((a,d0),(b,d0)),[0.12,0.32,0.68,0.88],0.95,1.0,2.7,'arch')
    W(((b,c0),(b,d0)),[0.25,0.5,0.75],0.95,1.0,2.7,'arch')
    W(((a,c0),(a,d0)),[0.25,0.5,0.75],0.95,1.0,2.7,'arch')
    # round-arched principal bay at entry
    s.cyl(CU,c0+0.75,1.35,0.4,3.4,mat='wall',seg=14)
    s.cone(CU,c0+0.75,1.55,3.4,4.25,mat='roof',seg=14)
    W(((a,c0),(b,c0)),[0.5],1.3,0.4,2.9,'arch')
    s.steps(((a,c0-1.3),(b,c0-1.3)),0.5,w=2.0,top=0.4,n=3)
    # eight dormers: 3 south, 2 north, 2 east wing slopes, 1 west wing
    for du in (CU-Wd*0.3,CU,CU+Wd*0.3): s.dormer(du,c0+Dp*0.1,'S',EAVE-0.7,w=1.3,h=1.4,depth=1.3)
    for du in (CU-Wd*0.22,CU+Wd*0.22): s.dormer(du,d0-Dp*0.1,'N',EAVE-0.7,w=1.3,h=1.4,depth=1.3)
    s.dormer(b-Wd*0.15,CV-Dp*0.22,'S',EAVE-1.1,w=1.2,h=1.3,depth=1.2)
    s.dormer(b-Wd*0.15,CV+Dp*0.22,'N',EAVE-1.1,w=1.2,h=1.3,depth=1.2)
    s.dormer(a+Wd*0.15,CV-Dp*0.22,'S',EAVE-1.1,w=1.2,h=1.3,depth=1.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m, total 7.8 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
