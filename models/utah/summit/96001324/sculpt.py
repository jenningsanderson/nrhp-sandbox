#!/usr/bin/env python3
"""Park City High School Mechanical Arts Building (96001324) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: One-story brick mechanical arts building 1935-36 next to Park City High School, low-pitched gabled roof with surrounding parapet wall, walls broken into vertical panels by low-relief pilasters with stylized geometric concrete capitals projecting through coping (crenelated), front (east) facade three bays each divided into three sections by narrower pilasters, garage door in north end of front elevation, north+south elevations four bays, steel sash multi-light hopper windows throughout, rectangular plan ~4500 sq ft, 20 ft ceiling peak (Section 7 + photos).
MATCH: Candidate 0 explicitly rejected: 1551.4 m2 trace is the Park City High School footprint claimed by 15000959 in SU-1. Reassigned to candidate 1 (405.9 m2, 18.3 m) by size convergence with documented ~4500 sq ft (418 m2); identity held (reassignment, score 21.7).
Anchor = footprint ring vertex-mean (never the NRHP point). Overture
2026-12-16.0 footprint embedded below. No photo textures; unseen elevations
follow the documented bay rhythm and are labelled inference in README.md.
"""
import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
REF="96001324"; NAME='Park City High School Mechanical Arts Building'; GERS="689290c2-f7f3-42d3-b928-af0498f3862a"
ANG=35.00; EAVE=6.2; TOTAL=7.4
WALL=[0.66, 0.44, 0.34, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.50285065,40.65040465)
FOOTPRINTS=[{'gersId': '689290c2-f7f3-42d3-b928-af0498f3862a', 'version': 2, 'outline': [[-111.5026688, 40.6504201], [-111.502774, 40.6505307], [-111.5030325, 40.6503892], [-111.5029273, 40.6502786], [-111.5026688, 40.6504201]], 'wkb_hex': '010300000001000000050000000d2ec2b92be05bc09d1441f740534440ddd1ff722de05bc0a1c5089744534440cf143aaf31e05bc0f7d50bf43f534440ff70fcf52fe05bc0f32444543c5344400d2ec2b92be05bc09d1441f740534440'}]
PTS=footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"],ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
_uv=[(p[0]*math.cos(_th)+p[1]*math.sin(_th),-p[0]*math.sin(_th)+p[1]*math.cos(_th)) for p in PTS]
U0,U1=min(u for u,v in _uv),max(u for u,v in _uv)
V0,V1=min(v for u,v in _uv),max(v for u,v in _uv)
CU,CV=(U0+U1)/2,(V0+V1)/2
def build():
    if not getattr(Builder,"_su1_panelized",False):
        install_panelization(Builder,[True,2.4]); Builder._su1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def _pt(u,v,h):
        x,y=T(u,v); return [x,h,-y]
    def _quad(mat,a,b,c,d):
        n=max(1,int(max(math.dist(a,b),math.dist(d,c))/2.2)); m=max(1,int(max(math.dist(a,d),math.dist(b,c))/2.2))
        def mix(i,j):
            p=[a[k]*(1-i/n)*(1-j/m)+b[k]*(i/n)*(1-j/m)+c[k]*(i/n)*(j/m)+d[k]*(1-i/n)*(j/m) for k in range(3)]
            return _pt(p[0],p[1],p[2])
        for i in range(n):
            for j in range(m):
                s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=3,v=2)
    def gambrel(u0,u1,v0,v1,eave,ridge,axis):
        # two-pitch gambrel/clipped gable, panelized planes + gable triangles
        if axis=="v":  # ridge along v, gable faces front/back
            um=(u0+u1)/2; hw=(u1-u0)/2; kh=eave+(ridge-eave)*0.62
            for sgn in (-1,1):
                _quad("roof",(um+sgn*hw,v0-0.35,eave),(um+sgn*hw,v1+0.35,eave),
                      (um+sgn*hw*0.62,v1+0.35,kh),(um+sgn*hw*0.62,v0-0.35,kh))
                _quad("roof",(um+sgn*hw*0.62,v0-0.35,kh),(um+sgn*hw*0.62,v1+0.35,kh),
                      (um,v1+0.35,ridge),(um,v0-0.35,ridge))
            for v in (v0,v1):
                s.B.g.triangle("wall",_pt(u0,v,eave),_pt(u1,v,eave),_pt(um,v,ridge))
                s.B.g.triangle("wall",_pt(u0,v,eave),_pt(um,v,ridge),_pt(u0+hw*0.38,v,kh))
                s.B.g.triangle("wall",_pt(u1,v,eave),_pt(u1-hw*0.38,v,kh),_pt(um,v,ridge))
        else:  # ridge along u
            vm=(v0+v1)/2; hv=(v1-v0)/2; kh=eave+(ridge-eave)*0.62
            for sgn in (-1,1):
                _quad("roof",(u0-0.35,vm+sgn*hv,eave),(u1+0.35,vm+sgn*hv,eave),
                      (u1+0.35,vm+sgn*hv*0.62,kh),(u0-0.35,vm+sgn*hv*0.62,kh))
                _quad("roof",(u0-0.35,vm+sgn*hv*0.62,kh),(u1+0.35,vm+sgn*hv*0.62,kh),
                      (u1+0.35,vm,ridge),(u0-0.35,vm,ridge))
            for u in (u0,u1):
                s.B.g.triangle("wall",_pt(u,v0,eave),_pt(u,v1,eave),_pt(u,vm,ridge))
    def volume(u0,u1,v0,v1,eave,ridge,roof):
        s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,0,0.55,mat="trim")  # foundation
        s.walls(u0,u1,v0,v1,0.4,eave)
        if roof=="gable_u": s.roof_gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.35)
        elif roof=="gable_v": s.roof_gable(u0,u1,v0,v1,eave,ridge,axis="v",over=0.35)
        elif roof=="hip": s.roof_hip(u0,u1,v0,v1,eave,ridge,min(u1-u0,v1-v0)*0.42,over=0.4)
        elif roof=="mansard": s.roof_hip(u0,u1,v0,v1,eave,ridge,min(u1-u0,v1-v0)*0.30,over=0.35)
        elif roof=="gambrel_v": gambrel(u0,u1,v0,v1,eave,ridge,"v")
        elif roof=="gambrel_u": gambrel(u0,u1,v0,v1,eave,ridge,"u")
        elif roof=="pyramid": s.pyramid((u0+u1)/2,(v0+v1)/2,(u1-u0)/2+0.4,(v1-v0)/2+0.4,eave,ridge)
        elif roof=="pyramid": s.pyramid((u0+u1)/2,(v0+v1)/2,(u1-u0)/2+0.4,(v1-v0)/2+0.4,eave,ridge)
        elif roof=="flat":
            _n=max(1,int((u1-u0)/3))
            for _i in range(_n): s.box(u0-0.25+(u1-u0+0.5)*_i/_n,u0-0.25+(u1-u0+0.5)*(_i+1)/_n,v0-0.25,v1+0.25,eave,ridge,mat="roof")  # panelized flat slab
            s.band(u0,u1,v0,v1,ridge,ridge+0.28,mat="wall",off=0.10)     # parapet
        elif roof=="shed_back": s.roof_shed_v(u0,u1,v0,v1,ridge,eave,over=0.3)
        elif roof=="shed_side": s.roof_shed_u(u0,u1,v0,v1,eave,ridge,over=0.3)
    def face_seg(rect,face):
        u0,u1,v0,v1=rect
        return {"front":((u0,v0),(u1,v0)),"back":((u1,v1),(u0,v1)),
                "left":((u0,v1),(u0,v0)),"right":((u1,v0),(u1,v1))}[face]
    def openings(rect,face,count,h0,h1,w,kind="rect",skip=()):
        p,q=face_seg(rect,face)
        ts=[(i+0.5)/count for i in range(count) if i not in skip]
        W(p,q,ts,w,h0,h1,kind)
    def porch(rect,face,span,depth,roof_h,stories,cols,rail=False,gable=False,flat=False,screened=False):
        u0,u1,v0,v1=rect
        # porch slab + columns + roof outside the named face
        if face in ("front","back"):
            a,b=u0+(u1-u0)*span[0],u0+(u1-u0)*span[1]
            vv=v0-depth if face=="front" else v1; vv2=v0 if face=="front" else v1+depth
            s.box(a,b,min(vv,vv2),max(vv,vv2),0,0.45,mat="trim")
            for st in range(stories):
                h0=0.45+st*(roof_h-0.45); h1=h0+(roof_h-0.45)-(0.55 if st==stories-1 and not flat and not gable else 0)  # columns seated under porch roof
                for i in range(cols):
                    s.column(a+(b-a)*(i/(cols-1) if cols>1 else 0.5),
                             vv+0.18 if face=="front" else vv2-0.18,h0,h1,r=0.11)
                if rail: s.rail(((a,vv+0.18 if face=="front" else vv2-0.18),
                                 (b,vv+0.18 if face=="front" else vv2-0.18)),h0+0.05,h0+0.95,n=max(5,cols*3))
                if screened:
                    s.seg((a,vv+0.05),(b,vv+0.05),h0+0.5,h1-0.15,mat="accent")
            top=0.45+stories*(roof_h-0.45)
            if gable: s.roof_gable(a,b,min(vv,vv2),max(vv,vv2),top,top+1.1,axis="v",over=0.25)
            elif flat: s.box(a-0.2,b+0.2,min(vv,vv2)-0.2,max(vv,vv2)+0.2,top,top+0.22,mat="roof")
            else: s.roof_shed_v(a,b,min(vv,vv2),max(vv,vv2),
                                top-0.55 if face=="front" else top,top if face=="front" else top-0.55,over=0.25)
        else:
            a,b=v0+(v1-v0)*span[0],v0+(v1-v0)*span[1]
            uu=u0-depth if face=="left" else u1; uu2=u0 if face=="left" else u1+depth
            s.box(min(uu,uu2),max(uu,uu2),a,b,0,0.45,mat="trim")
            for st in range(stories):
                h0=0.45+st*(roof_h-0.45); h1=h0+(roof_h-0.45)
                for i in range(cols):
                    s.column(uu+0.18 if face=="left" else uu2-0.18,
                             a+(b-a)*(i/(cols-1) if cols>1 else 0.5),h0,h1,r=0.11)
                if rail: s.rail(((uu+0.18 if face=="left" else uu2-0.18,a),
                                 (uu+0.18 if face=="left" else uu2-0.18,b)),h0+0.05,h0+0.95,n=max(5,cols*3))
            top=0.45+stories*(roof_h-0.45)
            s.roof_shed_u(min(uu,uu2),max(uu,uu2),a,b,
                          top-0.55 if face=="left" else top,top if face=="left" else top-0.55,over=0.25)
    def bay(rect,face,t,w,depth,h):
        u0,u1,v0,v1=rect
        if face=="front":
            cu=u0+(u1-u0)*t; s.prism([(cu-w/2,v0),(cu-w*0.32,v0-depth),(cu+w*0.32,v0-depth),(cu+w/2,v0)],0.4,h,mat="wall",cap="roof")
            W((cu-w*0.32,v0-depth),(cu+w*0.32,v0-depth),[0.5],w*0.55,1.1,h-0.5)
        elif face=="left":
            cv=v0+(v1-v0)*t; s.prism([(u0,cv-w/2),(u0-depth,cv-w*0.32),(u0-depth,cv+w*0.32),(u0,cv+w/2)],0.4,h,mat="wall",cap="roof")
            W((u0-depth,cv-w*0.32),(u0-depth,cv+w*0.32),[0.5],w*0.55,1.1,h-0.5)
        else:
            cv=v0+(v1-v0)*t; s.prism([(u1,cv+w/2),(u1+depth,cv+w*0.32),(u1+depth,cv-w*0.32),(u1,cv-w/2)],0.4,h,mat="wall",cap="roof")
            W((u1+depth,cv+w*0.32),(u1+depth,cv-w*0.32),[0.5],w*0.55,1.1,h-0.5)
    def tower(rect,corner,size,h,roof,top,spire=False,dormers=False):
        u0,u1,v0,v1=rect; w,d=size
        cu=u0+w/2-0.4 if "left" in corner else u1-w/2+0.4
        cv=v0+d/2-0.4 if "front" in corner else v1-d/2+0.4
        s.walls(cu-w/2,cu+w/2,cv-d/2,cv+d/2,0.4,h)
        s.band(cu-w/2,cu+w/2,cv-d/2,cv+d/2,h-0.35,h,mat="trim",off=0.1)
        s.pyramid(cu,cv,w/2+0.3,d/2+0.3,h,top)
        if spire: s.cyl(cu,cv,0.07,top-0.2,top+1.1,mat="trim",seg=6)
        if dormers:
            for f in ("front","left","right"):
                p,q=face_seg((cu-w/2,cu+w/2,cv-d/2,cv+d/2),f); W(p,q,[0.5],0.7,h+0.5,top-1.2,"arch")
        p,q=face_seg((cu-w/2,cu+w/2,cv-d/2,cv+d/2),"front")
        W(p,q,[0.5],1.0,h*0.45,h-1.0,"arch")
    R0=(-13.56, 8.18, -7.70, 7.70)  # brick mechanical arts block, parapet
    volume(*R0,6.2,6.6,"flat")
    s.roof_gable(-12.86,7.48,-7.00,7.00,6.2,6.72,axis="u",over=0.1)  # low gable behind parapet
    openings(R0,"front",9,2.0,5.3,1.7,"rect",skip=(0,))
    openings(R0,"back",9,2.0,5.3,1.7,"rect",skip=())
    openings(R0,"left",4,2.0,5.3,1.7,"rect",skip=())
    openings(R0,"right",4,2.0,5.3,1.7,"rect",skip=())
    s.box(-13.03,-12.35,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(-13.17,-12.21,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-13.03,-12.35,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(-13.17,-12.21,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-10.20,-9.52,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(-10.34,-9.38,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-10.20,-9.52,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(-10.34,-9.38,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-6.73,-6.05,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(-6.87,-5.91,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-6.73,-6.05,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(-6.87,-5.91,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-3.03,-2.35,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(-3.17,-2.21,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(-3.03,-2.35,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(-3.17,-2.21,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    s.box(0.67,1.35,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(0.53,1.49,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(0.67,1.35,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(0.53,1.49,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    s.box(4.15,4.83,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(4.01,4.97,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(4.15,4.83,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(4.01,4.97,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    s.box(6.97,7.65,-7.98,-7.68,0,6.7,mat="wall")  # pilaster
    s.box(6.83,7.79,-8.03,-7.63,6.3,6.7,mat="trim")  # pilaster capital
    s.box(6.97,7.65,7.68,7.98,0,6.7,mat="wall")  # pilaster
    s.box(6.83,7.79,7.63,8.03,6.3,6.7,mat="trim")  # pilaster capital
    p,q=face_seg(R0,"front"); W(p,q,[0.055],2.6,0.15,2.55)  # garage door
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.4,0.15,2.75,"door")
    s.band(R0[0],R0[1],R0[2],R0[3],5.8,6.2,mat="trim",off=0.08)  # eave cornice
    # stage-5: crenelated capitals/parapet + garage door + steel sash
    for _u in (-12.69,-9.86,-6.39,-2.69,1.01,4.49,7.31):
        for _v in (-7.83,7.83):
            s.box(_u-0.58,_u+0.58,_v-0.26,_v+0.26,6.50,7.28,mat="trim")  # capital
            s.box(_u-0.26,_u+0.26,_v-0.20,_v+0.20,7.28,7.66,mat="wall")  # crenel finial
    s.box(-12.90,7.52,-7.02,7.02,6.58,6.82,mat="roof")  # flat slab behind parapet
    s.band(R0[0],R0[1],R0[2],R0[3],6.20,6.78,mat="trim",off=0.17)  # coping/parapet
    p,q=face_seg(R0,"front"); W(p,q,[0.072],3.20,0.15,3.42)  # garage door
    for _u in (-12.75,-11.95,-11.15):
        s.box(_u-0.06,_u+0.06,-8.02,-7.88,0.15,3.42,mat="trim")
    s.box(-13.85,-10.05,-8.04,-7.86,3.42,3.72,mat="trim")
    for _i in range(9):
        _u=-12.36+_i*2.415
        s.box(_u-0.05,_u+0.05,-7.96,-7.84,2.00,5.30,mat="trim")  # steel-sash mullions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 2.2019784450531006 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
