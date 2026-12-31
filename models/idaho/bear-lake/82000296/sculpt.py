#!/usr/bin/env python3
"""Rich-Grandy Cabin (82000296), E. 2nd, South, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). Rich-Grandy cabin late 1880s E 2nd South: one-story gable frame cabin lateral ridge low proportions end chimneys hall-and-parlor profile, unusual openings pair sash centred facade single sash left main entry right eight-light door, unadorned plank frames, wide shiplap, two corbelled brick interior end chimneys, tiny gable knobs ridge ends. Photo from south.
MATCH: Chosen 52fc3e9c v1 score38.0 dist2.0m area50m2 10.2x4.9m; lateral narrow plan converges with cabin profile.
Anchor = footprint ring vertex-mean (-111.4004150, 42.2229260), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000296"; NAME='Rich-Grandy Cabin'; GERS="52fc3e9c-6c66-4fa4-9c62-9112d7f1f935"
ANG=0; EAVE=2.9; TOTAL=4.9
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.400415,42.222926)
FOOTPRINTS=[{'gersId': '52fc3e9c-6c66-4fa4-9c62-9112d7f1f935', 'version': 1, 'outline': [[-111.400353, 42.222904], [-111.400353, 42.222948], [-111.400477, 42.222948], [-111.400477, 42.222904], [-111.400353, 42.222904]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c07630629fd95bc0e412471e881c4540c07630629fd95bc0b45a608f891c45403673486aa1d95bc0b45a608f891c45403673486aa1d95bc0e412471e881c4540c07630629fd95bc0e412471e881c4540",-111.400415,42.222926)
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
    s.walls(-5.0,5.0,-2.4,2.4,0,2.9); s.roof_gable(-5.0,5.0,-2.4,2.4,2.9,4.9,axis='u',over=0.4,gable='wall')
def openings(s):
    op(s,-3.15,-2.4,0.95,0.95,2.5,0,-1)
    for u in (-0.55,0.65): op(s,u,-2.4,0.95,0.95,2.5,0,-1)
    door(s,3.35,-2.4,1.0,0,-1)
    for u in (-2.6,1.8): op(s,u,2.4,0.9,0.95,2.5,0,1)
    op(s,5.0,0,0.8,1.1,2.45,1,0); op(s,-5.0,0,0.8,1.1,2.45,-1,0)
def details(s):
    s.chimney(-4.35,0,3.9,5.65,0.68,mat='wall'); s.chimney(4.35,0,3.9,5.65,0.68,mat='wall')
    for u in (-5.25,5.25): s.cyl(u,0,0.09,4.85,5.25,mat='trim',seg=6)
    s.box(2.65,4.05,-3.15,-2.4,0,0.24,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
