#!/usr/bin/env python3
"""Jerome First Baptist Church (83002339), 1st Ave., E., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). Tall one-story gable-roofed church approx 32x70 ft, high basement, corner building facing First Avenue East with long left wall paralleling North Buchanan Street, outset square tower approx two stories on front narrow dimension, main entrance double doors in high round-arched opening with sidelights and half-round transom, panel of three sash windows at mezzanine, tall round-arched louvered window in top third of tower, outset square corner columns higher than flat tower roof, shingled gable roof, six tall rectangular double-hung windows on left wall, concrete watercourses, Flemish rear gable, 1978 frame addition abutting right wall. Photo: view from southwest, stone tower, arched entry, nave left wall.
MATCH: Point-in-footprint but outline 1063 m2 / 54.8x22.0 m merges historic church with 1978 addition; documented 9.8x21.3 m church+tower inset at west/north toward NRHP point, addition omitted, outline not filled. Chosen GERS 70e05b0e-ce27-4b85-905c-f6a46a8b62e3 v2, score 90.0, dist 0.0 m, area 1063.5 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5144506, 42.7254763), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002339"; NAME='Jerome First Baptist Church'; GERS="70e05b0e-ce27-4b85-905c-f6a46a8b62e3"
ANG=0; EAVE=5.6; TOTAL=10.5
WALL=[0.31, 0.27, 0.22, 1]; ROOF=[0.35, 0.32, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5144506,42.7254763)
FOOTPRINTS=[{'gersId': '70e05b0e-ce27-4b85-905c-f6a46a8b62e3', 'version': 2, 'outline': [[-114.5146112, 42.72552], [-114.5147698, 42.7255178], [-114.5147637, 42.725337], [-114.5141009, 42.7253325], [-114.51411, 42.7254967], [-114.5142896, 42.7254989], [-114.5142911, 42.7255311], [-114.5144814, 42.7255311], [-114.5144814, 42.7254967], [-114.5146067, 42.7255011], [-114.5146112, 42.72552]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000f189d063efa05cc0064ce0d6dd5c4540fbfd07fdf1a05cc03bd56bc4dd5c4540c02a72e3f1a05cc015cac2d7d75c454007167607e7a05cc0eb1c03b2d75c4540fb22a12de7a05cc08fed6b13dd5c4540112bed1eeaa05cc05964e025dd5c4540edc73725eaa05cc08e5dfd33de5c45409ed96443eda05cc08e5dfd33de5c45409ed96443eda05cc08fed6b13dd5c45405cb3f050efa05cc024db5438dd5c4540f189d063efa05cc0064ce0d6dd5c4540",-114.5144506,42.7254763)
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
    s.walls(-24.0,-14.2,-15.0,2.0,0,5.6)
    s.roof_gable(-24.0,-14.2,-15.0,2.0,5.6,8.4,axis='v',over=0.35,gable='wall')
    s.walls(-22.6,-15.6,2.0,6.5,0,9.6)
    cap(s,-22.6,-15.6,2.0,6.5,9.6)
    s.box(-14.2,-6.5,-15.0,2.0,0,0.45,mat='trim')

def openings(s):
    door(s,-19.1,6.5,2.0,0,1,h0=0.1,h1=3.1)
    for u in (-20.3,-19.1,-17.9): op(s,u,6.5,0.85,4.0,5.4,0,1,lintel=False)
    op(s,-19.1,6.5,1.25,6.9,9.0,0,1)
    op(s,-22.6,4.2,1.1,6.9,9.0,-1,0)
    for v in (-13.0,-10.2,-7.4,-4.6,-1.8,0.6): op(s,-24.0,v,1.05,2.2,5.0,-1,0)
    for v in (-12.0,-8.0,-4.0): op(s,-24.0,v,0.9,0.5,1.6,-1,0,lintel=False)
    for u in (-22.0,-19.1,-16.2): op(s,u,-15.0,1.0,2.2,5.0,0,-1)
    op(s,-14.2,-6.0,1.0,2.2,5.0,1,0)

def details(s):
    for (u,v) in ((-22.6,6.5),(-15.6,6.5),(-22.6,2.0),(-15.6,2.0)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,10.5,mat='wall')
    s.band(-22.6,-15.6,2.0,6.5,8.9,9.15,mat='trim',off=0.09)
    s.band(-24.0,-14.2,-15.0,2.0,5.25,5.55,mat='trim',off=0.09)
    s.band(-24.0,-14.2,-15.0,2.0,1.85,2.1,mat='trim',off=0.09)
    s.box(-20.6,-17.6,6.5,7.6,0,0.35,mat='trim')
    import math as _m
    for (cu,cv,cy,r,hb,mat) in ((-19.1,6.5,6.62,0.82,3.05,'accent'),(-19.1,6.5,6.66,0.82,3.05,'trim')):
        for i in range(10):
            a0=_m.pi*i/10; a1=_m.pi*(i+1)/10
            if mat=='accent':
                s.B.g.quad(mat,P(s.T(cu,cy),hb),P(s.T(cu+r*_m.cos(a0),cy),hb+r*_m.sin(a0)),P(s.T(cu+r*_m.cos(a1),cy),hb+r*_m.sin(a1)),P(s.T(cu,cy),hb),normal=[0,0,-1])
            else:
                s.B.g.quad(mat,P(s.T(cu+r*_m.cos(a0),cy),hb+r*_m.sin(a0)),P(s.T(cu+0.98*_m.cos(a0),cy),hb+0.98*_m.sin(a0)),P(s.T(cu+0.98*_m.cos(a1),cy),hb+0.98*_m.sin(a1)),P(s.T(cu+r*_m.cos(a1),cy),hb+r*_m.sin(a1)),normal=[0,0,-1])
    for u in (-20.45,-17.75): op(s,u,6.5,0.45,0.4,3.0,0,1,lintel=False)
    for i in range(10):
        a0=_m.pi*i/10; a1=_m.pi*(i+1)/10
        s.B.g.quad('accent',P(s.T(-19.1,6.62),8.35),P(s.T(-19.1+0.63*_m.cos(a0),6.62),8.35+0.63*_m.sin(a0)),P(s.T(-19.1+0.63*_m.cos(a1),6.62),8.35+0.63*_m.sin(a1)),P(s.T(-19.1,6.62),8.35),normal=[0,0,-1])
    for h in (7.3,7.7,8.1): s.box(-19.75,-18.45,6.5,6.66,h,h+0.09,mat='trim')
    for i,w in enumerate((7.5,5.5,3.5,1.8)): s.box(-19.1-w/2,-19.1+w/2,-15.18,-15.0,5.6+i*0.62,6.05+i*0.62,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 10.5m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
