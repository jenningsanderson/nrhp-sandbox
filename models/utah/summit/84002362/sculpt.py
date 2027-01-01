#!/usr/bin/env python3
"""Sutton, Ephraim D. and William D., House (84002362) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Two-story frame mansion, originally T/L cottage c.1890 expanded 1900-1907, combination gable+gambrel roofs: central gable section with gambrel sections projecting from sides, gable-roof bay centred on facade with enclosed second-story porch lined with windows over open first-floor porch on lathe-turned piers with brackets/straight-post balustrade, door+broad single-pane transom window from porch, paired windows with ornate pedimental head under south gambrel, broad three-part bay with low hip roof under north gambrel (Section 7 + photo: dark siding, white trim).
MATCH: Candidate 0 accepted: score 35.2, 4.8 m, margin 9.6, 203.6 m2 fits expanded mansion form.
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
REF="84002362"; NAME='Sutton, Ephraim D. and William D., House'; GERS="b5502cbb-a613-4909-a791-dad46b6dbd5f"
ANG=35.00; EAVE=6.6; TOTAL=10.35
WALL=[0.3, 0.34, 0.36, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.49993430,40.64634387)
FOOTPRINTS=[{'gersId': 'b5502cbb-a613-4909-a791-dad46b6dbd5f', 'version': 2, 'outline': [[-111.4999924, 40.6464295], [-111.5000668, 40.6464056], [-111.5000036, 40.6462924], [-111.4999821, 40.6462993], [-111.4999474, 40.646239], [-111.4998841, 40.64626], [-111.4998961, 40.6462809], [-111.4998113, 40.646309], [-111.4998435, 40.6463651], [-111.4998807, 40.6463528], [-111.4998958, 40.6463792], [-111.4999276, 40.6463687], [-111.4999124, 40.6463423], [-111.4999388, 40.6463335], [-111.4999569, 40.6463659], [-111.4999437, 40.6463701], [-111.4999605, 40.6464003], [-111.4999737, 40.6463961], [-111.4999924, 40.6464295]], 'wkb_hex': '01030000000100000013000000e88f1fe0ffdf5bc0b7d5ac33be5244402ff42d1801e05bc0c3f92f6bbd5244407778190f00e05bc0a1d398b5b95244407705ecb4ffdf5bc0bf767aefb9524440182e6123ffdf5bc02b33a5f5b75244409652e119fedf5bc0425bcea5b85244407839364cfedf5bc0c5c32055b9524440f6ea88e8fcdf5bc0240ed940ba5244409067976ffddf5bc04ce37217bc524440b4999e0bfedf5bc0cad644b0bb524440191af44afedf5bc04668ba8dbc5244408a1755d0fedf5bc03ad4a535bc5244405a379490fedf5bc0be423058bb52444018004ffffedf5bc094675e0ebb52444036ba394bffdf5bc0f3df281ebc524440d755dc13ffdf5bc05e4e6441bc524440ad32535affdf5bc0f34fba3ebd5244400c97b091ffdf5bc087e17e1bbd524440e88f1fe0ffdf5bc0b7d5ac33be524440'}]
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
    R0=(-2.47, 3.15, -2.77, 8.57)  # central gable section
    volume(*R0,6.6,9.8,"gable_v")
    R1=(-6.95, -2.25, -1.91, 7.71)  # south gambrel section
    volume(*R1,6.1,8.700000000000001,"gambrel_u")
    R2=(2.93, 7.63, -1.91, 7.71)  # north gambrel section
    volume(*R2,6.1,8.700000000000001,"gambrel_u")
    porch(R0,"front",(0.06, 0.94),2.0,3.6,1,4,rail=True,gable=False,flat=False,screened=False)
    s.walls(-2.20,2.88,-4.93,-2.72,3.65,6.9)  # enclosed second-story porch, open porch below
    s.roof_gable(-2.20,2.88,-4.93,-2.72,6.9,8.15,axis="v",over=0.2)
    W((-2.20,-4.93),(2.88,-4.93),[0.2,0.5,0.8],1.2,4.15,6.55)
    W((-2.20,-2.72),(-2.20,-4.93),[0.5],1.0,4.15,6.55)
    W((2.88,-4.93),(2.88,-2.72),[0.5],1.0,4.15,6.55)
    openings(R0,"front",2,1.15,3.4,1.5,"rect",skip=(0,))
    p,q=face_seg(R0,"front"); W(p,q,[0.28],1.05,0.45,3.0500000000000003,"door")
    openings(R1,"front",2,1.15,3.4,1.1,"rect",skip=())
    openings(R1,"front",2,4.35,6.0,1.05,"rect",skip=())
    openings(R1,"left",2,1.15,3.4,1.0,"rect",skip=())
    openings(R1,"left",2,4.35,6.0,1.0,"rect",skip=())
    bay(R2,"front",0.5,3.4,1.15,3.9)
    openings(R2,"front",2,4.35,6.0,1.05,"rect",skip=())
    openings(R2,"right",2,1.15,3.4,1.0,"rect",skip=())
    openings(R2,"right",2,4.35,6.0,1.0,"rect",skip=())
    openings(R0,"back",3,1.15,3.4,1.05,"rect",skip=())
    openings(R0,"back",3,4.35,6.0,1.05,"rect",skip=())
    s.chimney(0.34,4.26,2.0,10.350000000000001,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],6.279999999999999,6.6,mat="trim",off=0.08)  # eave cornice
    # stage-5: gambrel knee break-bands, pediment heads, bay hip cap
    for _r in (R1,R2):
        for _v in (-0.20,5.72):
            s.box(_r[0]-0.05,_r[1]+0.05,_v,_v+0.28,7.52,7.82,mat="trim")
        s.band(_r[0],_r[1],_r[2],_r[3],5.95,6.18,mat="trim",off=0.09)
    for _u in (-5.75,-3.45):
        s.box(_u-0.75,_u+0.75,-2.10,-1.86,6.02,6.30,mat="trim")  # pedimental heads
    s.pyramid(5.28,-2.48,1.95,0.85,3.90,4.75)  # low hip over north bay
    W((-2.20,-4.93),(2.88,-4.93),[0.05,0.35,0.65,0.95],0.55,4.15,6.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 6.680931091308594 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
