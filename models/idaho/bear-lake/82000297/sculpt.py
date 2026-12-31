#!/usr/bin/env python3
"""Rich, Landon, House (82000297), W. 1st, South, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-25). Landon Rich house 1887 W 1st South: two-story stone+frame facing south, T plan gabled two-story lateral block rear ell east-facing intersection porch, squarish frame cabin left front contiguous entered from porch, uncoursed ruddy stone first story banked into hill, weathered shiplap upper applied wooden quoins, symmetrical facade central door flanked 2/2 sash both stories brick segmental arches below molded heads above, two-story cross-facade porch squared posts capitals spindle balustrade patterned brackets, doubled endwall windows. Log/frame barn separate not modelled. Photo front.
MATCH: Assumptive nearest chosen d1ae4960 v2 score31.2 dist8.8m area149m2 11.3x13.2m; barn on separate footprint not modelled, hence one-of-several; identity also assumptive.
Anchor = footprint ring vertex-mean (-111.4072025, 42.2251805), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000297"; NAME='Rich, Landon, House'; GERS="d1ae4960-66d5-4457-8fa4-e08f550c95c7"
ANG=0; EAVE=6.0; TOTAL=7.8
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.52, 0.4, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.4072025,42.2251805)
FOOTPRINTS=[{'gersId': 'd1ae4960-66d5-4457-8fa4-e08f550c95c7', 'version': 2, 'outline': [[-111.407134, 42.225121], [-111.407134, 42.22524], [-111.407271, 42.22524], [-111.407271, 42.225121], [-111.407134, 42.225121]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000bdc5c37b0eda5bc04852d2c3d01c4540bdc5c37b0eda5bc022e010aad41c4540fd6662ba10da5bc022e010aad41c4540fd6662ba10da5bc04852d2c3d01c4540bdc5c37b0eda5bc04852d2c3d01c4540",-111.4072025,42.2251805)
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
    s.walls(-5.5,1.0,-2.0,3.5,0,3.0,mat='roof'); s.walls(-5.5,1.0,-2.0,3.5,3.0,6.0)
    s.roof_gable(-5.5,1.0,-2.0,3.5,6.0,7.8,axis='u',over=0.45,gable='wall')
    s.walls(1.2,5.5,-3.5,1.5,0,3.2,mat='trim'); s.roof_gable(1.2,5.5,-3.5,1.5,3.2,4.9,axis='u',over=0.4,gable='trim')
    s.walls(-4.2,0.0,3.5,6.4,0,4.4,mat='trim'); s.roof_gable(-4.2,0.0,3.5,6.4,4.4,6.0,axis='v',over=0.4,gable='trim')
    s.box(-5.5,1.0,-4.25,-2.0,0,0.4,mat='trim'); s.box(-5.5,1.0,-4.25,-2.0,3.05,3.3,mat='trim')
    s.roof_shed_v(-5.5,1.0,-4.25,-2.0,5.75,6.25,over=0.3)
def openings(s):
    door(s,-2.25,-2.0,1.1,0,-1); door(s,-2.25,-2.0,1.05,0,-1,h0=3.3,h1=5.55)
    for u in (-4.35,-0.15):
     s.win(((-5.5,-2.0),(1.0,-2.0)),(u+5.5)/6.5,0.95,0.95,2.75,'arch'); op(s,u,-2.0,0.95,3.95,5.7,0,-1)
    for v in (-0.9,1.9):
     op(s,-5.5,v,0.9,0.95,2.7,-1,0); op(s,-5.5,v,0.9,3.95,5.7,-1,0)
    door(s,1.2,-2.9,1.0,-1,0); op(s,3.35,-3.5,0.9,1.0,2.55,0,-1)
    door(s,-2.1,6.4,1.05,0,1); op(s,0.0,4.95,0.9,1.2,3.0,1,0)
def details(s):
    for u in (-5.25,-3.4,-1.55,0.3,0.85):
     s.column(u,-4.05,0.4,3.05,0.11); s.column(u,-4.05,3.3,5.85,0.11)
    s.rail(((-5.5,-4.2),(1.0,-4.2)),0.4,1.25,n=15); s.rail(((-5.5,-4.2),(1.0,-4.2)),3.3,4.2,n=15)
    s.brackets(((-5.5,-4.25),(1.0,-4.25)),5.8,n=8); s.brackets(((-5.5,-4.25),(1.0,-4.25)),3.05,n=8)
    for u,v in ((-5.5,-2.0),(1.0,-2.0),(-5.5,3.5),(1.0,3.5)): s.box(u-0.2,u+0.2,v-0.2,v+0.2,3.0,6.0,mat='trim')
    s.chimney(-2.25,0.75,6.9,8.35,0.75,mat='wall')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 7.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
