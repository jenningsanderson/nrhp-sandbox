#!/usr/bin/env python3
"""Laughlin, Ben, Water Tank House-Garage (83002337), E of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). Continuous facade approx 26 ft: left low one-story garage approx 18 ft long, shallow shingled gable roof, garage about 15 ft wide at rear extending about 9 ft beyond rear wall of tank house, double X-framed wooden garage door full height offset right of garage front, horizontal planks in gable; right approx 9-ft-square water tank house approx 16 ft tall, shingled pyramidal roof, centered horizontal casement just below midpoint of facade with flush concrete lintel, door to tank chamber inside garage. Photo: view from east, garage left with X door, stone tank tower right.
MATCH: Size-convergent candidate chosen over nearer merged outline: 9.0x5.0 m / 43 m2 at 16.6 m matches documented 7.9 m facade + garage depth, vs 396 m2 merged outline 9.5 m away rejected as farmstead fabric. Identity flagged unsure-match; facade orientation approximate. Chosen GERS 035c201a-6a3e-4827-9dc6-884c792a8ff4 v4, score 23.4, dist 16.6 m, area 43.2 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.3860821, 42.6747416), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002337"; NAME='Laughlin, Ben, Water Tank House-Garage'; GERS="035c201a-6a3e-4827-9dc6-884c792a8ff4"
ANG=0; EAVE=2.9; TOTAL=5.6
WALL=[0.3, 0.26, 0.21, 1]; ROOF=[0.33, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.3860821,42.6747416)
FOOTPRINTS=[{'gersId': '035c201a-6a3e-4827-9dc6-884c792a8ff4', 'version': 4, 'outline': [[-114.3860266, 42.6747625], [-114.3861365, 42.6747641], [-114.3861377, 42.6747207], [-114.3860278, 42.6747191], [-114.3860266, 42.6747625]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000b598e9a8b4985cc09a081b9e5e564540afd2dd75b6985cc0e70187ab5e5645402c50e67ab6985cc09537763f5d5645403216f2adb4985cc0473e0a325d564540b598e9a8b4985cc09a081b9e5e564540",-114.3860821,42.6747416)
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
    s.walls(-4.5,0.5,-2.5,2.5,0,2.9)
    s.roof_gable(-4.5,0.5,-2.5,2.5,2.9,4.3,axis='v',over=0.35,gable='trim')
    s.walls(0.5,3.3,-1.4,1.4,0,4.3)
    s.pyramid(1.9,0,1.75,1.75,4.3,5.6,mat='roof')

def openings(s):
    door(s,-1.6,-2.5,2.2,0,-1,h0=0.05,h1=2.6)
    op(s,1.9,-1.4,1.15,1.7,2.35,0,-1)
    op(s,-4.5,0,0.8,1.0,2.2,-1,0)
    op(s,1.9,1.4,0.9,1.7,2.35,0,1)

def details(s):
    s.band(0.5,3.3,-1.4,1.4,0,0.4,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.6m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
