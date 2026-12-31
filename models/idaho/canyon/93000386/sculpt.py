#!/usr/bin/env python3
"""Beale, F. F., House (93000386), 1802 Cleveland Blvd., Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): two-story frame cross-gabled Tudor Revival, main rectangle 29x37ft, east music-room projection 9x18ft single-story shed roof banked windows (2 front/4 side/3 rear) with front door, west attached garage 12x22ft hipped roof, small front porch west corner under extended gable, front bank of four 6/9 sash, front gable four 6/6 in pairs + attic vent, east gable similar pairs, rear shed dormer sleeping porch long row, west round-arch stair window, clapboard first floor / wood shingle second, wood shingle roof, concrete foundation. Photos front/east/rear/west.
MATCH: candidate dist0.8m area153m2; documented main+music+garage footprint sums to outline scale, ML hexagon simplified to documented rectangles
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000386"; NAME='Beale, F. F., House'; GERS="b9b03cb7-d217-4c39-9663-4dc625686c17"
ANG=0; EAVE=6.2; TOTAL=9.6
# stage5: B/W photos only, no documented colour; mid warm grey-brown, not near-black
WALL=[0.55, 0.46, 0.37, 1]; ROOF=[0.40, 0.35, 0.30, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
CENTER=(0, 0)
ANCHOR=(-116.679360667,43.656845333)
FOOTPRINTS=[
 {'gersId': 'b9b03cb7-d217-4c39-9663-4dc625686c17', 'version': 2, 'outline': [[-116.679241, 43.656823], [-116.67934, 43.656895], [-116.679373, 43.656871], [-116.6794, 43.656891], [-116.679468, 43.656842], [-116.679342, 43.65675], [-116.679241, 43.656823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000008d463eaf782b5dc05c21acc612d4454056b77a4e7a2b5dc0f5f3a62215d445404432e4d87a2b5dc06d58535914d44540c139234a7b2b5dc0b404190115d445406dab59677c2b5dc0d2510e6613d445402733de567a2b5dc0f2d24d6210d445408d463eaf782b5dc05c21acc612d44540",-116.679360667,43.656845333)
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
    s.walls(-4.4,4.4,-6.0,5.3,0,EAVE); s.roof_gable(-4.4,4.4,-6.0,5.3,EAVE,TOTAL,axis='v')
    s.roof_gable(-4.4,4.4,-2.0,3.0,EAVE-0.4,TOTAL-0.7,axis='u')
    s.walls(4.4,7.2,-1.0,4.5,0,3.4); s.roof_shed_u(4.4,7.2,-1.0,4.5,4.1,3.4)
    s.walls(-8.1,-4.4,-6.0,0.8,0,3.2); s.roof_hip(-8.1,-4.4,-6.0,0.8,3.2,4.6,2.2)
    s.box(-4.4,-1.9,5.3,7.0,0,0.7,mat='wall'); s.box(-4.6,-1.7,5.2,7.2,3.1,3.35,mat='roof')

def build_openings(s):
    F=((-4.4,5.3),(4.4,5.3))
    for t in (0.39,0.47,0.55,0.63): s.win(F,t,0.68,1.6,3.2,'rect',bars=1)
    for t in (0.38,0.46,0.58,0.66): s.win(F,t,0.68,4.4,5.9,'rect',bars=1)
    s.win(F,0.53,0.45,7.6,8.6,'rect')
    s.win(((-4.4,5.3),(-1.9,5.3)),0.5,1.1,0.7,3.0,'rect')
    E=((7.2,4.5),(7.2,-1.0))
    for t in (0.15,0.38,0.62,0.85): s.win(E,t,0.72,1.25,2.95,'rect',bars=1)
    s.win(((4.4,4.5),(7.2,4.5)),0.35,0.9,1.1,3.0,'rect',bars=1); s.win(((4.4,4.5),(7.2,4.5)),0.78,1.0,0.4,2.9,'rect')
    s.win(((4.4,-1.0),(7.2,-1.0)),0.5,0.9,1.1,3.0,'rect',bars=1)
    s.win(((4.4,5.3),(4.4,-6.0)),0.18,1.5,4.3,6.0,'rect',bars=1)
    R=((4.4,-6.0),(-4.4,-6.0))
    for t in (0.18,0.34,0.5,0.66,0.82): s.win(R,t,0.95,4.2,5.9,'rect',bars=1)
    for t in (0.25,0.55,0.8): s.win(R,t,0.95,1.5,3.3,'rect',bars=1)
    s.win(((-4.4,-6.0),(-4.4,5.3)),0.72,0.95,4.0,6.2,'arch',bars=1)
    G=((-8.1,0.8),(-4.4,0.8))
    for t in (0.25,0.55,0.82): s.win(G,t,0.7,1.4,2.6,'rect')

def build_refinement(s):
    s.column(-2.0,6.9,0.7,3.1,0.13); s.column(-4.3,6.9,0.7,3.1,0.13)
    s.steps(((-4.4,7.0),(-1.9,7.0)),0.5,w=1.8,top=0.7,n=4)
    s.box(-1.2,-0.3,-3.5,-2.6,5.8,9.9,mat='wall'); s.box(-1.35,-0.15,-3.65,-2.45,9.55,9.9,mat='trim')  # chimney embedded in roof slope
    s.band(-4.4,4.4,-6.0,5.3,3.55,3.75,mat='trim',off=0.08)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
