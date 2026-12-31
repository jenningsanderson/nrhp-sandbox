#!/usr/bin/env python3
"""LDS Stake Office Building (82000280), S. Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). 1910 former LDS Stake Office, west side S Main: approximately square 1.5-story buff-brick bungalow/Prairie/Romanesque, broad outset two-story entry pavilion east with round-arched portal and two small upper sash, pairs of segmentally-arched sash flanking, hipped roof ridge front-to-back drawn forward over entry, large hipped dormers sides/back with flared shingled sides, corbelled brick chimneys either side, rusticated red stone sills/bands on pilasters. Photo from east.
MATCH: Point-in-footprint chosen 8106f7ed v2 score90.0 dist0.0 area153.1m2 12.3x12.5m, square plan converges with text; distinct from adjacent Tithing Office 7363d788 north (82000286).
Anchor = footprint ring vertex-mean (-111.4014400, 42.2254900), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000280"; NAME='LDS Stake Office Building'; GERS="8106f7ed-6193-457d-aed6-ae8d3e9aa882"
ANG=0; EAVE=4.6; TOTAL=7.6
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.40144000000001,42.22549)
FOOTPRINTS=[{'gersId': '8106f7ed-6193-457d-aed6-ae8d3e9aa882', 'version': 2, 'outline': [[-111.401515, 42.225546], [-111.401515, 42.225434], [-111.401365, 42.225434], [-111.401365, 42.225546], [-111.401515, 42.225546]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009f76f86bb2d95bc02fdffab0de1c45409f76f86bb2d95bc007b47405db1c45409430d3f6afd95bc007b47405db1c45409430d3f6afd95bc02fdffab0de1c45409f76f86bb2d95bc02fdffab0de1c4540",-111.40144000000001,42.22549)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def plinth(s):
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    s.prism(_fp,0,0.3,mat='trim',cap='trim')
def gambrel_u(s,u0,u1,v0,v1,eave,mid,ridge,gable='roof'):
    vm=(v0+v1)/2; inset=(v1-v0)*0.24
    for (va,ha,vb,hb) in [(v0-0.4,eave,v0+inset,mid),(v1+0.4,eave,v1-inset,mid),(v0+inset,mid,vm,ridge),(v1-inset,mid,vm,ridge)]:
        s.B.roof_quad("roof",(s.T(u0-0.4,va),ha),(s.T(u1+0.4,va),ha),(s.T(u1+0.4,vb),hb),(s.T(u0-0.4,vb),hb))
    for u in (u0,u1):
        s.B.g.triangle(gable,P(s.T(u,v0),eave),P(s.T(u,v0+inset),mid),P(s.T(u,vm),ridge))
        s.B.g.triangle(gable,P(s.T(u,v1),eave),P(s.T(u,vm),ridge),P(s.T(u,v1-inset),mid))
def gambrel_v(s,u0,u1,v0,v1,eave,mid,ridge,gable='roof'):
    um=(u0+u1)/2; inset=(u1-u0)*0.24
    for (ua,ha,ub,hb) in [(u0-0.4,eave,u0+inset,mid),(u1+0.4,eave,u1-inset,mid),(u0+inset,mid,um,ridge),(u1-inset,mid,um,ridge)]:
        s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),ha),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),hb))
    for v in (v0,v1):
        s.B.g.triangle(gable,P(s.T(u0,v),eave),P(s.T(um,v),ridge),P(s.T(u0+inset,v),mid))
        s.B.g.triangle(gable,P(s.T(u1,v),eave),P(s.T(u1-inset,v),mid),P(s.T(um,v),ridge))

def massing(s):
    s.walls(-5.8,4.6,-5.9,5.9,0,4.6); s.roof_hip(-5.8,4.6,-5.9,5.9,4.6,6.6,3.2,over=0.45)
    s.walls(4.6,6.1,-2.0,2.0,0,6.4); s.roof_hip(4.6,6.1,-2.0,2.0,6.4,7.6,1.1,over=0.4)
    s.dormer(-0.6,-5.9,'S',4.1,w=2.2,h=1.5,depth=1.8); s.dormer(-0.6,5.9,'N',4.1,w=2.2,h=1.5,depth=1.8)
    s.dormer(-5.8,0,'W',4.1,w=2.2,h=1.5,depth=1.8)
def openings(s):
    s.win(((6.1,-2.0),(6.1,2.0)),0.5,1.9,0.25,3.5,'arch')
    for v in (-4.7,-3.3,3.3,4.7): s.win(((4.6,-5.9),(4.6,5.9)),(v+5.9)/11.8,0.95,1.1,3.05,'arch')
    for v in (-0.85,0.85): op(s,6.1,v,0.8,4.75,5.95,1,0)
    for u in (-4.2,-0.6,3.0):
     op(s,u,-5.9,0.95,1.1,3.0,0,-1); op(s,u,5.9,0.95,1.1,3.0,0,1)
    for v in (-3.4,3.4): op(s,-5.8,v,0.95,1.1,3.0,-1,0)
    door(s,-5.8,0,1.1,-1,0)
def details(s):
    s.band(-5.8,4.6,-5.9,5.9,0,0.55,mat='trim',off=0.08); s.band(-5.8,4.6,-5.9,5.9,4.2,4.6,mat='trim',off=0.1)
    for v in (-2.0,2.0): s.box(5.85,6.25,v-0.28,v+0.28,0,6.4,mat='wall')
    for v in (-5.15,5.15): s.chimney(-0.6,v,3.8,7.35,0.85,mat='wall')
    s.cyl(5.35,0,0.035,7.5,10.4,mat='trim',seg=6); s.steps(((6.1,-2.0),(6.1,2.0)),0.5,w=2.4,top=0.3,n=2)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
