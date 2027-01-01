#!/usr/bin/env python3
"""Summit County Courthouse (78002694) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: White sandstone, rock-faced coursed ashlar, 2.5-story rectangle, broad hip roof with central cross gable to west entry, segmental-arched entry arcade, stepped gable with volute buttresses and paired round-arched windows, dentilled cornice, south square tower with pyramidal roof and gabled dormers (Section 7 + photos).
MATCH: Candidate 0 accepted: named Summit County Courthouse, score 62.1, 2.9 m. Trace (1928.6 m2) is merged with modern additions; the documented 1903-04 building is modelled within it, not filling the trace.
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
REF="78002694"; NAME='Summit County Courthouse'; GERS="3d8a9714-f1d2-4550-a8a8-5996ab04a38b"
ANG=295.00; EAVE=10.5; TOTAL=16.5
WALL=[0.86, 0.83, 0.75, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-111.39879085,40.91819312)
FOOTPRINTS=[{'gersId': '3d8a9714-f1d2-4550-a8a8-5996ab04a38b', 'version': 2, 'outline': [[-111.3986265, 40.9181907], [-111.3983901, 40.9182728], [-111.3984936, 40.9184428], [-111.3987392, 40.9183574], [-111.398802, 40.9184605], [-111.3990452, 40.9183759], [-111.3989051, 40.9181458], [-111.3991919, 40.9180461], [-111.3991157, 40.917921], [-111.3988184, 40.9180245], [-111.3988022, 40.9179979], [-111.3985603, 40.918082], [-111.3986265, 40.9181907]], 'wkb_hex': '0103000000010000000d0000006a34b91883d95bc0e4fed9458775444036a330397fd95bc036678ef68975444094ea4ceb80d95bc0939f9e888f75444086e86bf184d95bc011853bbc8c75444015e5d2f885d95bc07b15191d907544400de8e0f489d95bc0a0f76b578d75444049ad41a987d95bc0d9fa33cd8575444000d52e5c8cd95bc034dcdb88827544407db4931c8bd95bc0e3a7716f7e754440c1429c3d86d95bc0a036aad381754440aaa4a9f985d95bc0fa2587f480754440f97e0f0382d95bc0ec8502b6837544406a34b91883d95bc0e4fed94587754440'}]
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
                h0=0.45+st*(roof_h-0.45); h1=h0+(roof_h-0.45)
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
    R0=(-3.67, 20.33, -30.35, -13.35)  # documented volume 1: hip, eave 10.5 ridge 14.5
    volume(*R0,10.5,14.5,"hip")
    R1=(-7.51, -0.51, -35.67, -30.67)  # documented volume 2: gable_v, eave 13.5 ridge 16.5
    volume(*R1,10.5,14.6,"gable_v")  # stage-5: entry cross-gable meets hip eave
    openings(R0,"front",5,1.6,4.6,1.2,"arch",skip=())
    openings(R0,"front",5,6.0,9.4,1.2,"arch",skip=())
    openings(R0,"left",6,1.6,4.6,1.15,"rect",skip=())
    openings(R0,"left",6,6.0,9.4,1.15,"rect",skip=())
    openings(R0,"right",6,1.6,4.6,1.15,"rect",skip=())
    openings(R0,"right",6,6.0,9.4,1.15,"rect",skip=())
    openings(R0,"back",5,1.6,4.6,1.15,"rect",skip=())
    openings(R0,"back",5,6.0,9.4,1.15,"rect",skip=())
    p,q=face_seg(R0,"front"); W(p,q,[0.5],2.2,0.45,4.2,"arch")
    s.steps(face_seg(R0,"front"),0.5,w=2.2,top=0.5,n=3)
    tower(R0,"front-left",(5.5, 5.5),13.4,"pyramid",17.2,spire=False,dormers=False)
    s.box(-6.61,-1.41,-35.92,-35.12,13.049999999999999,14.2,mat="wall")  # stepped gable tier 1
    s.box(-5.91,-2.11,-35.92,-35.12,14.15,15.3,mat="wall")  # stepped gable tier 2
    s.box(-5.21,-2.81,-35.92,-35.12,15.249999999999998,16.4,mat="wall")  # stepped gable tier 3
    W((-6.61,-35.95),(-1.41,-35.95),[0.34,0.66],1.15,10.9,13.9,"arch")  # stage-5: paired round-arch
    s.band(R0[0],R0[1],R0[2],R0[3],9.78,10.1,mat="trim",off=0.09)  # cornice/belt course
    s.band(R0[0],R0[1],R0[2],R0[3],10.2,10.5,mat="trim",off=0.08)  # eave cornice
    # ---- Stage-5 fix round (judge largest discrepancy) ----
    # stage-5: segmental entry arcade, volute buttresses, stepped-gable trim,
    # tower gabled dormers full scale, dentilled cornice
    for _t in (0.22,0.5,0.78):
        p,q=face_seg(R1,"front"); W(p,q,[_t],1.55,0.45,4.9,"arch")
    s.steps(face_seg(R1,"front"),0.5,w=3.0,top=0.5,n=3)
    for _u in (-7.35,-0.67):
        s.prism([(_u-0.55,-35.9),(_u+0.55,-35.9),(_u+0.3,-34.9),(_u-0.3,-34.9)],0.4,7.6,mat="wall",cap="trim")
        s.box(_u-0.62,_u+0.62,-36.0,-35.75,7.6,8.25,mat="trim")
        s.cyl(_u,-35.85,0.42,8.25,9.15,mat="trim",seg=10)
    s.band(R1[0],R1[1],R1[2],R1[3],9.9,10.35,mat="trim",off=0.16)
    s.dormer(-1.35,-31.15,"S",13.9,w=1.7,h=1.9,depth=1.9)
    s.dormer(-4.15,-28.2,"W",13.9,w=1.7,h=1.9,depth=1.9)
    s.brackets(face_seg(R0,"front"),10.5,n=16)
    openings(R1,"left",3,1.6,4.6,1.05,"arch"); openings(R1,"left",3,6.0,9.4,1.05,"arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 10.366911888122559 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
