#!/usr/bin/env python3
"""Bear Lake Stake Tabernacle (72000436), Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). Romanesque Revival tabernacle 1884-89, red sandstone principal material, six-story bell tower, overall dimensions 127ft6in x 73ft4in, steep shingled gable roof, round-arched windows two levels along long side, tower with arched belfry openings, clock, steep pyramidal/spired cap with finials, buttressed stone walls. Photos looking north at southwest side: tower west end, long nave, arched sash rows.
MATCH: Named 'Paris Tabernacle' point-in outline 726m2/36.2x20.1m converges with documented 38.9x22.4m overall dimensions. Chosen GERS 9e398b97-0586-4cf9-848f-9a6d972c440c v2, score 106.7, dist 0.0 m, area 726.4 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4002823, 42.2257768), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="72000436"; NAME='Bear Lake Stake Tabernacle'; GERS="9e398b97-0586-4cf9-848f-9a6d972c440c"
ANG=0; EAVE=8.6; TOTAL=15.2
WALL=[0.62, 0.48, 0.38, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-111.4002823000,42.2257768250)
FOOTPRINTS=[{'gersId': '9e398b97-0586-4cf9-848f-9a6d972c440c', 'version': 2, 'outline': [[-111.4000575, 42.2258604], [-111.4004965, 42.2258745], [-111.4005071, 42.2256933], [-111.4000681, 42.2256791], [-111.4000575, 42.2258604]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000040c1c58a9ad95bc012bb5bfee81c4540666a12bca1d95bc00c40a374e91c4540361488e8a1d95bc092369f84e31c4540106b3bb79ad95bc003f2800de31c454040c1c58a9ad95bc012bb5bfee81c4540",-111.4002823000,42.2257768250)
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
    pw(s,-13.0,18.0,-10.0,10.0,0,8.6)
    s.roof_gable(-13.0,18.0,-10.0,10.0,8.6,15.2,axis='u',over=0.45,gable='wall')  # steep nave pitch
    pw(s,-18.2,-12.6,-4.6,4.6,0,17.5)  # six-story west tower
    s.pyramid(-15.4,0,3.0,4.8,17.5,25.6)  # steep spired cap
def openings(s):
    door(s,-15.4,-4.6,1.8,0,-1,h0=0.2,h1=3.6)
    for u in (-8.0,-3.5,1.0,5.5,10.0,14.5):
        for v,sgn in ((-10.0,-1),(10.0,1)):
            s.B.arch(s.T(u-2.0,v),s.T(u+2.0,v),0.5,1.3,1.6,4.8)  # round-arched lower
            s.B.arch(s.T(u-2.0,v),s.T(u+2.0,v),0.5,1.1,5.6,8.0)  # round-arched upper
    s.B.arch(s.T(18.0,-2.0),s.T(18.0,2.0),0.5,1.7,2.0,6.6)  # east arched window
    for a,b in (((-17.4,-4.6),(-13.4,-4.6)),((-18.2,-2.0),(-18.2,2.0)),((-13.4,4.6),(-17.4,4.6))):
        s.B.arch(s.T(*a),s.T(*b),0.5,1.4,12.8,16.6)  # arched belfry openings
    op(s,-15.4,-4.6,1.1,7.5,10.6,0,-1)
    # clock faces below belfry, south and west
    s.B.disc(s.T(-17.4,-4.6),s.T(-13.4,-4.6),0.5,1.7,11.6,"trim",0.09,ring=True)
    s.B.disc(s.T(-18.2,-2.0),s.T(-18.2,2.0),0.5,1.7,11.6,"trim",0.09,ring=True)
def details(s):
    s.band(-18.2,-12.6,-4.6,4.6,11.8,12.3,mat='trim',off=0.1); s.band(-18.2,-12.6,-4.6,4.6,16.9,17.5,mat='trim',off=0.12); s.band(-13.0,18.0,-10.0,10.0,8.15,8.6,mat='trim',off=0.09)
    for u in (-10.5,-5.8,-1.2,3.3,7.8,12.3,16.8):  # stepped buttresses
        s.box(u-0.42,u+0.42,-10.55,-9.95,0,5.2,mat='wall'); s.box(u-0.42,u+0.42,9.95,10.55,0,5.2,mat='wall')
        s.box(u-0.3,u+0.3,-10.35,-9.95,5.2,8.3,mat='wall'); s.box(u-0.3,u+0.3,9.95,10.35,5.2,8.3,mat='wall')
    # gablets breaking the spire eaves, south/north/west
    dormer_eave(s,-15.4,-4.55,-1,base=17.3); dormer_eave(s,-15.4,4.55,1,base=17.3)
    pw(s,-18.6,-16.9,-0.7,0.7,17.3,18.8,mat='wall',sides='NSW')
    s.roof_gable(-18.6,-16.9,-0.7,0.7,18.8,19.6,axis='u',over=0.14,gable='wall')
    op(s,-18.6,0,0.7,17.55,18.55,-1,0,lintel=False)
    for u,v in ((-18.0,-4.4),(-12.8,-4.4),(-18.0,4.4),(-12.8,4.4)):  # corner finials
        s.cyl(u,v,0.17,17.5,18.7,mat='trim',seg=8); s.cone(u,v,0.3,18.7,19.5,mat='roof',seg=8)
    s.cyl(-15.4,0,0.16,25.4,26.9,mat='trim',seg=8)  # spire finial

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.25)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/nave ridge 15.2m (tower spire above) from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
