#!/usr/bin/env python3
"""Jenkins, Joseph J., House (84002315) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Two-story rectangular house 1891, gable roof, gable end to street with side entrance (shotgun-like), set into hillside (one story below grade at front), steep stairs to front door with small hip-roof porch (lathe-turned piers, straight-post balustrade), three-part Italianate bay flanking porch/door (double-hung windows, modillion cornice, inset panels), second entrance north wall to lower level (Section 7 + photo).
MATCH: Candidate 0 accepted by nearest/size convergence but identity held: score 28.8 (<34), 11.2 m, near-tie with candidate 1 (28.6, 11.4 m); 126.6 m2 fits two-story rectangle + bay.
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
REF="84002315"; NAME='Jenkins, Joseph J., House'; GERS="8bbd26c2-fadd-45e3-977b-9e934e9a0cc1"
ANG=90.00; EAVE=6.6; TOTAL=9.7
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.49324087,40.63873410)
FOOTPRINTS=[{'gersId': '8bbd26c2-fadd-45e3-977b-9e934e9a0cc1', 'version': 2, 'outline': [[-111.4932487, 40.6386732], [-111.4931239, 40.6386919], [-111.493142, 40.6387619], [-111.4932154, 40.6387509], [-111.4932264, 40.6387932], [-111.4932895, 40.6387837], [-111.4932781, 40.63874], [-111.4933174, 40.6387342], [-111.4933091, 40.6387022], [-111.4932582, 40.6387098], [-111.4932487, 40.6386732]], 'wkb_hex': '0103000000010000000b000000d9d2fe6291df5bc0746a1d0bc051444010d88b578fdf5bc02c5cfba7c05144402e9276a38fdf5bc025372ff3c25144408c3853d790df5bc031e5e896c25144408661760591df5bc01f74bff9c3514440747d1f0e92df5bc0e35b0eaac351444050d54ede91df5bc0d252793bc25144400ee3248392df5bc01aebd10ac25144406ed4546092df5bc00e7162fec0514440f75ed78a91df5bc03e51233ec1514440d9d2fe6291df5bc0746a1d0bc0514440'}]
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
        elif roof=="flat":
            s.box(u0-0.25,u1+0.25,v0-0.25,v1+0.25,eave,ridge,mat="roof")  # thin slab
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
    R0=(-6.73, 0.61, -4.88, 6.46)  # two-story block, gable end to street
    volume(*R0,6.6,9.2,"gable_v")
    openings(R0,"front",2,4.0,6.2,1.05,"rect",skip=(0,))
    openings(R0,"front",1,6.8999999999999995,8.399999999999999,0.9,"rect",skip=())
    porch(R0,"front",(0.52, 0.98),1.9,3.7,1,3,rail=True,gable=False,flat=False,screened=False)
    p,q=face_seg(R0,"front"); W(p,q,[0.74],1.05,0.45,3.0500000000000003,"door")
    _bc=R0[0]+(R0[1]-R0[0])*0.26
    s.prism([(_bc-1.7,R0[2]),(_bc-1.05,R0[2]-1.5),(_bc+1.05,R0[2]-1.5),(_bc+1.7,R0[2])],0.45,4.6,mat="wall",cap="roof")
    W((_bc-1.05,R0[2]-1.5),(_bc+1.05,R0[2]-1.5),[0.5],1.35,1.15,3.9)
    W((_bc-1.7,R0[2]),(_bc-1.05,R0[2]-1.5),[0.5],0.8,1.15,3.9)
    W((_bc+1.05,R0[2]-1.5),(_bc+1.7,R0[2]),[0.5],0.8,1.15,3.9)
    s.seg((_bc-1.25,R0[2]-1.52),(_bc+1.25,R0[2]-1.52),4.35,4.62,mat="trim",off=0.05)
    s.seg((_bc-0.85,R0[2]-1.52),(_bc+0.85,R0[2]-1.52),0.55,1.0,mat="trim",off=0.05)
    openings(R0,"left",4,4.0,6.2,1.05,"rect",skip=())
    openings(R0,"left",4,0.9,3.1,1.0,"rect",skip=())
    openings(R0,"right",4,4.0,6.2,1.05,"rect",skip=())
    openings(R0,"right",3,0.9,3.1,1.0,"rect",skip=(0,))
    p,q=face_seg(R0,"right"); W(p,q,[0.14],0.95,0.45,3.0500000000000003,"door")
    openings(R0,"back",2,4.0,6.2,1.05,"rect",skip=())
    s.steps(face_seg(R0,"front"),0.74,w=2.0,top=0.5,n=6)
    s.chimney(-3.06,1.93,2.0,9.7,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],3.55,3.85,mat="trim",off=0.08)  # eave cornice
    s.band(R0[0],R0[1],R0[2],R0[3],6.279999999999999,6.6,mat="trim",off=0.08)  # eave cornice

    # --- stage-5 fix round: judge largest discrepancy first; identity/footprint unchanged ---
    def _sub(p,q,t0,t1):
        return ((p[0]+(q[0]-p[0])*t0,p[1]+(q[1]-p[1])*t0),(p[0]+(q[0]-p[0])*t1,p[1]+(q[1]-p[1])*t1))
    def hdr(rect,face,ts,ww,hh,sill=None):
        p,q=face_seg(rect,face); L=((q[0]-p[0])**2+(q[1]-p[1])**2)**0.5
        for t in ts:
            a,b=_sub(p,q,t-(ww/2+0.15)/L,t+(ww/2+0.15)/L)
            s.seg(a,b,hh,hh+0.24,mat="trim",off=0.17)
            if sill is not None: s.seg(a,b,sill-0.16,sill,mat="trim",off=0.17)
    def corners(rect,h):
        for u in (rect[0],rect[1]):
            for v in (rect[2],rect[3]): s.box(u-0.10,u+0.10,v-0.10,v+0.10,0.45,h,mat="trim")
    def cheek(rect,span,depth,h,side="start"):
        u0,u1,v0,v1=rect; a=u0+(u1-u0)*(span[0] if side=="start" else span[1])
        s.seg((a,v0-depth),(a,v0),0.45,h,mat="wall",off=0.02)
        s.box(a-0.09,a+0.09,v0-depth-0.09,v0-depth+0.09,0.45,h,mat="trim")
    def recess(rect,span,h):
        p,q=face_seg(rect,"front"); a,b=_sub(p,q,span[0],span[1])
        s.seg(a,b,0.45,h,mat="roof",off=0.015)

    s.brackets(face_seg(R0,"front"),4.55,n=9); corners(R0,6.6)
    s.band(R0[0],R0[1],R0[2],R0[3],0.55,0.72,mat="trim",off=0.10)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 3.712510347366333 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
