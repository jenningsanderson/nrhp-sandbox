#!/usr/bin/env python3
"""Low, Morris, Bungalow (82000285), 48 W. Center St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). Morris Low bungalow 48 W Center 1907: one-story square-shingled, low hipped roof exposed rafters, inset porch crossing facade on squat Tuscan columns/pedestals with molded frieze, gabled dormer triple segmented lights, right-of-centre entry windows either side large central pane segmented sides, hip-roofed back porch west, corbelled brick chimney west. Photo from south.
MATCH: Point-in chosen 2363049e v2 score90.0 dist0.0 area184m2 11.3x16.4m; long NS plan with front porch converges.
Anchor = footprint ring vertex-mean (-111.4024845, 42.2272665), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000285"; NAME='Low, Morris, Bungalow'; GERS="2363049e-ce20-4c5e-9a1a-3fbce745ef0e"
ANG=0; EAVE=3.4; TOTAL=5.6
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.4024845,42.2272665)
FOOTPRINTS=[{'gersId': '2363049e-ce20-4c5e-9a1a-3fbce745ef0e', 'version': 2, 'outline': [[-111.402416, 42.227193], [-111.402416, 42.22734], [-111.402553, 42.22734], [-111.402553, 42.227193], [-111.402416, 42.227193]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c7d8092fc1d95bc0a87004a9141d4540c7d8092fc1d95bc04c89247a191d4540077aa86dc3d95bc04c89247a191d4540077aa86dc3d95bc0a87004a9141d4540c7d8092fc1d95bc0a87004a9141d4540",-111.4024845,42.2272665)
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
    s.walls(-5.4,5.4,-4.5,7.6,0,3.4); s.roof_hip(-5.4,5.4,-4.5,7.6,3.4,5.6,3.6,over=0.55)
    s.box(-5.4,5.4,-7.9,-4.5,0,0.75,mat='trim'); s.roof_shed_v(-5.4,5.4,-7.9,-4.5,3.05,3.55,over=0.35)
    s.walls(-1.9,1.9,-4.6,-1.6,3.9,5.0,mat='trim'); s.roof_gable(-1.9,1.9,-4.6,-1.6,5.0,5.95,axis='v',over=0.3,gable='trim')
    s.walls(-7.2,-5.4,3.5,6.5,0,2.6,mat='trim'); s.roof_hip(-7.2,-5.4,3.5,6.5,2.6,3.5,0.8,over=0.3)
def openings(s):
    door(s,1.2,-4.5,1.1,0,-1); op(s,-2.7,-4.5,2.3,0.95,2.85,0,-1); op(s,3.9,-4.5,1.1,0.95,2.85,0,-1)
    for u in (-1.05,0,1.05): op(s,u,-4.6,0.8,4.25,4.9,0,-1,lintel=False)
    for v in (-1.5,2.0,5.5):
     op(s,-5.4,v,0.95,1.0,2.8,-1,0); op(s,5.4,v,0.95,1.0,2.8,1,0)
    door(s,0,7.6,1.05,0,1)
def details(s):
    for u in (-5.05,-1.75,1.75,5.05):
     s.box(u-0.34,u+0.34,-7.75,-7.05,0.75,1.55,mat='trim'); s.column(u,-7.4,1.55,3.15,0.17)
    s.band(-5.4,5.4,-7.9,-4.5,2.95,3.3,mat='trim',off=0.08)
    s.chimney(-4.7,4.6,3.6,6.15,0.8,mat='wall'); s.steps(((-5.4,-7.9),(5.4,-7.9)),0.5,w=2.6,top=0.75,n=4)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
