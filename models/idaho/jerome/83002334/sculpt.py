#!/usr/bin/env python3
"""Lee, J.O., Honey House (83002334), 5th Ave., E., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). High one-story approx 20x35 ft building, composition-shingled hipped roof, concrete water course continuous around forming lintels for high basement windows, front on longer dimension, panel of four double-hung windows offset right of front wall with continuous concrete sill, high redwood deck with steps to front door offset left, rubble walls, frame shed addition approx 12x16 ft offset right on rear wall, placed at back of lot next to J.O. Lee house. Photo: view from south, four-window panel right, deck left.
MATCH: Nearest footprint 13.1 m from point, 9.7x10.9 m / 101 m2 vs documented 6.1x10.7 m + rear addition; documented massing inset, distinct from Lee house footprint to the east (duplicate-GERS check: separate). Chosen GERS 6e1402b6-eaf7-468f-b26a-488669a7d151 v4, score 26.9, dist 13.1 m, area 100.7 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5141971, 42.7291857), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002334"; NAME='Lee, J.O., Honey House'; GERS="6e1402b6-eaf7-468f-b26a-488669a7d151"
ANG=0; EAVE=3.4; TOTAL=6.0
WALL=[0.32, 0.27, 0.22, 1]; ROOF=[0.35, 0.32, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5141971,42.7291857)
FOOTPRINTS=[{'gersId': '6e1402b6-eaf7-468f-b26a-488669a7d151', 'version': 4, 'outline': [[-114.5141381, 42.7291383], [-114.5141407, 42.7292348], [-114.514256, 42.7292332], [-114.5142534, 42.7291366], [-114.5141381, 42.7291383]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002a487da3e7a05cc06a616067545d4540b90265aee7a05cc0748de090575d45406571ff91e9a05cc027947483575d4540d6b61787e9a05cc087a81d59545d45402a487da3e7a05cc06a616067545d4540",-114.5141971,42.7291857)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    # plain dark sash quad, proud of the wall on its explicit outward normal
    du,dv=-ny,nx; o=0.07
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.25):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof")
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])

def massing(s):
    s.walls(-5.3,5.3,-3.0,3.1,0,3.4)
    s.roof_hip(-5.3,5.3,-3.0,3.1,3.4,6.0,2.7,over=0.45)
    s.walls(0.8,5.0,3.1,5.4,0,2.6,mat='trim')
    s.roof_shed_v(0.8,5.0,3.1,5.4,3.0,2.6,over=0.25)

def openings(s):
    door(s,-3.8,-3.0,1.0,0,-1)
    for u in (-0.4,0.9,2.2,3.5): op(s,u,-3.0,1.05,1.15,2.95,0,-1)
    for v in (-1.4,1.4): op(s,-5.3,v,0.95,1.15,2.8,-1,0); op(s,5.3,v,0.95,1.15,2.8,1,0)
    for u in (-3.8,-1.4): op(s,u,3.1,0.95,1.15,2.8,0,1)
    for u in (-3.0,0.5,3.5): op(s,u,-3.0,0.85,0.3,0.85,0,-1,lintel=False)

def details(s):
    s.box(-5.6,-2.1,-5.3,-3.0,0.85,1.05,mat='roof')
    for u in (-5.4,-4.5,-3.6,-2.4): s.column(u,-5.1,0,0.85,r=0.1,mat='roof')
    for i in range(3): s.box(-4.5,-3.1,-5.3-0.42*(i+1),-5.3-0.42*i,0,0.85-0.28*i,mat='roof')
    s.rail(((-5.5,-5.15),(-4.6,-5.15)),1.05,1.85,n=5); s.rail(((-3.0,-5.15),(-2.2,-5.15)),1.05,1.85,n=5)
    s.band(-5.3,5.3,-3.0,3.1,0.9,1.28,mat='trim',off=0.12)
    s.box(-1.1,4.3,-3.16,-3.02,1.02,1.16,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
