#!/usr/bin/env python3
"""Montpelier Odd Fellows Hall (78001048), 843 Washington St., Montpelier, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). Two-story cut-stone Renaissance Revival Odd Fellows Hall 1898-99, second-story round-arched windows colored-glass fanlights, cornice broken by pediment containing eye-and-chain symbols, pilasters demarcate bays, right-of-center round-arched doorway to second floor. Photo front from west: two tall arched upper windows, stone pilasters, pediment, storefront below, arched side door.
MATCH: Point-in outline 238m2/7.0x34.3m merges the Washington Street frontage strip; hall modelled as documented two-bay block at the NRHP point latitude extending east, remainder demoted to low plinth, so merged. Chosen GERS 6a20c395-b813-46f0-880a-90d3d140b72b v1, score 90.0, dist 0.0 m, area 238.3 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3082433, 42.3173130), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="78001048"; NAME='Montpelier Odd Fellows Hall'; GERS="6a20c395-b813-46f0-880a-90d3d140b72b"
ANG=0; EAVE=8.8; TOTAL=9.6
WALL=[0.54, 0.47, 0.39, 1]; ROOF=[0.52, 0.48, 0.42, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"  # roof/plinth ground tone
ANCHOR=(-111.3082433400,42.3173130400)
FOOTPRINTS=[{'gersId': '6a20c395-b813-46f0-880a-90d3d140b72b', 'version': 1, 'outline': [[-111.3082117, 42.3174846], [-111.3082959, 42.3174841], [-111.3082927, 42.3171754], [-111.3082084, 42.3171759], [-111.308208, 42.3172452], [-111.3082117, 42.3174846]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000006000000a7ef90bdb9d35bc0e8fdda55a32845406bffb91ebbd35bc00040a951a32845401d064e11bbd35bc0410c1934992845408f96b9afb9d35bc029ca4a389928454065170caeb9d35bc010689f7d9b284540a7ef90bdb9d35bc0e8fdda55a3284540",-111.3082433400,42.3173130400)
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
    # remainder demoted hard: 0.12 m, ground tone, tightened toward the hall
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    _fp=[(-0.7+(u+0.7)*0.94,-3.1+(v+3.1)*0.90) for u,v in _fp]
    s.prism(_fp,0,0.12,mat='roof',cap='roof')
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
    plinth(s)  # merged frontage strip demoted, muted
    pw(s,-4.3,2.9,-7.8,1.6,0,8.8)  # documented hall block inset within outline depth
    cap(s,-4.1,2.7,-7.6,1.4,8.85,mat='roof')  # flat roof behind parapet
def openings(s):
    for v in (-5.5,-0.7):  # two tall round-arched upper windows, fanlights
        s.B.arch(s.T(-4.3,v-2.2),s.T(-4.3,v+2.2),0.5,2.25,4.45,8.15)
    op(s,-4.3,-5.5,2.7,0.65,3.45,-1,0,lintel=False)  # storefront plate glass
    op(s,-4.3,-5.5,2.7,3.5,3.95,-1,0,lintel=False)  # transom band
    s.B.arch(s.T(-4.3,-3.4),s.T(-4.3,0.6),0.5,1.45,0.1,3.6,mat="roof")  # arched side door
    door(s,-4.3,0.85,1.05,-1,0,h0=0.1,h1=3.2)
    for v in (-7.8,1.6):
        for u in (-1.5,2.5):
            op(s,u,v,1.15,4.8,7.6,0,-1 if v<0 else 1); op(s,u,v,1.15,1.0,3.2,0,-1 if v<0 else 1)
    for v in (-5.5,-0.7): op(s,2.9,v,1.15,4.8,7.6,1,0)
    for v in (-5.5,-0.7): op(s,2.9,v,1.15,1.0,3.2,1,0)  # rear lower sash rhythm
def details(s):
    s.band(-4.3,2.9,-7.8,1.6,8.3,8.95,mat='trim',off=0.13)  # parapet cornice
    s.band(-4.3,2.9,-7.8,1.6,3.95,4.35,mat='trim',off=0.1)
    for v in (-7.55,-3.1,1.35): s.box(-4.68,-4.28,v-0.36,v+0.36,0,8.8,mat='wall')  # pilaster bays
    # pediment breaking the cornice, eye-and-chain disc
    s.B.g.triangle('wall',P(s.T(-4.5,-6.3),8.8),P(s.T(-4.5,0.1),8.8),P(s.T(-4.5,-3.1),9.95))
    s.B.disc(s.T(-4.55,-5.1),s.T(-4.55,-1.1),0.5,0.62,9.28,"accent",0.1,ring=True)
    # cut-stone side/end walls: ashlar coursing, quoins, water table, pilasters
    for h in (1.15,2.3,3.45,5.6,6.75,7.9):
        s.band(-4.3,2.9,-7.8,1.6,h,h+0.09,mat='roof',off=0.045)
    s.band(-4.3,2.9,-7.8,1.6,0,0.55,mat='roof',off=0.09)  # stone water table
    for (u,v) in ((-4.3,-7.8),(2.9,-7.8),(-4.3,1.6),(2.9,1.6)):
        for h in (0.75,1.95,3.15,4.6,5.8,7.0):
            s.box(u-0.2,u+0.2,v-0.2,v+0.2,h,h+0.5,mat='trim')  # corner quoins
    for v in (-7.8,1.6):  # end-wall pilaster strips between the sash bays
        s.box(0.25,0.85,v-0.09,v+0.09,0.55,8.3,mat='trim')
        s.box(-2.35,-1.95,v-0.09,v+0.09,0.55,8.3,mat='trim')
    s.box(-4.62,-4.38,-6.45,-6.3,8.75,8.95,mat='trim'); s.box(-4.62,-4.38,0.0,0.15,8.75,8.95,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.25)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 9.6m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
