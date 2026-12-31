#!/usr/bin/env python3
"""Mandl, Joseph, House (83002333), 800 N. Fillmore St., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). 1.5-story lava-rock residence 30x38 ft, full basement, lateral shingled roof, roof overhangs full porch on west, centered gabled dormers south and north, centered brick chimney, dark red shingles on gables/dormers, one-story bay offset left of center on north with three-panel window and shingled pent roof, two windows in each gable, two small horizontal windows in each dormer, full west porch stone walls concrete coping enclosed with dark red siding and nine-pane window panels, recessed entrance, small shed frame addition north. Photo: view from southwest, south dormer, enclosed west porch.
MATCH: Nearest footprint 0.9 m from point but 17.1x11.2 m / 185 m2 vs documented 9.1x11.6 m house+porch; documented massing inset, outline not filled. Chosen GERS f2c25be6-d9af-4862-a9aa-1731f7e4e53e v4, score 39.1, dist 0.9 m, area 185.4 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5087717, 42.7311822), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002333"; NAME='Mandl, Joseph, House'; GERS="f2c25be6-d9af-4862-a9aa-1731f7e4e53e"
ANG=0; EAVE=3.5; TOTAL=6.6
WALL=[0.34, 0.29, 0.24, 1]; ROOF=[0.34, 0.15, 0.12, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5087717,42.7311822)
FOOTPRINTS=[{'gersId': 'f2c25be6-d9af-4862-a9aa-1731f7e4e53e', 'version': 4, 'outline': [[-114.5086692, 42.7312326], [-114.5088757, 42.731231], [-114.5088742, 42.7311317], [-114.5086677, 42.7311333], [-114.5086692, 42.7312326]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e19e42098ea05cc07062a307995d4540aa4e626b91a05cc0236937fa985d4540cdb1176591a05cc0d1483ab9955d45400502f8028ea05cc01f42a6c6955d4540e19e42098ea05cc07062a307995d4540",-114.5087717,42.7311822)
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
    s.walls(-2.5,7.5,-4.6,4.6,0,3.5)
    s.roof_gable(-2.5,7.5,-4.6,4.6,3.5,6.6,axis='u',over=0.5,gable='roof')
    s.walls(-5.7,-2.5,-4.6,4.6,0,2.9,mat='roof')
    s.roof_shed_u(-5.7,-2.5,-4.6,4.6,2.9,3.6,over=0.3)
    s.box(-8.2,-5.7,-5.3,5.3,0,0.4,mat='trim')
    s.walls(0.5,3.5,4.6,5.5,0,2.6)
    s.roof_shed_v(0.5,3.5,4.6,5.5,2.9,2.6,over=0.2)

def openings(s):
    door(s,-5.7,0,1.05,-1,0)
    for v in (-3.2,-1.7,1.7,3.2):
        op(s,-5.7,v,1.15,0.9,2.5,-1,0,lintel=False)
        s.box(-5.82,-5.7,v-0.04,v+0.04,0.9,2.5,mat='trim'); s.box(-5.82,-5.7,v-0.57,v+0.57,1.66,1.74,mat='trim')
    for u in (-0.5,2.5,5.5): op(s,u,-4.6,1.0,1.1,2.8,0,-1)
    for u in (-0.5,5.5): op(s,u,4.6,1.0,1.1,2.8,0,1)
    op(s,2.0,5.5,2.2,1.0,2.4,0,1)
    for v in (-1.8,1.8): op(s,7.5,v,0.95,1.1,2.8,1,0); op(s,7.5,v,0.8,4.1,5.1,1,0,lintel=False)
    for u in (0.0,3.0,6.0): op(s,u,-4.6,0.85,0.25,0.8,0,-1,lintel=False)

def details(s):
    for sgn in (-1,1):
        v0=sgn*2.2; v1=sgn*4.4
        s.walls(0.6,4.4,min(v0,v1),max(v0,v1),4.3,5.7,mat='roof',sides='SEW' if sgn<0 else 'NEW')
        s.roof_gable(0.6,4.4,min(v0,v1),max(v0,v1),5.7,6.7,axis='v',over=0.25,gable='roof')
        for u in (1.6,3.4): op(s,u,v1,1.1,4.7,5.45,0,sgn,lintel=False)
    s.chimney(2.5,0,4.8,7.35,w=0.95,mat='roof')
    s.box(-6.6,-5.7,-0.9,0.9,0,0.45,mat='trim')
    s.band(-2.5,7.5,-4.6,4.6,0,0.7,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.6m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
