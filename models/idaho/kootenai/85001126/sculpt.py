#!/usr/bin/env python3
"""Davey, Harvey M., House (85001126), 315 Wallace Ave., Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): 1908 two-and-half-story red brick house rectangular plan full basement stone, front-facing gable roof two chimneys four pedimented dormers two each side, two-story segmentally arched facade windows three second center wider, panel band + three-part segmental attic window, first bay window + off-center door full front porch low hip tapered round columns paneled piers balustrade dentil frieze, west bay hipped, rear porch enclosed clapboard, 1/1 sash. Photo southwest front/side.
MATCH: named Greenbriar Inn point-in, outline 370m2 includes east/north inn additions demoted, house inset west/south
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001126"; NAME='Davey, Harvey M., House'; GERS="515e091b-f56c-44d5-b4a9-e63a03f3adcb"
ANG=0; EAVE=7.0; TOTAL=10.8
WALL=[0.51, 0.27, 0.2, 1]; ROOF=[0.31, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, -3)
ANCHOR=(-116.781725233,47.677045540)
FOOTPRINTS=[
 {'gersId': '515e091b-f56c-44d5-b4a9-e63a03f3adcb', 'version': 2, 'outline': [[-116.781609, 47.6769024], [-116.7816, 47.6770462], [-116.7817084, 47.6770493], [-116.7817057, 47.6770915], [-116.7815883, 47.6770882], [-116.7815843, 47.6771536], [-116.7817631, 47.6771586], [-116.7817663, 47.6771083], [-116.7817903, 47.677109], [-116.7817915, 47.6770887], [-116.78182, 47.6770757], [-116.7818271, 47.6769826], [-116.7818024, 47.6769617], [-116.7817594, 47.6769605], [-116.7817627, 47.6769068], [-116.781609, 47.6769024]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000100000009850c1e105325dc0be4ae3bca4d647406ea301bc05325dc0c7702b73a9d647408b40ab8207325dc0cda32c8da9d647403226587707325dc026732cefaad64740ebdbee8a05325dc0f6c07dd3aad647404be4277a05325dc0302f1bf8acd647400eee186808325dc0429a0c22add647405be7847508325dc0d22c1a7cabd647401fb52eda08325dc0e469f981abd647409c3237df08325dc0de7eafd7aad64740f5d6c05609325dc04a35a26aaad647401968887409325dc0047ba75da7d64740ccfbee0c09325dc0811255aea6d64740cc15945808325dc0871744a4a6d64740e46e6b6608325dc05238cce1a4d647409850c1e105325dc0be4ae3bca4d64740",-116.781725233,47.677045540)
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
    s.walls(6.6,9.6,-8.0,4.0,0,1.0,mat='roof'); s.box(6.6,9.6,-8.0,4.0,1.0,1.2,mat='roof')  # stage5: inn-addition slab shrunk/lowered
    s.walls(-6.0,6.0,-11.0,6.0,0,EAVE); s.roof_gable(-6.0,6.0,-11.0,6.0,EAVE,TOTAL,axis='v')
    s.box(-6.2,6.2,-14.2,-11.0,0,0.8,mat='wall'); s.box(-6.5,6.5,-14.5,-10.8,3.5,3.85,mat='roof')
    s.walls(-7.4,-6.0,-4.0,1.0,0,3.4); s.roof_hip(-7.4,-6.0,-4.0,1.0,3.4,4.4,0.6)
    s.walls(-5.0,5.0,6.0,9.5,0,3.4); s.roof_hip(-5.0,5.0,6.0,9.5,3.4,4.6,2.6)

def build_openings(s):
    F=((-6.0,-11.0),(6.0,-11.0))
    s.win(F,0.68,1.15,0.8,3.3,'rect')
    for t in (0.22,0.42): s.win(F,t,1.15,1.3,3.3,'arch',bars=1)
    for t in (0.24,0.5,0.76): s.win(F,t,1.15,4.1,6.7,'arch',bars=1)
    s.win(F,0.5,2.0,7.7,9.5,'arch',bars=2)
    for seg in (((6.0,-11.0),(6.0,6.0)),((-6.0,6.0),(-6.0,-11.0))):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,0.95,1.5,3.4,'rect',bars=1); s.win(seg,t,0.95,4.3,6.4,'rect',bars=1)
    R=((6.0,6.0),(-6.0,6.0))
    for t in (0.3,0.55,0.8): s.win(R,t,0.95,4.3,6.4,'rect',bars=1)

def build_refinement(s):
    for uu in (-5.8,-3.0,0.0,3.0,5.8): s.column(uu,-14.0,0.8,3.5,0.15)
    s.dormer(6.0,-6.0,'E',7.4,w=1.25,h=1.5,depth=1.4); s.dormer(6.0,1.0,'E',7.4,w=1.25,h=1.5,depth=1.4)
    s.dormer(-6.0,-6.0,'W',7.4,w=1.25,h=1.5,depth=1.4); s.dormer(-6.0,1.0,'W',7.4,w=1.25,h=1.5,depth=1.4)
    # stage5: exactly the two documented chimneys, embedded through roof slopes (no extras, no float)
    s.box(-4.6,-3.7,-2.0,-1.1,6.2,11.2,mat='wall'); s.box(-4.78,-3.52,-2.18,-0.92,10.85,11.2,mat='trim')
    s.box(3.7,4.6,2.0,2.9,6.2,11.2,mat='wall'); s.box(3.52,4.78,1.82,3.08,10.85,11.2,mat='trim')
    s.steps(((-6.2,-14.2),(6.2,-14.2)),0.68,w=2.4,top=0.8,n=5)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
