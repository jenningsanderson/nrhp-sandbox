#!/usr/bin/env python3
"""Law, Oren, House and Outbuildings (82000281), 592 Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). Oren Law hall-and-parlor house 592 Main: one-story unpainted shiplap, 45-degree gable roof lateral facade central door flanked by 2/2 sash, offset window each gable end, corbelled central chimney, square board-and-batten rear ell lean-to, stone foundation, wooden stoop. Log barn and frame outhouse behind not modelled (separate footprints). Photo from northwest.
MATCH: Point-in chosen 09332329 v1 score90.0 dist0.0 area110.5m2 10.6x11.9m; house modelled inset at hall-and-parlor scale, remainder demoted to plinth. East 95e6f156 (58.5m2) is a separate outbuilding footprint, not modelled here.
Anchor = footprint ring vertex-mean (-111.4005355, 42.2410150), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000281"; NAME='Law, Oren, House and Outbuildings'; GERS="09332329-b012-41b7-b56d-83ab49ed9c1d"
ANG=0; EAVE=3.0; TOTAL=5.4
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.40053549999999,42.241015)
FOOTPRINTS=[{'gersId': '09332329-b012-41b7-b56d-83ab49ed9c1d', 'version': 1, 'outline': [[-111.4006, 42.241062], [-111.4006, 42.240981], [-111.400471, 42.240955], [-111.400471, 42.241062], [-111.4006, 42.241062]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c4b12e6ea3d95bc078279f1edb1e4540c4b12e6ea3d95bc08bfa2477d81e4540c5ff1d51a1d95bc062670a9dd71e4540c5ff1d51a1d95bc078279f1edb1e4540c4b12e6ea3d95bc078279f1edb1e4540",-111.40053549999999,42.241015)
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
    plinth(s)
    s.walls(-4.6,4.6,-1.5,3.4,0,3.0); s.roof_gable(-4.6,4.6,-1.5,3.4,3.0,5.4,axis='u',over=0.4,gable='wall')
    s.walls(-1.5,2.5,-5.2,-1.5,0,2.5,mat='trim'); s.roof_shed_v(-1.5,2.5,-5.2,-1.5,2.35,3.05,over=0.3)
def openings(s):
    door(s,0,3.4,1.05,0,1)
    for u in (-2.9,2.9): op(s,u,3.4,0.9,1.05,2.65,0,1)
    op(s,4.6,0.4,0.9,1.05,2.65,1,0); op(s,-4.6,1.4,0.9,1.05,2.65,-1,0)
    door(s,0.5,-5.2,1.0,0,-1); op(s,-0.9,-5.2,0.85,1.0,2.3,0,-1)
def details(s):
    s.band(-4.6,4.6,-1.5,3.4,0,0.45,mat='trim',off=0.07)
    s.chimney(0,0.95,4.6,6.15,0.7,mat='wall')
    s.box(-0.85,0.85,3.4,4.25,0,0.28,mat='trim'); s.steps(((-4.6,3.4),(4.6,3.4)),0.5,w=1.9,top=0.3,n=2)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
