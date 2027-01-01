#!/usr/bin/env python3
"""Williams, Reese, House (84002420) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Frame two-story box house (pyramid variant) 1898, truncated hip roof, dormers on east and south sides with fishscale shingles, large stone/frame root cellar at southwest corner, symmetrical facade door centred between two broad single-pane transom windows with two 1-over-1 windows centred above, hip-roof porch on lathe-turned columns spanning facade with small gable projecting from porch roof centre (Section 7 + photo: white siding).
MATCH: Candidate 0 accepted but identity held: score 36.0, 4.0 m, margin only 2.5 over candidate 1; 140.1 m2 fits two-story box + root cellar.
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
REF="84002420"; NAME='Williams, Reese, House'; GERS="50db2e61-6b22-48fc-a7a0-973a235d4395"
ANG=15.00; EAVE=6.6; TOTAL=9.95
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.49657462,40.64314458)
FOOTPRINTS=[{'gersId': '50db2e61-6b22-48fc-a7a0-973a235d4395', 'version': 2, 'outline': [[-111.4964651, 40.6431393], [-111.4965188, 40.643232], [-111.4966288, 40.6431953], [-111.4966148, 40.6431711], [-111.4966297, 40.6431661], [-111.4966075, 40.6431278], [-111.4966192, 40.6431239], [-111.4965923, 40.6430776], [-111.4965303, 40.6430983], [-111.4965397, 40.6431144], [-111.4964651, 40.6431393]], 'wkb_hex': '0103000000010000000b000000be068e15c6df5bc0dc227a635252444059f6c9f6c6df5bc0cede196d555244401c9029c4c8df5bc070383d39545244406a2d7189c8df5bc0be1d3c6e535244403aeeefc7c8df5bc0acb24a4453524440b1dcd26ac8df5bc0001302035252444034a4e59bc8df5bc053e34ae25152444082fc112bc8df5bc02465e65d5052444047fe0527c7df5bc07d4e8b0b515244409a2a734ec7df5bc018cb999251524440be068e15c6df5bc0dc227a6352524440'}]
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
    R0=(-1.15, 8.78, -1.82, 8.11)  # two-story box, truncated hip/pyramid roof
    volume(*R0,6.6,9.4,"hip")
    porch(R0,"front",(0.04, 0.96),2.0,3.6,1,5,rail=True,gable=False,flat=False,screened=False)
    s.roof_gable(2.67,4.97,-3.87,-1.67,3.5500000000000003,4.65,axis="v",over=0.15)  # porch pediment/gablet
    openings(R0,"front",2,1.15,3.45,1.55,"rect",skip=())
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.05,0.45,3.0500000000000003,"door")
    openings(R0,"front",2,4.4,6.25,1.1,"rect",skip=())
    openings(R0,"left",3,1.15,3.45,1.05,"rect",skip=())
    openings(R0,"left",3,4.4,6.25,1.05,"rect",skip=())
    openings(R0,"right",3,1.15,3.45,1.05,"rect",skip=(0,))
    p,q=face_seg(R0,"right"); W(p,q,[0.16],0.95,0.45,3.0500000000000003,"door")
    openings(R0,"right",3,4.4,6.25,1.05,"rect",skip=())
    openings(R0,"back",3,1.15,3.45,1.05,"rect",skip=())
    openings(R0,"back",3,4.4,6.25,1.05,"rect",skip=())
    s.walls(2.97,4.67,-1.27,-0.07,6.199999999999999,7.75)  # dormer
    s.roof_gable(2.97,4.67,-1.27,-0.07,7.75,8.549999999999999,axis="v",over=0.18)
    W((2.97,-1.27),(4.67,-1.27),[0.5],0.85,6.5,7.55)
    s.walls(7.03,8.23,2.30,4.00,6.199999999999999,7.75)  # dormer
    s.roof_gable(7.03,8.23,2.30,4.00,7.75,8.549999999999999,axis="u",over=0.18)
    W((8.23,4.00),(8.23,2.30),[0.5],0.85,6.5,7.55)
    s.chimney(6.30,4.14,2.0,9.950000000000001,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],3.78,4.02,mat="trim",off=0.08)  # eave cornice
    s.band(R0[0],R0[1],R0[2],R0[3],6.279999999999999,6.6,mat="trim",off=0.08)  # eave cornice
    # stage-5: root cellar + fishscale dormer fronts + transoms
    s.box(-2.75,-0.85,-3.35,-1.65,0,1.55,mat="roof")  # stone root-cellar base
    s.walls(-2.60,-1.00,-3.20,-1.80,1.55,2.85)  # frame upper
    s.roof_gable(-2.60,-1.00,-3.20,-1.80,2.85,3.65,axis="v",over=0.22)
    W((-2.60,-3.20),(-1.00,-3.20),[0.5],0.92,0.15,2.35,"door")
    s.seg((2.97,-1.27),(4.67,-1.27),6.20,7.75,mat="roof",off=0.02)  # fishscale dormer
    W((2.97,-1.27),(4.67,-1.27),[0.5],0.88,6.50,7.55)
    s.seg((8.23,4.00),(8.23,2.30),6.20,7.75,mat="roof",off=0.02)
    W((8.23,4.00),(8.23,2.30),[0.5],0.88,6.50,7.55)
    for _u in (1.33,6.30):
        s.box(_u-0.85,_u+0.85,-2.02,-1.78,3.48,3.78,mat="trim")  # transom bands
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 5.885453701019287 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
