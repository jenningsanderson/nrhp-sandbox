#!/usr/bin/env python3
"""St. Thomas Catholic Church (77000463), 919 Indiana Ave., Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): Romanesque salmon pressed brick church 7800sqft, towers 68/74ft taller spire (OCR 168 read against photo), three round arches Tenino sandstone entry porch, six rectangular stained windows below sandstone round arch on gabled central facade finial cross, corner finials both towers, spire painted galvanized iron. Photo facade from southwest: tall tower SW, short tower NW, front west.
MATCH: named Saint Thomas merged outline 1159m2 whole church/school/UMC block; church inset east portion front west, west/north fabric demoted low; documented area 725m2
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000463"; NAME='St. Thomas Catholic Church'; GERS="ded3c090-4f94-4999-8efa-7fdaadbb77db"
ANG=0; EAVE=9.0; TOTAL=22.5
WALL=[0.67, 0.43, 0.33, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(12, -2)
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
    # stage5: demoted merged-block fabric shrunk + lowered to 1.2m; church dominates plan/elevation
    s.walls(-20.0,-6.0,-13.0,11.0,0,1.0,mat='roof'); s.box(-20.0,-6.0,-13.0,11.0,1.0,1.2,mat='roof')
    s.walls(29.0,34.0,-1.0,7.0,0,1.0,mat='roof'); s.box(29.0,34.0,-1.0,7.0,1.0,1.2,mat='roof')
    s.walls(2.0,28.0,-12.0,10.0,0,EAVE); s.roof_gable(2.0,28.0,-12.0,10.0,EAVE,14.2,axis='u')
    s.walls(0.0,7.0,-16.0,-9.0,0,15.0); s.box(0.0,7.0,-16.0,-9.0,15.0,15.7,mat='trim'); s.pyramid(3.5,-12.5,3.3,3.3,15.7,17.1,mat='roof'); s.pyramid(3.5,-12.5,1.55,1.55,16.9,TOTAL,mat='roof')  # stage5: tall slender spire (broach + narrow shaft)
    s.walls(0.0,7.0,7.0,14.0,0,13.2); s.box(0.0,7.0,7.0,14.0,13.2,13.9,mat='trim'); s.pyramid(3.5,10.5,3.3,3.3,13.9,15.1,mat='roof'); s.pyramid(3.5,10.5,1.6,1.6,14.9,17.6,mat='roof')
    s.walls(0.0,2.5,-7.0,5.0,0,10.6)

def build_openings(s):
    F=((0.0,-7.0),(0.0,5.0))
    for t in (0.16,0.30,0.44,0.58,0.72,0.86): s.win(F,t,0.95,2.2,6.8,'rect',bars=1)
    s.win(F,0.5,3.6,7.2,10.2,'arch',bars=2)
    s.win(((0.0,-16.0),(0.0,-9.0)),0.5,1.1,4.0,9.5,'arch',bars=1)
    s.win(((0.0,7.0),(0.0,14.0)),0.5,1.1,4.0,8.8,'arch',bars=1)
    for t in (0.35,0.65):  # belfry arches under each spire
        s.win(((0.0,-16.0),(0.0,-9.0)),t,0.85,11.6,14.4,'arch'); s.win(((0.0,7.0),(0.0,14.0)),t,0.85,10.2,12.8,'arch')
    for seg in (((2.0,-12.0),(28.0,-12.0)),((28.0,10.0),(2.0,10.0))):
        for t in (0.16,0.36,0.56,0.76,0.92): s.win(seg,t,1.15,2.6,7.2,'arch',bars=1)
    s.win(((28.0,-12.0),(28.0,10.0)),0.5,1.4,2.8,7.4,'arch',bars=1)

def build_refinement(s):
    pediment_u(s,0.0,-7.0,5.0,10.6,13.8); cross_(s,0.2,-1.0,13.8,1.1)
    for uu,vv,hh in ((0.3,-15.7,15.0),(6.7,-15.7,15.0),(0.3,13.7,13.2),(6.7,13.7,13.2)):
        s.box(uu-0.3,uu+0.3,vv-0.3,vv+0.3,hh,hh+1.5,mat='trim'); s.pyramid(uu,vv,0.42,0.42,hh+1.5,hh+2.6,mat='roof')
    for vv in (-5.0,-1.0,3.0): s.column(-0.7,vv,0.5,3.6,0.22)
    s.box(-1.2,0.2,-6.4,4.4,3.6,4.0,mat='trim')
    s.steps(((0.0,-6.0),(0.0,4.0)),0.5,w=4.0,top=0.5,n=3)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 22.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
