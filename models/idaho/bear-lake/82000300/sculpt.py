#!/usr/bin/env python3
"""Rogers, Frederick, House (82000300), W. 2nd, North, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). Frederick Rogers house 1890s W 2nd North Queen Anne 1.5-story: steeply-pitched truncated-hip core, deep gabled ell left front shallow clipped ell left side, hip porch centred entry triple window squared battered Doric columns, one-story polygonal bay on large ell, shiplap first story/gables shaped shingles upper half-story diagonal board band, curvilinear brackets molded heads, round-headed upper windows gabled wall dormers paired right single centre, two corbelled chimneys. Photo front.
MATCH: Chosen edcbc3a8 v2 score39.9 dist0.1m area172m2 11.0x15.7m; rotated similar 952dfb53 at 14.4m rejected as neighbour.
Anchor = footprint ring vertex-mean (-111.4078850, 42.2308815), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000300"; NAME='Rogers, Frederick, House'; GERS="edcbc3a8-0d5a-4616-8eb6-f985e5e8b752"
ANG=0; EAVE=5.0; TOTAL=7.6
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.407885,42.2308815)
FOOTPRINTS=[{'gersId': 'edcbc3a8-0d5a-4616-8eb6-f985e5e8b752', 'version': 2, 'outline': [[-111.407818, 42.230952], [-111.407952, 42.230952], [-111.407952, 42.230811], [-111.407818, 42.230811], [-111.407818, 42.230952]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000172eabb019da5bc01079cbd58f1d45409e95b4e21bda5bc01079cbd58f1d45409e95b4e21bda5bc04e4700378b1d4540172eabb019da5bc04e4700378b1d4540172eabb019da5bc01079cbd58f1d4540",-111.407885,42.2308815)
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
    s.walls(-1.0,5.2,-4.0,5.0,0,3.6); s.walls(-1.0,5.2,-4.0,5.0,3.6,5.0,mat='trim')
    s.roof_hip(-1.0,5.2,-4.0,5.0,5.0,7.6,2.6,over=0.45)
    s.walls(-5.2,-1.0,-6.0,2.0,0,3.6); s.walls(-5.2,-1.0,-6.0,2.0,3.6,4.6,mat='trim')
    s.roof_gable(-5.2,-1.0,-6.0,2.0,4.6,7.0,axis='v',over=0.45,gable='wall')
    s.prism([(-4.55,-6.0),(-1.65,-6.0),(-1.0,-6.85),(-5.2,-6.85)],0,3.35,mat='wall',cap='roof')
    s.box(-1.0,5.2,-6.45,-4.0,0,0.65,mat='trim'); s.roof_hip(-1.0,5.2,-6.45,-4.0,3.45,4.45,1.7,over=0.35)
    s.walls(0.15,1.85,-4.55,-2.6,4.55,5.95,mat='trim'); s.roof_gable(0.15,1.85,-4.55,-2.6,5.95,6.75,axis='v',over=0.25,gable='trim')
    s.walls(3.15,5.05,-4.55,-2.6,4.55,5.95,mat='trim'); s.roof_gable(3.15,5.05,-4.55,-2.6,5.95,6.75,axis='v',over=0.25,gable='trim')
def openings(s):
    door(s,1.0,-4.0,1.15,0,-1,h0=0.65,h1=3.15)
    for u in (2.85,3.75,4.65): op(s,u,-4.0,0.78,1.15,3.1,0,-1)
    for u in (-4.15,-2.05): op(s,u,-6.85,1.25,1.05,2.95,0,-1)
    s.win(((-5.2,-6.0),(-1.0,-6.0)),0.5,1.35,4.85,6.25,'arch')
    s.win(((0.15,-4.55),(1.85,-4.55)),0.5,0.85,4.85,5.85,'arch')
    for u in (3.7,4.5): s.win(((3.15,-4.55),(5.05,-4.55)),(u-3.15)/1.9,0.62,4.85,5.85,'arch')
    for v in (-1.5,2.0):
     op(s,5.2,v,0.95,1.1,2.95,1,0); op(s,-5.2,v-2.5,0.95,1.1,2.95,-1,0)
    door(s,2.0,5.0,1.05,0,1)
def details(s):
    s.band(-1.0,5.2,-4.0,5.0,3.45,3.75,mat='roof',off=0.08)
    for u in (-0.7,1.1,3.0,4.9): s.box(u-0.2,u+0.2,-6.3,-5.9,0.65,3.5,mat='trim')
    s.chimney(2.1,0.5,6.7,8.25,0.75,mat='wall'); s.chimney(-3.1,-1.0,6.1,7.65,0.75,mat='wall')
    s.steps(((-1.0,-6.45),(5.2,-6.45)),0.32,w=2.2,top=0.65,n=4)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
