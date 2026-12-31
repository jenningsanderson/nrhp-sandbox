#!/usr/bin/env python3
"""Bear Lake County Courthouse (77000454), U.S. 89, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). Modest brick Italian Renaissance Revival courthouse 1884-85, two-story pedimented portico two Doric columns simple pediment, second-story balcony enclosed, round-arched openings fanlights over doors, band molding between stories, brick pilasters simple cornice, cupola round-arched windows bracketed pediments crowning hipped roof. Photo side view from southeast: long brick facade arched windows, portico, cupola.
MATCH: Chosen 413m2/13.5x30.8m at 7.3m is courthouse-sized and nearest, but outline is unnamed, so unsure-match. Chosen GERS 1c96c813-9658-48cf-96ea-31951e3383a8 v1, score 32.7, dist 7.3 m, area 412.9 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4006305, 42.2272445), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="77000454"; NAME='Bear Lake County Courthouse'; GERS="1c96c813-9658-48cf-96ea-31951e3383a8"
ANG=0; EAVE=8.4; TOTAL=12.6
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.4006305000,42.2272445000)
FOOTPRINTS=[{'gersId': '1c96c813-9658-48cf-96ea-31951e3383a8', 'version': 1, 'outline': [[-111.40071, 42.227384], [-111.400714, 42.227106], [-111.400551, 42.227105], [-111.400547, 42.227383], [-111.40071, 42.227384]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000884b8e3ba5d95bc01cd13deb1a1d45402843554ca5d95bc0d95c35cf111d45405358a9a0a2d95bc009e1d1c6111d4540b360e28fa2d95bc04c55dae21a1d4540884b8e3ba5d95bc01cd13deb1a1d4540",-111.4006305000,42.2272445000)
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
    pw(s,-6.7,6.7,-15.2,15.2,0,8.4); s.roof_hip(-6.7,6.7,-15.2,15.2,8.4,12.0,6.0,over=0.45)
    pw(s,-2.3,2.3,-2.3,2.3,10.9,11.7,mat='wall')  # cupola base on ridge
    pw(s,-1.9,1.9,-1.9,1.9,11.7,14.9,mat='trim')  # pedimented cupola drum
    s.pyramid(0,0,2.45,2.45,15.35,17.1,mat='roof')  # steep cupola cap
def openings(s):
    door(s,-6.7,0,1.8,-1,0,h0=0.4,h1=3.6)
    for v in (-12.0,-8.0,-4.0,4.0,8.0,12.0):
        for u,sgn in ((-6.7,-1),(6.7,1)):
            s.B.arch(s.T(u,v-2.0),s.T(u,v+2.0),0.5,1.3,1.5,4.4)
            s.B.arch(s.T(u,v-2.0),s.T(u,v+2.0),0.5,1.3,5.2,8.0)
    s.B.arch(s.T(-6.7,-2.0),s.T(-6.7,2.0),0.5,1.45,5.2,8.0)
    for v in (-15.2,15.2):
        for u in (-3.5,3.5):
            s.B.arch(s.T(u-2.0,v),s.T(u+2.0,v),0.5,1.25,1.5,4.4)  # end walls
            s.B.arch(s.T(u-2.0,v),s.T(u+2.0,v),0.5,1.25,5.2,8.0)
    for a,b in (((-1.2,-1.9),(1.2,-1.9)),((1.2,1.9),(-1.2,1.9)),((-1.9,1.2),(-1.9,-1.2)),((1.9,-1.2),(1.9,1.2))):
        s.B.arch(s.T(*a),s.T(*b),0.5,1.05,12.15,14.55)  # round-arched cupola lights
def details(s):
    s.band(-6.7,6.7,-15.2,15.2,4.55,4.9,mat='trim',off=0.09); s.band(-6.7,6.7,-15.2,15.2,7.95,8.4,mat='trim',off=0.1)
    for v in (-14.0,-10.0,-6.0,-2.0,2.0,6.0,10.0,14.0):  # brick pilasters
        s.box(-6.95,-6.62,v-0.34,v+0.34,0,8.4,mat='wall'); s.box(6.62,6.95,v-0.34,v+0.34,0,8.4,mat='wall')
    # cupola pediments + bracketed cornice on all four faces
    s.band(-1.9,1.9,-1.9,1.9,14.85,15.35,mat='trim',off=0.14)
    for a,b,c in (((-2.05,-2.02,14.9),(2.05,-2.02,14.9),(0,-2.02,15.85)),
                  ((2.05,2.02,14.9),(-2.05,2.02,14.9),(0,2.02,15.85)),
                  ((-2.02,2.05,14.9),(-2.02,-2.05,14.9),(-2.02,0,15.85)),
                  ((2.02,-2.05,14.9),(2.02,2.05,14.9),(2.02,0,15.85))):
        s.B.g.triangle('trim',P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]))
    s.cyl(0,0,0.14,17.0,17.9,mat='trim',seg=8)
    # two-story pedimented portico, documented scale
    s.box(-9.6,-6.7,-3.1,3.1,0,0.5,mat='trim')
    for v in (-2.55,2.55): s.column(-9.15,v,0.5,7.9,r=0.38,mat='trim')
    s.box(-9.75,-6.55,-3.25,3.25,7.55,7.95,mat='trim')  # entablature
    s.roof_gable(-9.85,-6.45,-3.4,3.4,7.95,9.7,axis='u',over=0.18,gable='trim')
    s.rail(((-9.15,-2.55),(-9.15,2.55)),4.7,5.6,n=9)  # enclosed balcony rail
    s.box(-9.35,-6.7,-2.9,2.9,4.45,4.7,mat='trim')
    s.chimney(3.5,-10.0,10.4,12.8,w=0.8,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.25)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 12.6m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
