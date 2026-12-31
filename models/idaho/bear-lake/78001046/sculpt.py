#!/usr/bin/env python3
"""Bagley, John A., House (78001046), 155 N. 5th St., Montpelier, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). Three-story Queen Anne clapboard/shingle house 1902, octagonal corner tower, pedimented porch hipped roof abbreviated gables, porch balustrade turned columns denticulated cornice faces south, east circular leaded window second-story oriel below gable, west two-story bowed bay leaded transoms below gable, bracketed rear porch. Photo front from southeast: octagonal tower left, south porch, gabled dormer, chimneys.
MATCH: Chosen 248m2 L outline at 4.0m exceeds house-plus-porch extent; documented Queen Anne massing inset, remainder demoted to low plinth, so too-big. Chosen GERS c81c2c24-2987-4ace-b7b9-e764f5e1d7da v2, score 36.0, dist 4.0 m, area 247.9 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3011646, 42.3249027), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="78001046"; NAME='Bagley, John A., House'; GERS="c81c2c24-2987-4ace-b7b9-e764f5e1d7da"
ANG=0; EAVE=8.6; TOTAL=12.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.3011646375,42.3249027500)
FOOTPRINTS=[{'gersId': 'c81c2c24-2987-4ace-b7b9-e764f5e1d7da', 'version': 2, 'outline': [[-111.3012886, 42.324812], [-111.3010922, 42.3248109], [-111.3010909, 42.3249359], [-111.3010572, 42.3249357], [-111.3010569, 42.3249691], [-111.3012214, 42.32497], [-111.3012222, 42.324894], [-111.3012877, 42.3248944], [-111.3012886, 42.324812]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000017eafa4f48d35bc097ac8a70932945402a05381845d35bc03271506793294540e327c41245d35bc0eee5e37f972945406c0e6b8544d35bc0c466367e972945400def288444d35bc0f35a649698294540be761f3647d35bc02f17f19d9829454011757a3947d35bc05455682096294540f98b344c48d35bc0a753c3239629454017eafa4f48d35bc097ac8a7093294540",-111.3011646375,42.3249027500)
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
    s.prism(_fp,0,0.35,mat='roof',cap='roof')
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

def pw(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    # panelized walls, panels <=1.25 m
    def split(a,b):
        n=max(1,int(abs(b-a)/1.25+0.5)); return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    if 'N' in sides:
        for a,b in split(u0,u1): s.seg((a,v1),(b,v1),h0,h1,mat)
    if 'S' in sides:
        for a,b in split(u0,u1): s.seg((b,v0),(a,v0),h0,h1,mat)
    if 'E' in sides:
        for a,b in split(v0,v1): s.seg((u1,a),(u1,b),h0,h1,mat)
    if 'W' in sides:
        for a,b in split(v0,v1): s.seg((u0,b),(u0,a),h0,h1,mat)

def massing(s):
    plinth(s)  # muted demoted remainder of L outline
    pw(s,-6.5,5.0,-5.5,5.5,0,8.6); s.roof_hip(-6.5,5.0,-5.5,5.5,8.6,12.2,3.8,over=0.45)
    # large front cross-gable breaking the hip, over the oriel
    pw(s,-0.9,3.7,-5.55,-2.6,5.9,8.65,mat='wall',sides='EWS')
    s.roof_gable(-0.9,3.7,-6.1,-1.4,8.65,11.6,axis='v',over=0.28,gable='trim')
    s.cyl(5.6,-5.2,2.3,0,11.0,mat='trim',seg=8); s.cone(5.6,-5.2,2.75,11.0,14.2,mat='roof',seg=8)  # smooth octagonal tower
    s.cyl(-6.5,0,1.75,0,6.9,mat='trim',seg=12); s.cone(-6.5,0,2.05,6.9,8.6,mat='roof',seg=12)  # west bowed bay
    pw(s,-6.5,3.4,-8.3,-5.5,0,0.45,mat='trim'); s.roof_hip(-6.8,3.7,-8.6,-5.3,3.7,4.9,1.6,over=0.2)
def openings(s):
    door(s,-1.5,-5.5,1.2,0,-1,h0=0.45,h1=3.1)
    for u in (-4.6,1.4):
        op(s,u,-5.5,1.15,1.2,3.2,0,-1); op(s,u,-5.5,1.15,6.9,8.45,0,-1)
    op(s,-4.6,-5.5,1.15,4.2,6.4,0,-1); op(s,-1.5,-5.5,1.15,4.2,6.4,0,-1)
    # oriel under front gable with circular leaded window above
    s.box(0.35,2.45,-6.45,-5.45,3.95,6.65,mat='trim')
    op(s,1.4,-6.45,1.35,4.35,6.3,0,-1,lintel=False)
    op(s,0.35,-5.95,0.8,4.35,6.3,-1,0,lintel=False); op(s,2.45,-5.95,0.8,4.35,6.3,1,0,lintel=False)
    s.B.disc(s.T(-0.6,-6.22),s.T(3.4,-6.22),0.5,1.25,9.85,"accent",0.1,ring=True)
    for h0,h1 in ((1.2,3.2),(4.2,6.4)):
        op(s,5.6,-7.45,1.0,h0,h1,0,-1); op(s,7.85,-5.2,1.0,h0,h1,1,0)
        op(s,-8.2,0,1.05,h0,h1,-1,0)  # bowed-bay lights
    op(s,5.6,-7.45,1.0,7.4,9.6,0,-1); op(s,7.85,-5.2,1.0,7.4,9.6,1,0)
    op(s,-6.5,-3.2,1.15,4.2,6.4,-1,0); op(s,5.0,2.5,1.15,1.2,3.2,1,0); op(s,5.0,2.5,1.15,4.2,6.4,1,0)
    op(s,-2.0,5.5,1.15,1.2,3.2,0,1); op(s,2.0,5.5,1.15,4.2,6.4,0,1); op(s,-4.5,5.5,1.15,4.2,6.4,0,1)
def details(s):
    s.roof_gable(-3.2,0.2,-8.8,-5.3,4.35,5.7,axis='v',over=0.2,gable='trim')  # pedimented porch
    for u in (-6.1,-3.4,-0.7,2.0,3.2): s.column(u,-8.05,0.45,3.7,r=0.11,mat='trim')
    s.rail(((-6.1,-8.05),(3.2,-8.05)),0.55,1.35,n=13)
    s.band(-6.5,5.0,-5.5,5.5,8.25,8.6,mat='trim',off=0.09)
    s.chimney(1.5,2.5,10.8,12.9,w=0.8,mat='wall'); s.chimney(-4.0,3.5,10.4,12.4,w=0.72,mat='wall')
    dormer_eave(s,-4.3,-5.0,-1,base=8.2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.25)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 12.2m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
