#!/usr/bin/env python3
"""Cataldo Mission (66000312), Off U.S. 10, Cataldo, Idaho.
Evidence (Section 7 read, Photos viewed): rectangular gable-roofed church 91ft10 long incl porch x 40ft8 wide x 52ft2 high, front north Greek Revival portico modified Tuscan six columns, triglyph cornice, modified Baroque pediment four wooden urns + cross, sunburst around bulls-eye window, deep-set windows thick walls east/south/west, clapboard painted yellow white trim, rock foundation. Photos front north/northwest/rear.
MATCH: named Cataldo Mission, polygon overlap, outline 26.4x15.7m vs documented 28.0x12.4m, model at documented width inset
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="66000312"; NAME='Cataldo Mission'; GERS="03d6a7d7-8e72-4718-896d-b0e5a0609f54"
ANG=0; EAVE=7.6; TOTAL=15.9
WALL=[0.8, 0.63, 0.29, 1]; ROOF=[0.46, 0.39, 0.31, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
CENTER=(0, 0)
ANCHOR=(-116.358253500,47.548609275)
FOOTPRINTS=[
 {'gersId': '03d6a7d7-8e72-4718-896d-b0e5a0609f54', 'version': 2, 'outline': [[-116.3581492, 47.5487263], [-116.3583414, 47.548728], [-116.3583578, 47.5484938], [-116.3581656, 47.548489], [-116.3581492, 47.5487263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ab459feaeb165dc0407ad4a93cc647406273c410ef165dc0223317b83cc647400ed18d55ef165dc086877a0b35c6474058a3682fec165dc09d9b36e334c64740ab459feaeb165dc0407ad4a93cc64740",-116.358253500,47.548609275)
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
    s.walls(-6.2,6.2,-13.0,10.0,0,EAVE); s.roof_gable(-6.2,6.2,-13.0,10.0,EAVE,14.9,axis='v')  # stage5: ridge raised toward documented 52ft2=15.9m total (cross top)
    s.box(-6.4,6.4,10.0,13.2,0,0.9,mat='trim'); s.box(-6.7,6.7,9.8,13.5,7.4,7.85,mat='trim')
    s.walls(-6.2,6.2,10.0,10.4,7.85,10.0)

def build_openings(s):
    for seg in (((6.2,10.0),(6.2,-13.0)),((-6.2,-13.0),(-6.2,10.0))):
        for t in (0.18,0.38,0.58,0.78): s.win(seg,t,1.0,2.6,5.6,'rect',bars=1)
    s.win(((-6.2,-13.0),(6.2,-13.0)),0.5,1.0,3.0,5.4,'rect',bars=1)
    s.win(((-3.0,10.0),(3.0,10.0)),0.5,1.8,0.9,4.6,'rect')
    for t in (0.18,0.82): s.win(((-6.2,10.0),(6.2,10.0)),t,0.95,2.8,5.4,'rect',bars=1)
    s.win(((-6.2,13.56),(6.2,13.56)),0.5,1.25,9.75,11.0,'disc')  # bulls-eye in Baroque pediment face

def build_refinement(s):
    for uu in (-5.4,-3.3,-1.1,1.1,3.3,5.4):
        s.column(uu,12.9,0.9,7.4,0.30); s.box(uu-0.42,uu+0.42,12.55,13.25,7.05,7.45,mat='trim')
        s.box(uu-0.30,uu+0.30,13.28,13.56,7.5,7.85,mat='trim')  # triglyph above each column
    # stage5: modified Baroque pediment = stepped/curved profile (not a triangle):
    # broad shoulders curving up to a central arched crest, all seated on the cornice (7.85)
    for hw,h1 in ((6.7,8.55),(5.9,9.15),(4.9,9.85),(3.8,10.65),(2.7,11.55),(1.7,12.45),(0.95,13.05)):
        s.box(-hw,hw,12.85,13.5,7.85,h1,mat='wall')
    s.box(-6.85,6.85,12.8,13.58,7.85,8.18,mat='trim')
    # four wooden urns ON the pediment steps (pedestal+body+lid, bases seated on step tops)
    for uu,base in ((-5.55,8.55),(-3.25,10.65),(3.25,10.65),(5.55,8.55)):
        s.box(uu-0.34,uu+0.34,13.0,13.42,base,base+0.28,mat='trim')
        s.cyl(uu,13.21,0.30,base+0.28,base+0.95,mat='trim',seg=10)
        s.cone(uu,13.21,0.34,base+0.95,base+1.35,mat='trim',seg=10)
    # sunburst: radiating trim rays around the bulls-eye (centre u0,h10.38) on pediment face
    for k in range(16):
        a=math.radians(k*22.5); ru,rv=1.05*math.cos(a),1.05*math.sin(a)
        s.box(ru-0.11,ru+0.11,13.5,13.62,10.38+rv-0.11,10.38+rv+0.11,mat='trim')
    cross_(s,0,13.2,13.05,1.9)  # cross top 15.9m = documented 52ft2
    s.steps(((-2.0,13.2),(2.0,13.2)),0.5,w=3.0,top=0.9,n=5)
    s.band(-6.2,6.2,-13.0,10.0,7.15,7.5,mat='trim',off=0.1)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 15.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
