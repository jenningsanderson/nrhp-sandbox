#!/usr/bin/env python3
"""Cooke, E. V., House (83002324), NE of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). 1.5-story bungalow approx 38x40 ft with basement, lateral shingled gable roof, exposed rafters, gable dormer centered on facade roof above full inset 10-ft porch, shed dormer centered rear, clapboard gables/dormers painted light yellow, facade porch low stone walls with raised piers and four square white posts, centered front door flanked by four-window panels, concrete lintels/lug sills, brick chimney left front roof and higher stone chimney left rear, inset corner porch right rear enclosed. Photo: view from southwest.
MATCH: Nearest outline 6.3 m away is a 338 m2 merged farmstead outline (19.2x24.7 m); documented 11.6x12.2 m house inset offset west toward NRHP point, remainder not filled. Chosen GERS fa75e363-dc3b-4818-bfdf-c0c10d075b74 v4, score 33.7, dist 6.3 m, area 338.0 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.4717004, 42.7550915), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002324"; NAME='Cooke, E. V., House'; GERS="fa75e363-dc3b-4818-bfdf-c0c10d075b74"
ANG=0; EAVE=3.6; TOTAL=6.8
WALL=[0.42, 0.35, 0.27, 1]; ROOF=[0.31, 0.28, 0.25, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.4717004,42.7550915)
FOOTPRINTS=[{'gersId': 'fa75e363-dc3b-4818-bfdf-c0c10d075b74', 'version': 4, 'outline': [[-114.4716554, 42.7550865], [-114.4715901, 42.7550872], [-114.4715921, 42.7551915], [-114.4717342, 42.7551901], [-114.4717329, 42.7551192], [-114.4718241, 42.7551182], [-114.4718212, 42.7549686], [-114.4716533, 42.7549703], [-114.4716554, 42.7550865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000d67e219a2f9e5cc05793a7aca660454083273e882e9e5cc069d086b2a660454053a3a1902e9e5cc0cd5b751daa604540e759a4e4309e5cc0a9e1b611aa604540a07c30df309e5cc0754af6bea7604540bdbdb55d329e5cc0a4ce92b6a7604540cee38b51329e5cc0e240a3cfa26045403ba352912f9e5cc0c4f9e5dda2604540d67e219a2f9e5cc05793a7aca6604540",-114.4717004,42.7550915)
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
    s.walls(-9.0,2.6,-3.0,6.2,0,3.6)
    s.roof_gable(-9.0,2.6,-6.0,6.2,3.6,6.8,axis='u',over=0.55,gable='trim')
    s.walls(-9.0,2.6,-6.0,-3.0,0,0.95)
    s.walls(0.6,2.6,3.4,6.2,0,2.6,mat='trim')
    s.box(2.6,8.6,-6.0,6.2,0,0.4,mat='trim')

def openings(s):
    door(s,-3.2,-3.0,1.1,0,-1)
    for u in (-7.6,-6.2,-0.2,1.2): op(s,u,-3.0,1.05,1.0,2.7,0,-1)
    for u in (-7.0,-4.0,-1.0,1.5): op(s,u,6.2,0.95,1.1,2.7,0,1)
    for v in (-1.0,2.0,4.6): op(s,-9.0,v,0.95,1.1,2.7,-1,0); op(s,2.6,v,0.95,1.1,2.7,1,0)
    op(s,-9.0,1.6,0.8,4.3,5.4,-1,0,lintel=False); op(s,2.6,1.6,0.8,4.3,5.4,1,0,lintel=False)

def details(s):
    for u in (-8.7,-5.0,-1.4,2.3):
        s.box(u-0.28,u+0.28,-6.05,-5.55,0.95,1.35,mat='wall')
        s.column(u,-5.8,1.35,3.55,r=0.14,mat='trim')
    s.box(-4.3,-2.1,-7.0,-6.0,0,0.5,mat='trim')
    s.walls(-4.7,-1.7,-4.6,-2.6,4.4,5.9,mat='trim',sides='SEW')
    s.roof_gable(-4.7,-1.7,-4.6,-2.6,5.9,6.9,axis='v',over=0.25,gable='trim')
    for u in (-3.9,-2.5): op(s,u,-4.6,0.85,4.75,5.7,0,-1,lintel=False)
    s.walls(-4.5,-1.9,3.6,6.05,3.9,5.75,mat='trim',sides='NEW')
    s.roof_shed_v(-4.5,-1.9,3.6,6.05,6.25,5.75,over=0.2)
    for u in (-3.8,-2.6): op(s,u,6.05,0.8,4.7,5.55,0,1,lintel=False)
    s.chimney(-7.6,-1.2,3.8,6.95,w=0.55,mat='roof')
    s.chimney(-7.6,4.4,3.8,7.05,w=0.6,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.8m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
