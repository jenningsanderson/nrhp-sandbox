#!/usr/bin/env python3
"""Rich, William L., House (82000298), 34 W. 2nd, South, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). William L. Rich house 1885 34 W 2nd South: two-story frame Western Colonial classical box, low hipped roof square plan one-story hipped kitchen ell rear, three evenly-spaced bays front one broad two narrow deep, wide shiplap molded heads, broad wooden quoins all elevations, 2/2 sash main entrance left front oval transom, three corbelled interior chimneys, hip-roofed porch blocky posts crosses facade (1920s). Photo front.
MATCH: Point-in chosen 145e496a v2 score90.0 dist0.0 area234m2 17.3x19.9m L-outline incl ell/porch; main box+ell modelled within.
Anchor = footprint ring vertex-mean (-111.4029686, 42.2228347), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000298"; NAME='Rich, William L., House'; GERS="145e496a-7584-4c05-992a-111e947c1f02"
ANG=0; EAVE=6.2; TOTAL=8.0
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.402968625,42.22283475)
FOOTPRINTS=[{'gersId': '145e496a-7584-4c05-992a-111e947c1f02', 'version': 2, 'outline': [[-111.403015, 42.222865], [-111.403016, 42.222916], [-111.403077, 42.222915], [-111.403074, 42.222737], [-111.402916, 42.222738], [-111.402917, 42.22282], [-111.402867, 42.22282], [-111.402867, 42.222867], [-111.403015, 42.222865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000009336dffcad95bc026361fd7861c4540f1f09e03cbd95bc0a8e0f082881c454044317903ccd95bc0d8648d7a881c45408cf7e3f6cbd95bc0f94d61a5821c454040c23060c9d95bc0c9c9c4ad821c454028806264c9d95bc08672a25d851c4540cf68ab92c8d95bc08672a25d851c4540cf68ab92c8d95bc0c72de6e7861c454009336dffcad95bc026361fd7861c4540",-111.402968625,42.22283475)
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
    s.walls(-4.8,4.8,-6.0,3.6,0,6.2); s.roof_hip(-4.8,4.8,-6.0,3.6,6.2,8.0,3.1,over=0.45)
    s.walls(-1.0,4.0,3.6,8.6,0,3.6,mat='trim'); s.roof_hip(-1.0,4.0,3.6,8.6,3.6,5.1,1.9,over=0.4)
    s.box(-4.8,4.8,-8.45,-6.0,0,0.55,mat='trim'); s.roof_hip(-4.8,4.8,-8.45,-6.0,3.55,4.55,2.4,over=0.35)
def openings(s):
    door(s,-3.2,-6.0,1.15,0,-1,h0=0.55,h1=3.05)
    s.win(((-4.8,-6.0),(4.8,-6.0)),0.167,0.75,3.2,3.75,'disc')
    for u in (0,3.2):
     op(s,u,-6.0,1.0,1.25,3.05,0,-1)
    for u in (-3.2,0,3.2): op(s,u,-6.0,1.0,4.15,5.85,0,-1)
    for v in (-3.6,-0.6,2.2):
     op(s,-4.8,v,0.95,1.25,3.05,-1,0); op(s,-4.8,v,0.95,4.15,5.85,-1,0)
     op(s,4.8,v,0.95,1.25,3.05,1,0); op(s,4.8,v,0.95,4.15,5.85,1,0)
    door(s,1.5,8.6,1.05,0,1)
def details(s):
    for u in (-4.45,-1.6,1.6,4.45): s.box(u-0.22,u+0.22,-8.25,-7.8,0.55,3.6,mat='trim')
    for u,v in ((-4.8,-6.0),(4.8,-6.0),(-4.8,3.6),(4.8,3.6)):
     for h in (0.4,1.7,3.0,4.3,5.6): s.box(u-0.24,u+0.24,v-0.24,v+0.24,h,h+0.62,mat='trim')
    s.chimney(2.8,-1.2,7.0,8.65,0.75,mat='wall'); s.chimney(2.8,1.8,7.0,8.65,0.75,mat='wall'); s.chimney(-2.8,-1.2,7.0,8.65,0.75,mat='wall')
    s.steps(((-4.8,-8.45),(4.8,-8.45)),0.167,w=2.2,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
