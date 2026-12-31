#!/usr/bin/env python3
"""First United Methodist Church (79000793), 618 Wallace Ave., Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): white pressed brick First United Methodist, stepped gabled facade, low and high towers mock battlements taller spire lower hipped finial, cruciform plan shallow transepts stepped gables, terra-cotta window arches varied segmental/flat/Tudor/Gothic, stained tracery, education building added right rear 1957. Photos front north tall tower east low west, view northeast.
MATCH: merged Saint Thomas outline contains UMC west portion, NRHP point in west/north portion; church inset west, east/south fabric demoted; education addition demoted low
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000793"; NAME='First United Methodist Church'; GERS="ded3c090-4f94-4999-8efa-7fdaadbb77db"
ANG=0; EAVE=9.2; TOTAL=17.5
WALL=[0.85, 0.83, 0.79, 1]; ROOF=[0.31, 0.29, 0.27, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(-11, 2)
ANCHOR=(-116.773335442,47.676223150)
FOOTPRINTS=[
 {'gersId': 'ded3c090-4f94-4999-8efa-7fdaadbb77db', 'version': 2, 'outline': [[-116.7736248, 47.6760826], [-116.7736247, 47.6760227], [-116.7735408, 47.6760227], [-116.7735408, 47.676082], [-116.7734284, 47.6760821], [-116.7734284, 47.6760258], [-116.7733581, 47.6760259], [-116.7733581, 47.6760813], [-116.7733582, 47.6762371], [-116.7731915, 47.6762372], [-116.7731915, 47.6761949], [-116.7728676, 47.676195], [-116.7728677, 47.6763429], [-116.7729618, 47.6763428], [-116.7729617, 47.676325], [-116.7731983, 47.6763249], [-116.7731983, 47.6762859], [-116.7733454, 47.6762858], [-116.7733454, 47.6763414], [-116.7734238, 47.6763414], [-116.7734239, 47.6763935], [-116.7735933, 47.6763935], [-116.7735932, 47.6763446], [-116.7736249, 47.6763446], [-116.7736248, 47.6760826]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000019000000f8d7971183315dc08432e8df89d647402e782c1183315dc043ed6de987d64740ca8745b181315dc043ed6de987d64740ca8745b181315dc007b5dfda89d647400cf3d4d97f315dc09c74b6db89d647400cf3d4d97f315dc049206f0388d6474030e6f8b27e315dc0dedf450488d6474030e6f8b27e315dc0f57700d589d64740fb4564b37e315dc0c36bf2ef8ed64740e48233f87b315dc0582bc9f08ed64740e48233f87b315dc06a9cf28d8dd64740d588aaa976315dc0ff5bc98e8dd64740a0e815aa76315dc0df30766792d64740ab03c53478315dc04a719f6692d64740e0a3593478315dc0cd3b4ed191d64740a9f4b8147c315dc0387c77d091d64740a9f4b8147c315dc07b9f4f8990d64740c560b47d7e315dc0e6df788890d64740c560b47d7e315dc026f7e05a92d64740adbc89c67f315dc026f7e05a92d64740771cf5c67f315dc00eddec0f94d64740e7f9788d82315dc00eddec0f94d647401c9a0d8d82315dc0c1e9b87592d64740c337031283315dc0c1e9b87592d64740f8d7971183315dc08432e8df89d64740",-116.773335442,47.676223150)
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
    s.walls(2.0,16.0,-12.0,4.0,0,1.0,mat='roof'); s.box(2.0,16.0,-12.0,4.0,1.0,1.2,mat='roof')  # stage5: demoted merged fabric shrunk/lowered
    s.walls(-19.0,-5.0,-13.0,15.0,0,EAVE); s.roof_gable(-19.0,-5.0,-13.0,15.0,EAVE,13.4,axis='v')
    s.walls(-21.0,-3.0,-2.0,6.0,0,7.8); s.roof_gable(-21.0,-3.0,-2.0,6.0,7.8,11.2,axis='u')
    s.walls(-7.5,-3.0,14.0,18.6,0,12.6); s.box(-7.5,-3.0,14.0,18.6,12.6,13.2,mat='wall'); s.pyramid(-5.25,16.3,1.38,1.48,13.0,TOTAL,mat='roof')  # stage5: tall slender spire
    s.walls(-20.5,-16.0,14.0,18.6,0,10.8); s.box(-20.5,-16.0,14.0,18.6,10.8,11.4,mat='wall'); s.pyramid(-18.25,16.3,1.85,1.95,11.3,13.3,mat='roof'); s.box(-18.45,-18.05,16.1,16.5,13.3,14.1,mat='trim')  # low tower hipped cap + finial
    s.walls(-16.0,-7.5,15.0,18.8,0,10.4)

def build_openings(s):
    F=((-16.0,18.8),(-7.5,18.8))
    s.win(F,0.5,3.2,3.4,8.6,'gothic',bars=2)
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.8,1.5,3.0,'arch')
    s.win(((-7.5,18.6),(-3.0,18.6)),0.5,1.1,7.6,11.2,'arch',bars=1)
    s.win(((-20.5,18.6),(-16.0,18.6)),0.5,1.1,6.8,9.8,'arch',bars=1)
    s.win(((-7.5,18.6),(-3.0,18.6)),0.5,1.5,0.4,3.4,'gothic')
    for seg in (((-5.0,15.0),(-5.0,-13.0)),((-19.0,-13.0),(-19.0,15.0))):
        for t in (0.18,0.38,0.62,0.82): s.win(seg,t,1.05,2.4,6.8,'gothic',bars=1)
    s.win(((-21.0,-2.0),(-21.0,6.0)),0.5,1.6,2.6,7.0,'gothic',bars=1)
    s.win(((-3.0,6.0),(-3.0,-2.0)),0.5,1.6,2.6,7.0,'gothic',bars=1)

def build_refinement(s):
    stepped_gable(s,-16.0,-7.5,18.8,10.4,13.2,steps=5)
    stepped_gable_u(s,-21.0,-2.0,6.0,7.8,10.6,steps=4); stepped_gable_u(s,-3.0,-2.0,6.0,7.8,10.6,steps=4)
    for uu,vv,hh in ((-7.3,18.4,12.6),(-3.2,18.4,12.6),(-20.3,18.4,10.8),(-16.2,18.4,10.8),
                     (-7.3,14.2,12.6),(-3.2,14.2,12.6),(-20.3,14.2,10.8),(-16.2,14.2,10.8)):
        s.box(uu-0.28,uu+0.28,vv-0.28,vv+0.28,hh,hh+1.1,mat='wall')  # mock battlements, all tower corners
    for hh in (10.3,10.75,11.2): s.box(-5.85,-4.65,18.55,18.78,hh,hh+0.1,mat='trim')  # tall-tower louver slats
    s.box(-18.5,-18.1,16.1,16.5,13.6,14.6,mat='trim')
    s.steps(((-7.5,18.6),(-3.0,18.6)),0.5,w=2.6,top=0.4,n=3)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 17.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
