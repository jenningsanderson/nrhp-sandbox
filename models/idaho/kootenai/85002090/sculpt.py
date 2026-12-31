#!/usr/bin/env python3
"""Bayview School II (85002090), Careywood Rd., Bayview, Idaho.
Evidence (Section 7 read, Photos viewed): ca1911 square wood-frame school about45x45ft front north gable wing 18x36ft, painted clapboard plain corner boards, truncated hipped roof low belvedere crest, pyramidal open belfry near north end wing, banks double-hung sash north/east/west, rubble stone foundation, two brick chimneys south main + southeast wing, NE porch removed NW porch shed roof. Photo northwest belfry/wing/main hip.
MATCH: candidate dist11.7m area306m2 vs documented main+wing ~248m2, model at documented dims inset west/north
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002090"; NAME='Bayview School II'; GERS="6968530c-b718-469c-9fe8-5c5083045353"
ANG=0; EAVE=5.2; TOTAL=8.8
WALL=[0.85, 0.84, 0.8, 1]; ROOF=[0.37, 0.34, 0.31, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
CENTER=(2, 0)
ANCHOR=(-116.564045617,47.983637317)
FOOTPRINTS=[
 {'gersId': '6968530c-b718-469c-9fe8-5c5083045353', 'version': 4, 'outline': [[-116.564096, 47.9835425], [-116.5639099, 47.9835441], [-116.5639134, 47.9837296], [-116.5641291, 47.9837278], [-116.5641274, 47.9836398], [-116.5640979, 47.9836401], [-116.564096, 47.9835425]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000007cf31b261a245dc0f0dc7bb8e4fd474000998c1917245dc03ed6e7c5e4fd4740adb13a2817245dc0b70dfed9eafd474034cef0b01a245dc04095e4caeafd4740c371cfa91a245dc0a105b2e8e7fd4740810f142e1a245dc0604436ebe7fd47407cf31b261a245dc0f0dc7bb8e4fd4740",-116.564045617,47.983637317)
T,_th=uv_transform(ANG)
def pediment(s,u0,u1,v,h0,h1,mat='wall'):
    s.B.g.triangle(mat,P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def pediment_u(s,u,v0,v1,h0,h1,mat='wall'):
    s.B.g.triangle(mat,P(s.T(u,v0),h0),P(s.T(u,v1),h0),P(s.T(u,(v0+v1)/2),h1))
def cross_(s,u,v,h,scale=1.0):
    s.box(u-0.09*scale,u+0.09*scale,v-0.09*scale,v+0.09*scale,h,h+1.5*scale,mat='trim')
    s.box(u-0.5*scale,u+0.5*scale,v-0.09*scale,v+0.09*scale,h+0.95*scale,h+1.13*scale,mat='trim')
def arch_roof(s,u0,u1,v0,v1,eave,ridge):
    prof=[(-1,0),(-0.84,0.42),(-0.58,0.76),(-0.28,0.95),(0,1),(0.28,0.95),(0.58,0.76),(0.84,0.42),(1,0)]
    um=(u0+u1)/2; hu=(u1-u0)/2
    pts=[(um+f*hu,eave+(ridge-eave)*h) for f,h in prof]
    for i in range(len(pts)-1):
        (a,ha),(b,hb)=pts[i],pts[i+1]
        s.B.g.quad('roof',P(s.T(a,v0),ha),P(s.T(b,v0),hb),P(s.T(b,v1),hb),P(s.T(a,v1),ha))
    for v in (v0,v1):
        for i in range(len(pts)-1):
            (a,ha),(b,hb)=pts[i],pts[i+1]
            s.B.g.triangle('wall',P(s.T(um,v),eave),P(s.T(a,v),ha),P(s.T(b,v),hb))
def stepped_gable(s,u0,u1,v,h0,h1,steps=5):
    for i in range(steps):
        f=i/steps; inset=(u1-u0)*0.5*f
        s.box(u0+inset,u1-inset,v-0.35,v+0.05,h0+(h1-h0)*f,h0+(h1-h0)*(i+1)/steps,mat='wall')
def stepped_gable_u(s,u,v0,v1,h0,h1,steps=4):
    for i in range(steps):
        f=i/steps; inset=(v1-v0)*0.5*f
        s.box(u-0.05,u+0.35,v0+inset,v1-inset,h0+(h1-h0)*f,h0+(h1-h0)*(i+1)/steps,mat='wall')
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if bars>=1 and kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if bars>=2 and kind!='disc':
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    return s
def build_massing(s):
    s.walls(-2.0,10.0,-10.0,2.0,0,EAVE); s.roof_hip(-2.0,10.0,-10.0,2.0,EAVE,8.2,4.6)
    s.walls(-5.0,1.0,2.0,10.0,0,4.6); s.roof_gable(-5.0,1.0,2.0,10.0,4.6,7.4,axis='v')
    s.box(-5.6,-1.8,1.2,4.2,0,0.6,mat='wall'); s.roof_shed_u(-5.6,-1.8,1.2,4.2,2.9,3.5)
    s.box(1.2,4.6,1.2,4.0,0,0.6,mat='wall')

def build_openings(s):
    # stage5: dense double-hung sash banks north/east/west per nomination + photo
    W=((-2.0,2.0),(-2.0,-10.0))
    for t in (0.10,0.24,0.38,0.56,0.70,0.84): s.win(W,t,0.92,1.55,4.35,'rect',bars=1)
    E=((10.0,-10.0),(10.0,2.0))
    for t in (0.10,0.24,0.38,0.56,0.70,0.84): s.win(E,t,0.92,1.55,4.35,'rect',bars=1)
    N=((-5.0,10.0),(1.0,10.0))
    for t in (0.16,0.38,0.62,0.84): s.win(N,t,0.88,1.5,4.0,'rect',bars=1)
    for seg in (((1.0,10.0),(1.0,2.0)),((-5.0,2.0),(-5.0,10.0))):
        for t in (0.18,0.42,0.66,0.88): s.win(seg,t,0.88,1.5,4.0,'rect',bars=1)
    S=((10.0,-10.0),(-2.0,-10.0))
    for t in (0.18,0.42,0.66,0.86): s.win(S,t,0.92,1.55,4.35,'rect',bars=1)

def build_refinement(s):
    s.box(2.2,5.8,-5.2,-2.8,8.0,8.55,mat='wall'); s.pyramid(4.0,-4.0,2.1,1.5,8.55,9.3,mat='roof')
    for uu in (-3.6,-0.4):
        for vv in (7.2,9.4): s.column(uu,vv,5.9,7.5,0.11)
    s.box(-4.0,0.0,6.9,9.7,5.55,5.9,mat='wall'); s.pyramid(-2.0,8.3,2.3,1.7,7.5,TOTAL+0.7,mat='roof')
    s.box(3.6,4.4,-9.6,-8.8,3.8,7.7,mat='wall'); s.box(-0.2,0.6,3.0,3.8,3.6,7.4,mat='wall')  # two brick chimneys, embedded
    for hh in (6.35,6.8,7.25): s.box(-3.55,-0.45,9.32,9.5,hh,hh+0.09,mat='trim')  # open belfry louver slats, north face
    for uu in (-5.3,-2.1): s.column(uu,1.5,0.6,2.9,0.11)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
