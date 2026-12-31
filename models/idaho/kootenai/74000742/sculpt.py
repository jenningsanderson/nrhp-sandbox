#!/usr/bin/env python3
"""Rathdrum State Bank (74000742), 1st and Mills Sts., Rathdrum, Idaho.
Evidence (Section 7 read, Photos viewed): box-like two-story bank 30x60ft, raised basement steps to round-arched entrance with leaded fan tympanum, flanking narrow leaded panels, matching large window with fan on narrow face, other windows double-hung sash, concrete blocks imitating rusticated stone, smooth bands above basement and below second story, smooth lintels connected by raised band first story, keystone lintels second, stepped cornice bands flat roof, 1908 date stone corner. Photo narrow front + long side.
MATCH: Rathdrum Food Bank candidate area167.7m2 = documented 30x60ft (167m2), sides ~9.7x17.2m; NRHP point 59m SW locator offset; nearer State Farm outline 15.0x10.7m contradicts documented ratio, rejected
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000742"; NAME='Rathdrum State Bank'; GERS="22135917-279b-4b80-b201-b995fba98093"
ANG=45; EAVE=7.4; TOTAL=8.1
WALL=[0.63, 0.61, 0.57, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
CENTER=(0, 0)
ANCHOR=(-116.896434575,47.811617100)
FOOTPRINTS=[
 {'gersId': '22135917-279b-4b80-b201-b995fba98093', 'version': 1, 'outline': [[-116.8964069, 47.8115301], [-116.8963089, 47.8115888], [-116.8964623, 47.8117041], [-116.8965602, 47.8116454], [-116.8964069, 47.8115301]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000029da0bbb5e395dc01c9ce337e0e74740472701205d395dc063e64c24e2e74740342669a35f395dc0bac381ebe5e747404b79083e61395dc0747918ffe3e7474029da0bbb5e395dc01c9ce337e0e74740",-116.896434575,47.811617100)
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
    s.walls(-4.6,4.6,-9.0,9.0,0,EAVE); s.box(-4.85,4.85,-9.25,9.25,EAVE,EAVE+0.45,mat='trim')
    s.box(-4.2,4.2,-8.6,8.6,EAVE+0.45,TOTAL,mat='roof')
    s.box(-4.8,4.8,-9.2,9.2,0,1.0,mat='trim')

def build_openings(s):
    F=((-4.6,-9.0),(4.6,-9.0))
    s.win(F,0.30,1.7,1.0,4.3,'arch'); s.win(F,0.72,2.1,1.7,4.3,'arch',bars=1)
    for t in (0.2,0.5,0.8): s.win(F,t,1.05,5.0,6.9,'rect',bars=1)
    for seg in (((4.6,-9.0),(4.6,9.0)),((-4.6,9.0),(-4.6,-9.0))):
        for t in (0.16,0.36,0.56,0.76,0.92): s.win(seg,t,0.95,2.0,4.1,'rect',bars=1)
        for t in (0.16,0.36,0.56,0.76,0.92): s.win(seg,t,0.95,5.0,6.9,'rect',bars=1)
    R=((4.6,9.0),(-4.6,9.0))
    for t in (0.3,0.7):
        s.win(R,t,1.0,2.0,4.1,'rect',bars=1); s.win(R,t,1.0,5.0,6.9,'rect',bars=1)

def build_refinement(s):
    s.band(-4.6,4.6,-9.0,9.0,1.25,1.55,mat='trim',off=0.1); s.band(-4.6,4.6,-9.0,9.0,4.55,4.85,mat='trim',off=0.1)
    s.band(-4.6,4.6,-9.0,9.0,7.0,7.3,mat='trim',off=0.12)
    s.steps(((-4.6,-9.0),(4.6,-9.0)),0.30,w=2.4,top=1.0,n=5)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
