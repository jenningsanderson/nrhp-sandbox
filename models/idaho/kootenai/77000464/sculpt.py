#!/usr/bin/env python3
"""St. Stanislaus Kostka Mission (77000464), McCartney and 3rd Sts., Rathdrum, Idaho.
Evidence (Section 7 read, Photos viewed): Gothic brick parish church wooden tower, slightly outset centered steeple dominates facade, two quatrefoil windows flank tower + one in clapboard tower, all other openings Gothic arches narrow windows either side vestibule, abbreviated buttresses demarcate six side bays and corners. Photos front northeast, body extends southwest, white tower/spire.
MATCH: named Saint Stanislaus Catholic Church, outline 18.8x10.4m six-bay church; NRHP point 54m SE locator offset, nearer unnamed outlines lack church name/dims
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000464"; NAME='St. Stanislaus Kostka Mission'; GERS="58f5f9fe-9f82-42b2-ae6e-6fb3baef7de6"
ANG=45; EAVE=6.0; TOTAL=14.5
WALL=[0.51, 0.31, 0.23, 1]; ROOF=[0.33, 0.31, 0.29, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 0)
ANCHOR=(-116.895176475,47.810667900)
FOOTPRINTS=[
 {'gersId': '58f5f9fe-9f82-42b2-ae6e-6fb3baef7de6', 'version': 2, 'outline': [[-116.8950436, 47.8106381], [-116.8952125, 47.8107588], [-116.8953094, 47.8106977], [-116.8951404, 47.810577], [-116.8950436, 47.8106381]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009f9ff36448395dc01f3240fdc2e747401b9e5e294b395dc0dc78c1f1c6e747404a33ccbf4c395dc0a13836f1c4e7474004d5f5fa49395dc0e5f1b4fcc0e747409f9ff36448395dc01f3240fdc2e74740",-116.895176475,47.810667900)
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
    s.walls(-9.0,8.0,-5.0,5.0,0,EAVE); s.roof_gable(-9.0,8.0,-5.0,5.0,EAVE,10.2,axis='u')
    s.walls(7.0,10.2,-2.1,2.1,0,9.4); s.pyramid(8.6,0,1.9,2.4,9.4,TOTAL,mat='trim')
    s.box(6.8,10.4,-2.3,2.3,7.6,9.4,mat='trim')

def build_openings(s):
    F=((10.2,-2.1),(10.2,2.1))
    s.win(F,0.5,1.4,0.4,3.8,'gothic'); s.win(F,0.5,0.85,4.8,7.0,'gothic'); s.win(F,0.5,0.8,8.0,8.9,'disc')
    for seg in (((8.0,-5.0),(8.0,-2.1)),((8.0,2.1),(8.0,5.0))):
        s.win(seg,0.5,0.75,4.6,5.5,'disc'); s.win(seg,0.5,0.7,1.6,3.8,'gothic')
    for seg in (((8.0,-5.0),(-9.0,-5.0)),((-9.0,5.0),(8.0,5.0))):
        for t in (0.12,0.28,0.44,0.60,0.76,0.92): s.win(seg,t,0.9,1.9,4.9,'gothic',bars=1)
    s.win(((-9.0,-5.0),(-9.0,5.0)),0.5,1.0,2.2,5.0,'gothic',bars=1)

def build_refinement(s):
    for uu in (-8.6,-5.6,-2.8,0.0,2.8,5.6,7.8):
        s.box(uu-0.35,uu+0.35,-5.55,-5.0,0,4.6,mat='wall'); s.box(uu-0.35,uu+0.35,5.0,5.55,0,4.6,mat='wall')
    cross_(s,8.6,0,TOTAL,0.9)
    s.steps(((10.2,-2.1),(10.2,2.1)),0.5,w=2.2,top=0.4,n=3)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 14.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
