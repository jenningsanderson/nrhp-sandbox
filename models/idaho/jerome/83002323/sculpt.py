#!/usr/bin/env python3
"""Callen, Dick, House (83002323), S of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). One-story house approx 26x32 ft, shingled gable roof wide eaves exposed rafters, dark stained shingles in gables above one-story stone walls, outset approx three-quarter porch with slightly lower gable roof offset right on gable facade, enclosed with double-hung windows, concrete stoop to front door offset left of porch, coursed rubble walls, double-hung windows with narrow concrete lintels, full-width cinder-block addition approx 12 ft across rear. Photo: view from west, gable facade with porch right.
MATCH: Nearest footprint 3.8 m from NRHP point but 21.7x9.7 m outline is far longer than documented house+porch+rear addition (approx 16.5 m); documented massing inset offset west toward the NRHP point, eastern outline not filled. Chosen GERS 0056a17c-34a7-4e36-9c95-6fe1aab239db v4, score 36.2, dist 3.8 m, area 201.6 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5179782, 42.6767907), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002323"; NAME='Callen, Dick, House'; GERS="0056a17c-34a7-4e36-9c95-6fe1aab239db"
ANG=0; EAVE=3.1; TOTAL=5.6
WALL=[0.28, 0.24, 0.2, 1]; ROOF=[0.17, 0.15, 0.13, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5179782,42.6767907)
FOOTPRINTS=[{'gersId': '0056a17c-34a7-4e36-9c95-6fe1aab239db', 'version': 4, 'outline': [[-114.5181088, 42.676747], [-114.517846, 42.6767497], [-114.5178476, 42.6768345], [-114.5181105, 42.6768317], [-114.5181088, 42.676747]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000044f1cfb128a15cc043554ca59f56454053978c6324a15cc0f689f2bb9f564540f993426a24a15cc0fa264d83a2564540b64df1b828a15cc0b332d06ba256454044f1cfb128a15cc043554ca59f564540",-114.5179782,42.6767907)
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
    s.walls(-8.0,1.8,-4.0,4.0,0,3.1)
    s.roof_gable(-8.0,1.8,-4.0,4.0,3.1,5.6,axis='u',over=0.5,gable='roof')
    s.walls(-10.2,-8.0,-0.5,4.0,0,2.7,mat='trim')
    s.roof_gable(-10.2,-8.0,-0.5,4.0,2.7,4.3,axis='u',over=0.4,gable='roof')
    s.walls(1.8,4.6,-4.0,4.0,0,2.7,mat='trim')
    s.roof_gable(1.8,4.6,-4.0,4.0,2.7,4.4,axis='u',over=0.3,gable='trim')
    s.box(4.6,9.6,-4.8,4.8,0,0.4,mat='trim')

def openings(s):
    door(s,-10.2,0.6,1.0,-1,0)
    for v in (1.9,2.85,3.65): op(s,-10.2,v,0.7,0.9,2.4,-1,0,lintel=False)
    for u in (-9.7,-8.7): op(s,u,-0.5,0.75,0.9,2.4,0,-1,lintel=False); op(s,u,4.0,0.75,0.9,2.4,0,1,lintel=False)
    op(s,-8.0,-2.2,1.0,1.0,2.6,-1,0)
    for u in (-6.0,-3.2,-0.4): op(s,u,-4.0,0.95,1.0,2.6,0,-1); op(s,u,4.0,0.95,1.0,2.6,0,1)
    for v in (-2.0,1.5): op(s,4.6,v,0.9,1.0,2.3,1,0)

def details(s):
    s.box(-11.0,-10.2,0.0,1.3,0,0.45,mat='trim')
    s.band(-8.0,1.8,-4.0,4.0,0,0.5,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.6m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
