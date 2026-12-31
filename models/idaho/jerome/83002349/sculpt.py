#!/usr/bin/env python3
"""Goff, Hugh and Susie, House (83002349), NE of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). One-story house approx 34x44ft shallow shingled gable roof close eaves, white-painted shingles in gables above one-story stone walls, centered door flanked by symmetrically set one-over-one sash, wooden stoops front and back, concrete lintels/lug sills, ornate four-part twelve-pane window left wall, low shed frame addition approx 12x14ft offset right rear gable, coursed rubble small stones. Photo from southwest: white gable, stone walls, centered door, stoop.
MATCH: Chosen 122m2 outline with rear jog at 1.2m converges with documented 10.4x13.4m house plus rear addition. Chosen GERS 389ab128-0346-4481-b281-8c1cb4c56e5d v4, score 38.8, dist 1.2 m, area 122.3 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.4728596, 42.8114126), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="83002349"; NAME='Goff, Hugh and Susie, House'; GERS="389ab128-0346-4481-b281-8c1cb4c56e5d"
ANG=0; EAVE=3.0; TOTAL=5.9
WALL=[0.36, 0.3, 0.26, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.4728595833,42.8114126000)
FOOTPRINTS=[{'gersId': '389ab128-0346-4481-b281-8c1cb4c56e5d', 'version': 4, 'outline': [[-114.4729166, 42.8113335], [-114.4728024, 42.8113369], [-114.4728082, 42.811441], [-114.4728527, 42.8114397], [-114.472854, 42.8114633], [-114.4729236, 42.8114612], [-114.4729166, 42.8113335]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000013affc43449e5cc01a53b0c6d96745401a5eff64429e5cc0dec435e3d9674540f611537d429e5cc018d1764cdd674540d294f837439e5cc089168f41dd67454019726c3d439e5cc0beb38707de6745406ce05861449e5cc088fce9f5dd67454013affc43449e5cc01a53b0c6d9674540",-114.4728595833,42.8114126000)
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
    s.walls(-5.2,5.2,-8.5,4.9,0,3.0); s.roof_gable(-5.2,5.2,-8.5,4.9,3.0,5.9,axis='v',over=0.4,gable='trim'); s.walls(-5.2,-1.5,4.9,8.6,0,2.4,mat='trim'); s.roof_shed_v(-5.2,-1.5,4.9,8.6,2.8,2.4,over=0.2)
def openings(s):
    door(s,0,-8.5,1.1,0,-1); op(s,-3.2,-8.5,1.05,1.0,2.55,0,-1); op(s,3.2,-8.5,1.05,1.0,2.55,0,-1); op(s,-5.2,-4.5,1.2,1.0,2.5,-1,0); op(s,-5.2,0.5,0.95,1.0,2.5,-1,0); op(s,5.2,-4.5,0.95,1.0,2.5,1,0); op(s,5.2,0.5,0.95,1.0,2.5,1,0); door(s,2.5,4.9,1.05,0,1); op(s,-3.3,8.6,0.9,1.0,2.1,0,1)
def details(s):
    s.box(-1.0,1.0,-9.7,-8.5,0,0.4,mat='trim'); s.chimney(1.6,0.5,5.0,6.6,w=0.65,mat='wall')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.9m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
