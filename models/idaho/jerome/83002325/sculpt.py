#!/usr/bin/env python3
"""Daniels, O. J., House (83002325), S of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). One-story house approx 29x33 ft, shallow gable roof, white horizontal clapboards in gables above one-story rubble walls, 1/1 double-hung sash with flat stone arches, centered door on gable front flanked by two windows, three symmetrically spaced windows on each side wall, concrete stoop, frame addition approx 26x12 ft across rear with slightly lower gable roof. Photo: view from northeast, gable front with door/window/window, side three windows, chimney.
MATCH: Assumptive: nearest footprint 25.8 m from NRHP point, 15.2x10.1 m / 152 m2, converging with documented house+rear addition plan; no other candidate within 348 m. Identity flagged unsure-match. Chosen GERS 69870588-a3b9-41f8-ac6b-ee65e4a2b330 v4, score 14.2, dist 25.8 m, area 152.4 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5188195, 42.6546725), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002325"; NAME='Daniels, O. J., House'; GERS="69870588-a3b9-41f8-ac6b-ee65e4a2b330"
ANG=0; EAVE=3.0; TOTAL=5.0
WALL=[0.34, 0.29, 0.24, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5188195,42.6546725)
FOOTPRINTS=[{'gersId': '69870588-a3b9-41f8-ac6b-ee65e4a2b330', 'version': 4, 'outline': [[-114.518912, 42.654627], [-114.518727, 42.654627], [-114.518727, 42.654718], [-114.518912, 42.654718], [-114.518912, 42.654627]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002060adda35a15cc00f0a4ad1ca5345405723bbd232a15cc00f0a4ad1ca5345405723bbd232a15cc0200da7cccd5345402060adda35a15cc0200da7cccd5345402060adda35a15cc00f0a4ad1ca534540",-114.5188195,42.6546725)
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
    s.walls(-1.0,7.0,-4.4,4.4,0,3.0)
    s.roof_gable(-1.0,7.0,-4.4,4.4,3.0,5.0,axis='u',over=0.45,gable='trim')
    s.walls(-6.7,-1.0,-4.0,4.0,0,2.7,mat='trim')
    s.roof_gable(-6.7,-1.0,-4.0,4.0,2.7,4.5,axis='u',over=0.35,gable='trim')

def openings(s):
    door(s,7.0,0,1.0,1,0)
    for v in (-2.6,2.6): op(s,7.0,v,0.95,1.0,2.6,1,0)
    for u in (0.8,3.0,5.2): op(s,u,-4.4,0.95,1.0,2.6,0,-1); op(s,u,4.4,0.95,1.0,2.6,0,1)
    for u in (-5.5,-3.2): op(s,u,-4.0,0.85,1.0,2.3,0,-1); op(s,u,4.0,0.85,1.0,2.3,0,1)

def details(s):
    s.chimney(1.2,0,4.0,5.7,w=0.7,mat='roof')
    s.box(7.0,8.0,-1.2,1.2,0,0.35,mat='trim')
    s.band(-1.0,7.0,-4.4,4.4,0,0.45,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.0m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
