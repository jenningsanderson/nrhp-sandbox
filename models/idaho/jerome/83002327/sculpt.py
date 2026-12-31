#!/usr/bin/env python3
"""Schmerschall, John F., House (83002327), 248 E. Ave. A, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). 1.5-story lava-rock house 28x48 ft, front shorter side faces south, composition-shingle hipped roof, shallow hipped dormer centered front above full inset porch with two fixed horizontal windows, random rubble light brown/grayish lava, two tall interior brick chimneys, porch three lava pedestals with concrete caps supporting square white pillars, white balustrade, concrete stoop with lava side walls, double/tripartite double-hung windows, shed frame porch at back. Photo: view from southeast.
MATCH: Town-lot address; nearest outline 12.0 m away is a 1026 m2 merged block outline. Documented 8.5x14.6 m house inset offset north toward NRHP point within it; outline not filled, position approximate. Chosen GERS 98906d7e-d157-47fd-85a2-6186159de4ff v2, score 28.0, dist 12.0 m, area 1026.0 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5156169, 42.7238833), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002327"; NAME='Schmerschall, John F., House'; GERS="98906d7e-d157-47fd-85a2-6186159de4ff"
ANG=0; EAVE=3.5; TOTAL=6.4
WALL=[0.4, 0.34, 0.27, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5156169,42.7238833)
FOOTPRINTS=[{'gersId': '98906d7e-d157-47fd-85a2-6186159de4ff', 'version': 2, 'outline': [[-114.5156016, 42.7238917], [-114.5158686, 42.7238948], [-114.5158643, 42.7236643], [-114.5154394, 42.7236643], [-114.5154479, 42.7240078], [-114.5155355, 42.7240078], [-114.5155739, 42.7239874], [-114.5156038, 42.7239482], [-114.5156016, 42.7238917]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000fa70da9dffa05cc045acb47ba85c45402282bbfd03a15cc04adfb595a85c4540226bb2eb03a15cc031e42208a15c4540798489f5fca05cc031e42208a15c4540ae523019fda05cc043869f49ac5c4540541b9c88fea05cc043869f49ac5c4540f5caab29ffa05cc0a8db7e9eab5c45405fac14a7ffa05cc0c17fa955aa5c4540fa70da9dffa05cc045acb47ba85c4540",-114.5156169,42.7238833)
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
    s.walls(-8.3,0.3,-1.3,13.3,0,3.5)
    s.roof_hip(-8.3,0.3,-3.7,13.3,3.5,6.4,4.0,over=0.55)
    s.walls(-8.3,0.3,-3.7,-1.3,0,0.85)
    s.walls(-7.5,-3.5,13.3,14.5,0,2.5,mat='trim')
    s.roof_shed_v(-7.5,-3.5,13.3,14.5,3.0,2.5,over=0.2)

def openings(s):
    door(s,-6.6,-1.3,1.1,0,-1)
    for u in (-4.2,-1.4): op(s,u,-1.3,1.35,1.0,2.8,0,-1)
    for v in (1.5,5.0,8.5,11.8):
        for dv in (-0.32,0.32): op(s,-8.3,v+dv,0.55,1.1,2.8,-1,0,lintel=False); op(s,0.3,v+dv,0.55,1.1,2.8,1,0,lintel=False)
    for u in (-6.5,-4.0,-1.5): op(s,u,13.3,1.0,1.1,2.8,0,1)

def details(s):
    for u in (-8.0,-6.0,-0.2):
        s.box(u-0.32,u+0.32,-3.75,-3.15,0.85,1.25,mat='wall')
        s.column(u,-3.45,1.25,3.45,r=0.15,mat='trim')
    s.rail(((-5.8,-3.45),(-0.4,-3.45)),0.9,1.75,n=13)
    s.box(-7.4,-5.8,-4.4,-3.7,0,0.45,mat='trim')
    s.walls(-6.2,-1.8,-3.1,-0.7,4.0,5.6,mat='roof',sides='SEW')
    s.roof_hip(-6.2,-1.8,-3.1,-0.7,5.6,6.3,1.2,over=0.3)
    for u in (-5.0,-3.0): op(s,u,-3.1,1.25,4.35,5.4,0,-1,lintel=False)
    s.chimney(-6.8,4.5,3.9,7.1,w=0.8,mat='roof')
    s.chimney(-1.4,10.5,3.9,7.1,w=0.8,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.4m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
