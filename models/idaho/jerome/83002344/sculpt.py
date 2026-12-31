#!/usr/bin/env python3
"""Jerome City Pump House (83002344), 600 Block of E. B St., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). Tall one-story shed-roofed pump house approx 42x38ft facade on longer dimension, low false front, side walls three stepdowns, centered interior brick chimney, offset right tall double sliding wooden door with small door cut in, offset left triple-fold garage door with six-pane panel above and continuous concrete lintel, two boarded rectangular windows between doors, single square window each other wall, concrete lintels/lug sills, rubble walls approx 14ft front to 10ft rear, wood and concrete painted white. Photo from south: false front, two white doors, boarded windows, ivy.
MATCH: Top candidate 731m2 merged complex rejected; chosen 139m2/11.9x11.8m at 10.8m converges with documented 12.8x11.6m plan. Chosen GERS 854ea9ba-a546-44b9-856f-d6297e2c6b68 v2, score 29.2, dist 10.8 m, area 138.6 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5096566, 42.7225847), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="83002344"; NAME='Jerome City Pump House'; GERS="854ea9ba-a546-44b9-856f-d6297e2c6b68"
ANG=0; EAVE=4.3; TOTAL=4.9
WALL=[0.36, 0.3, 0.26, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5096565500,42.7225847500)
FOOTPRINTS=[{'gersId': '854ea9ba-a546-44b9-856f-d6297e2c6b68', 'version': 2, 'outline': [[-114.509728, 42.7226384], [-114.5097284, 42.7225314], [-114.5095851, 42.7225311], [-114.5095847, 42.7226381], [-114.509728, 42.7226384]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c07630629fa05cc0b96a436a7f5c4540eaf5dd639fa05cc0a3aaaee87b5c4540d9c1d20a9da05cc0e46b2ae67b5c4540b04225099da05cc0fa2bbf677f5c4540c07630629fa05cc0b96a436a7f5c4540",-114.5096565500,42.7225847500)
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
def shed_dormer(s,u,v,sgn,w=1.9,base=3.0):
    v1=v-sgn*1.7
    s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+1.55,mat='trim')
    s.roof_shed_v(u-w/2,u+w/2,min(v,v1),max(v,v1),base+1.55 if sgn<0 else base+2.05,base+2.05 if sgn<0 else base+1.55,over=0.15)
    op(s,u,v,w*0.72,base+0.25,base+1.35,0,sgn,lintel=False)
def dormer_eave(s,u,v,sgn,base=5.0):
    v1=v-sgn*1.5
    s.walls(u-0.65,u+0.65,min(v,v1),max(v,v1),base,base+1.5,mat='wall')
    s.roof_gable(u-0.65,u+0.65,min(v,v1),max(v,v1),base+1.5,base+2.25,axis='v',over=0.15,gable='wall')
    op(s,u,v,0.8,base+0.2,base+1.3,0,sgn,lintel=False)

def massing(s):
    s.walls(-5.9,5.9,-5.9,5.9,0,4.3); s.roof_shed_v(-5.9,5.9,-5.9,5.9,4.3,3.4,over=0.25); s.box(-5.9,5.9,-6.15,-5.85,4.3,4.9,mat='wall')
def openings(s):
    door(s,3.4,-5.9,3.0,0,-1,h0=0.05,h1=3.4); door(s,-3.6,-5.9,3.0,0,-1,h0=0.05,h1=3.1); op(s,-0.7,-5.9,0.9,1.7,2.9,0,-1); op(s,0.7,-5.9,0.9,1.7,2.9,0,-1); op(s,-5.9,0,1.0,1.9,3.0,-1,0); op(s,5.9,0,1.0,1.9,3.0,1,0); op(s,0,5.9,1.0,1.7,2.8,0,1)
def details(s):
    s.chimney(0,0.5,3.6,5.6,w=0.8,mat='wall'); s.band(-5.9,5.9,-5.9,5.9,4.05,4.3,mat='trim',off=0.07); s.box(-5.9,-4.6,-6.1,-5.9,0,3.6,mat='wall'); s.box(4.6,5.9,-6.1,-5.9,0,3.6,mat='wall')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 4.9m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
