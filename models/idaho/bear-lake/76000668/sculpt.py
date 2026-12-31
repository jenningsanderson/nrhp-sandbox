#!/usr/bin/env python3
"""Nelson, Wilhelmina, House and Cabins (76000668), U.S. 89, St. Charles, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). Nelson homestead grouping: two-story wooden L-shaped farm house c.1896 facade dominated by ell gable and two dormer gables cut through eave line half window in dormer half in wall, other dormers, double-hung sash singly/pairs, cement foundation, clapboard to eaves shingles in gables; three log cabins saddle-notched steep/low gable roofs; clapboard sheds, barns, corrals. Photos: house from southwest, granary cabin looking west. Modelled building is the house only.
MATCH: Nearest outline 125m2/20.4x6.2m diagonal shed-like rejected for the house; chosen 222m2/15.8x14.3m at 37.0m is house-sized within the homestead complex, so one-of-several; documented L massing inset, remainder demoted to low plinth. Chosen GERS 7bf2b234-13bf-436e-a713-5c6dead16b8f v1, score 3.0, dist 37.0 m, area 222.4 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3883050, 42.1102365), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="76000668"; NAME='Nelson, Wilhelmina, House and Cabins'; GERS="7bf2b234-13bf-436e-a713-5c6dead16b8f"
ANG=0; EAVE=5.6; TOTAL=8.8
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.3883050000,42.1102365000)
FOOTPRINTS=[{'gersId': '7bf2b234-13bf-436e-a713-5c6dead16b8f', 'version': 1, 'outline': [[-111.3883933, 42.1103056], [-111.3884056, 42.1101773], [-111.3882167, 42.1101674], [-111.3882044, 42.1102957], [-111.3883933, 42.1103056]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000135f926fdbd85bc06748707e1e0e4540546529a3dbd85bc07b212e4a1a0e4540b590db8ad8d85bc0ed0a22f7190e4540748a4457d8d85bc0d931642b1e0e4540135f926fdbd85bc06748707e1e0e4540",-111.3883050000,42.1102365000)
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
    plinth(s)  # muted demoted remainder
    pw(s,-6.0,2.0,-5.5,5.5,0,5.6); s.roof_gable(-6.0,2.0,-5.5,5.5,5.6,8.8,axis='v',over=0.4,gable='roof')
    pw(s,2.0,7.5,-5.5,1.5,0,5.6); s.roof_gable(2.0,7.5,-5.5,1.5,5.6,8.4,axis='u',over=0.4,gable='roof')
def openings(s):
    door(s,4.5,-5.5,1.1,0,-1)
    for u in (-4.9,-3.1,-1.9,-0.1,6.3): op(s,u,-5.5,0.95,1.1,3.0,0,-1)  # paired/single sash
    for u in (-4.0,4.7): op(s,u,-5.58,1.0,3.7,5.95,0,-1)  # half in wall, half in dormer
    op(s,-6.0,-2.5,1.0,1.1,3.0,-1,0); op(s,-6.0,2.5,1.0,1.1,3.0,-1,0); op(s,-6.0,0,1.0,3.7,5.3,-1,0); op(s,-6.0,0,0.85,6.3,7.8,-1,0,lintel=False)
    op(s,7.5,-2.0,1.0,1.1,3.0,1,0); op(s,7.5,-2.0,1.0,3.7,5.3,1,0)
    for u in (-4.0,-1.0,4.5): op(s,u,5.5 if u<2 else 1.5,1.0,1.1,3.0,0,1)
    op(s,-2.0,5.5,0.85,6.3,7.8,0,1,lintel=False)
def details(s):
    # two prominent dormer gables cut through the eave, dominating facade
    for u in (-4.0,4.7):
        pw(s,u-1.35,u+1.35,-5.55,-3.6,3.5,6.45,mat='wall',sides='EWS')
        s.roof_gable(u-1.35,u+1.35,-5.55,-3.4,6.45,7.95,axis='v',over=0.22,gable='roof')
        s.band(u-1.35,u+1.35,-5.6,-3.55,6.2,6.45,mat='trim',off=0.07)
    s.chimney(-2.0,2.0,7.4,9.2,w=0.7,mat='wall'); s.band(-6.0,7.5,-5.5,5.5,0,0.55,mat='trim',off=0.06)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.25)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.8m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
