#!/usr/bin/env python3
"""Doughty, George V., House and Garage (83002326), NE of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). Residence: 1.5-story house with basement, shingled hipped roof, approx 30x48 ft, front on narrower dimension, full inset 8-ft porch across front, shed dormer centered above porch, corbelled red-brick chimney almost centered, wide enclosed eaves, single/paired windows with concrete lintels/lug sills, tapered square wooden porch columns. Garage approx 20x23 ft hipped roof to right and back, sliding frame door. Photo: house view from southwest, hip roof, porch columns, dormer.
MATCH: Nearest footprint 25.0 m from point, 9.8x11.0 m / 107 m2, is the house (documented width 9.1 m; depth compressed from 14.6 m to outline); the 279 m2 outline to the north is merged fabric rejected. Garage on separate/merged fabric not modelled in this script. Chosen GERS 103e1604-456b-44e7-bd6c-c10fd77ab64f v4, score 15.0, dist 25.0 m, area 107.3 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.4790290, 42.7824625), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002326"; NAME='Doughty, George V., House and Garage'; GERS="103e1604-456b-44e7-bd6c-c10fd77ab64f"
ANG=0; EAVE=3.6; TOTAL=6.6
WALL=[0.36, 0.3, 0.25, 1]; ROOF=[0.33, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.4790290,42.7824625)
FOOTPRINTS=[{'gersId': '103e1604-456b-44e7-bd6c-c10fd77ab64f', 'version': 4, 'outline': [[-114.478969, 42.782512], [-114.479089, 42.782512], [-114.479089, 42.782413], [-114.478969, 42.782413], [-114.478969, 42.782512]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000010b3976da79e5cc0205d6c5a29644540e5b7e864a99e5cc0205d6c5a29644540e5b7e864a99e5cc08d7bf31b2664454010b3976da79e5cc08d7bf31b2664454010b3976da79e5cc0205d6c5a29644540",-114.4790290,42.7824625)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True,frame=False):
    # plain dark sash quad, proud of the wall on its explicit outward normal
    du,dv=-ny,nx; o=0.07
    if frame:  # pale frame behind the dark sash, still proud of the wall
        fw=o-0.025
        pts=[(u-du*(w/2+0.11)+nx*fw,v-dv*(w/2+0.11)+ny*fw,h0-0.11),(u+du*(w/2+0.11)+nx*fw,v+dv*(w/2+0.11)+ny*fw,h0-0.11),
             (u+du*(w/2+0.11)+nx*fw,v+dv*(w/2+0.11)+ny*fw,h1+0.11),(u-du*(w/2+0.11)+nx*fw,v-dv*(w/2+0.11)+ny*fw,h1+0.11)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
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
    # Stage 6: house depth restored toward the documented 48 ft
    # (porch front -5.5 to rear wall 8.6 = 14.1 m) instead of the
    # 11.0 m outline-compressed depth; porch parapet in wall material.
    s.walls(-4.6,4.6,-3.1,8.6,0,3.6)
    s.roof_hip(-4.6,4.6,-5.5,8.6,3.6,6.6,4.2,over=0.55)
    s.walls(-4.6,4.6,-5.5,-3.1,0,0.9)
    s.walls(6.2,12.3,-0.5,6.5,0,2.7)
    s.roof_hip(6.2,12.3,-0.5,6.5,2.7,4.5,2.6,over=0.4)

def openings(s):
    door(s,-1.2,-3.1,1.05,0,-1)
    for u in (-3.4,1.2,3.4): op(s,u,-3.1,1.0,1.0,2.8,0,-1,frame=True)
    # single/paired side windows spread along the restored depth,
    # concrete lintels (op) plus outset lug sills below
    for v in (-1.6,7.2): op(s,-4.6,v,0.95,1.1,2.8,-1,0,frame=True)
    for v in (3.1,4.35): op(s,-4.6,v,0.85,1.1,2.8,-1,0,frame=True)  # west pair
    for v in (-1.6,2.2): op(s,4.6,v,0.95,1.1,2.8,1,0,frame=True)
    for v in (5.7,6.95): op(s,4.6,v,0.85,1.1,2.8,1,0,frame=True)  # east pair
    for v in (-1.6,3.1,4.35,7.2): s.box(-4.78,-4.62,v-0.62,v+0.62,0.92,1.04,mat='trim')
    for v in (-1.6,2.2,5.7,6.95): s.box(4.62,4.78,v-0.62,v+0.62,0.92,1.04,mat='trim')
    for u in (-2.8,0.2,3.0): op(s,u,8.6,0.95,1.1,2.8,0,1,frame=True)
    door(s,9.2,-0.5,2.6,0,-1,h0=0.05,h1=2.45)
    op(s,12.3,3.0,0.9,1.1,2.3,1,0); op(s,6.2,3.0,0.9,1.1,2.3,-1,0)

def details(s):
    for u in (-4.3,-1.5,1.5,4.3): s.column(u,-5.25,0.9,3.55,r=0.15,mat='trim')
    s.box(-1.9,0.5,-6.3,-5.5,0,0.45,mat='trim')
    # deeper, taller shed dormer: stone face forward over the porch
    # slope, shingled cheeks, framed windows proud on the vertical face
    s.walls(-2.2,2.2,-5.0,-2.4,4.15,5.75,mat='roof',sides='EW')
    for i in range(4): s.seg((-1.1+1.1*i,-5.0),(-2.2+1.1*i,-5.0),4.15,5.75,'wall')
    s.roof_shed_v(-2.2,2.2,-5.0,-2.4,5.75,6.35,over=0.3)
    for u in (-1.1,1.1):
        op(s,u,-5.0,1.25,4.55,5.5,0,-1,lintel=False,frame=True)
        s.box(u-0.72,u+0.72,-5.16,-5.02,5.6,5.74,mat='trim')
        s.box(u-0.025,u+0.025,-5.1,-5.04,4.57,5.48,mat='trim')
    for i in range(8): s.box(-4.6+1.15*i,-3.45+1.15*i,-5.58,-5.42,0.9,1.02,mat='trim')  # porch coping, front only
    for u in (-4.6,4.6): s.box(u-0.08,u+0.08,-5.5,-3.1,0.9,1.02,mat='trim')
    # panelised sliding garage door: battens + rail over the plain leaf
    for u in (8.15,8.85,9.55,10.25):
        s.box(u-0.04,u+0.04,-0.66,-0.58,0.1,2.4,mat='trim')
    s.box(7.95,10.45,-0.66,-0.58,1.18,1.3,mat='trim')
    s.chimney(-0.6,1.4,4.4,7.2,w=1.0,mat='roof')  # corbelled brick chimney, full size
    s.box(-1.22,0.02,0.78,2.02,6.72,6.9,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.6m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
