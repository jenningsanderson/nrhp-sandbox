#!/usr/bin/env python3
"""Ricketts, Julian T., House (83002328), SE of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). 1.5-story English cottage approx 44x30 ft, basement, steep shingled gable roof with intersecting gable offset right of front exposure, light gray stucco with half-timbering in gables above one-story stone walls, high narrow rear dormer, exterior stone/concrete-block chimney left gable wall, pair of double-hung windows centered in peak of each of three gables, varied double-hung/casement windows, centered round-top front door with round arch of dressed stone, large horizontal window left of door, pair of small windows right, corner casement pairs. Photo: view from east, cross gable right with half-timbering, arched door center.
MATCH: Point-in-footprint; 12.0x10.3 m / 98 m2 outline vs documented 13.4x9.1 m, cross-gable plan compressed to outline (wrong-shape in detail). Chosen GERS 50baf3bb-d5a3-4431-90b1-45d82a6c76c8 v4, score 90.0, dist 0.0 m, area 98.3 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.4215536, 42.6806913), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002328"; NAME='Ricketts, Julian T., House'; GERS="50baf3bb-d5a3-4431-90b1-45d82a6c76c8"
ANG=0; EAVE=3.3; TOTAL=7.0
WALL=[0.33, 0.28, 0.23, 1]; ROOF=[0.22, 0.19, 0.16, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.4215536,42.6806913)
FOOTPRINTS=[{'gersId': '50baf3bb-d5a3-4431-90b1-45d82a6c76c8', 'version': 4, 'outline': [[-114.4215597, 42.6807201], [-114.4216241, 42.6807212], [-114.4216266, 42.6806451], [-114.4215489, 42.6806437], [-114.4215482, 42.6806647], [-114.4214823, 42.6806635], [-114.4214799, 42.6807352], [-114.4215592, 42.6807366], [-114.4215597, 42.6807201]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000f13389d5fa9a5cc06c9d13d621574540262da6e3fb9a5cc0d1d84ddf21574540ea8722eefb9a5cc06157ee601f5745408cca3ca8fa9a5cc03ddd2f551f574540032c4da5fa9a5cc05505590520574540f195e590f99a5cc05b0a48fb1f574540f79ad486f99a5cc0369ebe5422574540fd5470d3fa9a5cc05a187d6022574540f13389d5fa9a5cc06c9d13d621574540",-114.4215536,42.6806913)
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
    s.walls(-4.5,3.0,-6.0,6.0,0,3.3)
    s.roof_gable(-4.5,3.0,-6.0,6.0,3.3,7.0,axis='v',over=0.4,gable='trim')
    s.walls(3.0,6.0,0.5,6.0,0,3.3)
    s.roof_gable(3.0,6.0,0.5,6.0,3.3,6.6,axis='u',over=0.4,gable='trim')

def openings(s):
    door(s,3.0,-0.6,1.15,1,0,h1=2.5)
    op(s,3.0,-3.6,1.9,1.1,2.4,1,0)
    op(s,6.0,2.0,1.2,1.0,2.5,1,0); op(s,6.0,4.4,1.2,1.0,2.5,1,0)
    op(s,4.5,0.5,1.1,1.0,2.5,0,-1)
    for v in (-4.5,-1.5,2.0,4.8): op(s,-4.5,v,0.95,1.0,2.6,-1,0)
    for u in (-3.0,0.0): op(s,u,-6.0,0.95,1.0,2.6,0,-1); op(s,u,6.0,0.95,1.0,2.6,0,1)
    for dv in (-0.35,0.35): op(s,6.0,3.25+dv,0.55,4.0,5.2,1,0,lintel=False)
    for du in (-0.35,0.35): op(s,-0.75+du,-6.0,0.55,4.2,5.4,0,-1,lintel=False); op(s,-0.75+du,6.0,0.55,4.2,5.4,0,1,lintel=False)

def details(s):
    s.box(-5.4,-4.5,-1.2,-0.2,0,6.2,mat='wall')
    s.box(-5.5,-4.4,-1.3,-0.1,6.2,6.45,mat='trim')
    s.walls(0.6,2.0,3.9,5.7,4.2,6.0,mat='trim',sides='EWN')
    s.roof_gable(0.6,2.0,3.9,5.7,6.0,6.65,axis='u',over=0.15,gable='trim')
    op(s,0.6,4.8,0.75,4.7,5.85,-1,0,lintel=False)
    for v,h in ((1.2,4.75),(2.0,5.7),(3.25,6.55),(4.5,5.7),(5.3,4.75)): s.box(6.0,6.14,v-0.08,v+0.08,3.3,h,mat='roof')
    s.box(6.0,6.14,1.55,4.95,4.55,4.72,mat='roof')
    for u,h in ((-3.2,4.3),(-2.0,5.35),(-0.75,6.85),(0.5,5.35),(1.8,4.3)): s.box(u-0.08,u+0.08,-6.14,-6.0,3.3,h,mat='roof')
    s.box(-2.6,1.1,-6.14,-6.0,4.55,4.72,mat='roof')
    import math as _m
    for i in range(9):
        a0=_m.pi*i/9; a1=_m.pi*(i+1)/9
        s.B.g.quad('accent',P(s.T(3.1,-0.6),2.5),P(s.T(3.1,-0.6+0.58*_m.cos(a0)),2.5+0.58*_m.sin(a0)),P(s.T(3.1,-0.6+0.58*_m.cos(a1)),2.5+0.58*_m.sin(a1)),P(s.T(3.1,-0.6),2.5),normal=[1,0,0])
        s.B.g.quad('trim',P(s.T(3.06,-0.6+0.58*_m.cos(a0)),2.5+0.58*_m.sin(a0)),P(s.T(3.06,-0.6+0.72*_m.cos(a0)),2.5+0.72*_m.sin(a0)),P(s.T(3.06,-0.6+0.72*_m.cos(a1)),2.5+0.72*_m.sin(a1)),P(s.T(3.06,-0.6+0.58*_m.cos(a1)),2.5+0.58*_m.sin(a1)),normal=[1,0,0])
    s.box(3.0,4.1,-1.5,0.3,0,0.4,mat='trim')
    s.band(-4.5,3.0,-6.0,6.0,0,0.55,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 7.0m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
