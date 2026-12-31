#!/usr/bin/env python3
"""Hamilton, Boyd and Alta, House (100007118), 627 North Government Way, Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): 1908 two-story cross-gabled Colonial Revival, facade east, large wrap-around porch east+north with Tuscan columns/balustrade/pediment over entry, curved north-east porch wall five windows, triple bay south of entry under hip overhang, clapboard with shingles in gables, Palladian window east gable, north cross-gable ribbon windows + gable vent + brick chimney, south bay window + ribbon three above, enclosed rear porch southwest, dark asbestos shingle roof, concrete foundation. NPS PDF not digitized; Idaho SHPO nomination PDF used as substitute.
MATCH: point-in-footprint area240m2 outline 18.1x15.2m matches house+porch; garage separate candidate not modelled
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007118"; NAME='Hamilton, Boyd and Alta, House'; GERS="a5da7fa0-acd5-4406-bddb-b4ddf33979ba"
ANG=90; EAVE=6.1; TOTAL=9.4
WALL=[0.84, 0.82, 0.76, 1]; ROOF=[0.23, 0.23, 0.25, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
CENTER=(0, 0)
ANCHOR=(-116.786636225,47.678300288)
FOOTPRINTS=[
 {'gersId': 'a5da7fa0-acd5-4406-bddb-b4ddf33979ba', 'version': 2, 'outline': [[-116.7865801, 47.6782329], [-116.7865802, 47.6782547], [-116.7865331, 47.6782547], [-116.7865334, 47.6783702], [-116.7866565, 47.6783701], [-116.7866564, 47.6783436], [-116.7867752, 47.6783434], [-116.7867749, 47.6782327], [-116.7865801, 47.6782329]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000cd4b0f5457325dc01e49ee55d0d6474098ab7a5457325dc0dc6dcd0cd1d647402d6eed8e56325dc0dc6dcd0cd1d647408c8d2f9056325dc05ecaafd5d4d64740e52b819458325dc0c90ad9d4d4d647401acc159458325dc0b7b98cf6d3d6474072535e865a325dc08e3adff4d3d6474013341c855a325dc0f5c94054d0d64740cd4b0f5457325dc01e49ee55d0d64740",-116.786636225,47.678300288)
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
    s.walls(-6.0,6.0,-4.0,7.0,0,EAVE); s.roof_gable(-6.0,6.0,-4.0,7.0,EAVE,TOTAL,axis='v')
    s.roof_gable(-6.0,6.0,-1.0,4.0,EAVE-0.3,TOTAL-0.6,axis='u')
    s.box(-6.2,7.4,-7.4,-4.0,0,0.65,mat='wall'); s.box(-6.4,7.6,-7.6,-3.8,3.35,3.65,mat='roof')
    s.box(6.0,7.5,-7.4,2.0,0,0.65,mat='wall'); s.box(5.8,7.7,-7.6,2.2,3.35,3.65,mat='roof')
    s.walls(-7.4,-4.6,3.5,7.2,0,3.3); s.roof_gable(-7.4,-4.6,3.5,7.2,3.3,4.5,axis='v')
    s.walls(-6.8,-4.8,-4.8,-3.4,0,3.2); s.roof_hip(-6.8,-4.8,-4.8,-3.4,3.2,4.1,0.8)

def build_openings(s):
    F=((-6.0,-4.0),(6.0,-4.0))
    s.win(F,0.5,1.5,0.65,3.2,'rect')
    for t in (0.16,0.26,0.36): s.win(F,t,0.85,1.2,3.1,'rect',bars=1)
    for t in (0.68,0.8,0.92): s.win(F,t,0.9,1.2,3.1,'rect',bars=1)
    for t in (0.25,0.5,0.75): s.win(F,t,0.95,4.2,5.9,'rect',bars=1)
    s.win(F,0.5,1.7,6.7,8.4,'arch',bars=1)
    N=((6.0,-4.0),(6.0,7.0))
    for t in (0.3,0.48,0.66): s.win(N,t,0.9,4.2,5.9,'rect',bars=1)
    for t in (0.35,0.6): s.win(N,t,0.95,1.2,3.1,'rect',bars=1)
    S=((-6.0,7.0),(-6.0,-4.0))
    for t in (0.35,0.5,0.65): s.win(S,t,0.85,4.2,5.9,'rect',bars=1)
    s.win(S,0.5,1.8,1.1,3.1,'rect',bars=1)
    R=((6.0,7.0),(-6.0,7.0))
    for t in (0.3,0.55,0.8): s.win(R,t,0.95,1.4,3.2,'rect',bars=1)

def build_refinement(s):
    for uu in (-5.8,-3.8,-1.8,0.2,2.2,4.2,6.2): s.column(uu,-7.1,0.65,3.35,0.14)
    for vv in (-5.5,-3.5,-1.5,0.5,1.8): s.column(7.2,vv,0.65,3.35,0.14)
    pediment(s,-1.8,1.8,-7.65,3.65,4.55)
    s.steps(((-1.8,-7.4),(1.8,-7.4)),0.5,w=2.6,top=0.65,n=5)
    s.box(2.6,3.5,-0.5,0.4,7.8,10.0,mat='wall')
    s.band(-6.0,6.0,-4.0,7.0,5.95,6.15,mat='trim',off=0.09)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
