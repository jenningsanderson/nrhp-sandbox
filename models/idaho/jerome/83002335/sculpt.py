#!/usr/bin/env python3
"""Lee, J. O., House (83002335), 5th Ave., E., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). 1.5-story bungalow approx 40 ft square, shingled lateral shallow gable roof wide eaves exposed rafters, large gable dormer offset right on front roof balanced by outset sunroom approx 20x8 ft extending beyond left wall with low intersecting gable roof, gable dormer centered back roof, each dormer panel of four windows, dark brown shingled gables, panel of three windows centered in both gable walls, first-story bay left wall with pent gable roof, tapered square column on battered stone pier at sunroom entrance, nine-pane casements partially enclosing sunroom, white wood trim. Photo: view from south, sunroom left, dormer right.
MATCH: Nearest footprint 5.8 m from point, 14.5x18.1 m / 227 m2 merged outline vs documented 12.2 m square + sunroom; documented massing inset offset toward NRHP point, outline not filled. Distinct GERS from Honey House next door. Chosen GERS a4edc00f-9aef-465e-b3b0-dc62d0c446b2 v4, score 34.2, dist 5.8 m, area 226.9 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5136279, 42.7291652), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002335"; NAME='Lee, J. O., House'; GERS="a4edc00f-9aef-465e-b3b0-dc62d0c446b2"
ANG=0; EAVE=3.5; TOTAL=6.7
WALL=[0.33, 0.28, 0.23, 1]; ROOF=[0.23, 0.15, 0.1, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5136279,42.7291652)
FOOTPRINTS=[{'gersId': 'a4edc00f-9aef-465e-b3b0-dc62d0c446b2', 'version': 4, 'outline': [[-114.5135855, 42.7291294], [-114.5135292, 42.7291301], [-114.5135326, 42.7292728], [-114.5136908, 42.7292708], [-114.5136879, 42.7291486], [-114.5137066, 42.7291484], [-114.5137057, 42.7291101], [-114.5135851, 42.7291117], [-114.5135855, 42.7291294]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ca8cb795dea05cc0abc6b71c545d4540a0e293a9dda05cc0bd039722545d4540839bd6b7dda05cc061eea4cf585d45406490604fe0a05cc0c1f6ddbe585d454075b63643e0a05cc04c76c7bd545d454052afa591e0a05cc022f719bc545d45403451df8de0a05cc07657d17a535d4540a00d0a94dea05cc0c3503d88535d4540ca8cb795dea05cc0abc6b71c545d4540",-114.5136279,42.7291652)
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
    s.walls(-6.1,6.1,-4.0,8.2,0,3.5)
    s.roof_gable(-6.1,6.1,-4.0,8.2,3.5,6.7,axis='u',over=0.6,gable='roof')
    s.walls(-6.1,-0.5,-6.4,-4.0,0,2.8,mat='trim')
    s.roof_gable(-6.1,-0.5,-6.4,-4.0,2.8,4.6,axis='v',over=0.4,gable='roof')
    s.box(-6.1,6.1,8.2,11.5,0,0.4,mat='trim')
    s.walls(-6.9,-6.1,0.5,3.5,0,2.6)
    s.roof_shed_u(-6.9,-6.1,0.5,3.5,2.6,3.0,over=0.2)

def openings(s):
    for u in (-5.2,-3.9,-2.6,-1.3): op(s,u,-6.4,1.05,0.8,2.5,0,-1,lintel=False)
    door(s,0.6,-4.0,1.05,0,-1)
    for u in (3.0,4.9): op(s,u,-4.0,1.1,1.0,2.8,0,-1)
    for u in (-4.0,-1.0,2.0,5.0): op(s,u,8.2,1.0,1.0,2.8,0,1)
    for v in (-1.5,5.5): op(s,6.1,v,1.0,1.0,2.8,1,0)
    op(s,-6.9,2.0,1.8,1.0,2.4,-1,0)
    for v in (0.2,2.1,4.0): op(s,6.1,v,0.85,3.95,5.15,1,0,lintel=False); op(s,-6.1,v,0.85,3.95,5.15,-1,0,lintel=False)

def details(s):
    s.walls(1.2,5.6,-3.4,-0.6,4.2,5.6,mat='roof',sides='SEW')
    s.roof_gable(1.2,5.6,-3.4,-0.6,5.6,6.6,axis='v',over=0.3,gable='roof')
    for u in (2.0,3.0,4.0,5.0): op(s,u,-3.4,0.85,4.45,5.5,0,-1,lintel=False)
    s.walls(-1.8,2.2,5.4,8.0,4.2,5.6,mat='roof',sides='NEW')
    s.roof_gable(-1.8,2.2,5.4,8.0,5.6,6.6,axis='v',over=0.3,gable='roof')
    for u in (-1.0,0.0,1.0,1.9): op(s,u,8.0,0.8,4.45,5.5,0,1,lintel=False)
    s.box(-0.9,-0.1,-4.6,-3.8,0,0.9,mat='wall')
    s.column(-0.5,-4.2,0.9,3.3,r=0.16,mat='trim')
    s.band(-6.1,6.1,-4.0,8.2,0,0.55,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.7m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
