#!/usr/bin/env python3
"""Marsac Elementary School (85000815) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Three-story PWA Moderne elementary school 1935-36, rock-faced yellow brick, flat roof with low terracotta coping band, symmetrical principal facade in four bays each three windows wide separated by low-relief pilasters with torch-like capitals breaking roof line (crenelated), two-story entrance porticos between middle and outside bays with shallow parapets, clipped corners and patterned brick around narrow vertical window panels, tall brick chimney, long concrete stairway down hillside (Section 7 + photo: west facade, chimney at right).
MATCH: Candidate 0 accepted by name convergence: named 'Marsac Building', score 57.4, 7.6 m, margin 39.3, 781.2 m2 fits three-story school block.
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
REF="85000815"; NAME='Marsac Elementary School'; GERS="7822cfae-0ac4-42f3-a87d-164fbf0b64d9"
ANG=115.00; EAVE=11.5; TOTAL=17.5
WALL=[0.76, 0.62, 0.42, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.49481510,40.64439070)
FOOTPRINTS=[{'gersId': '7822cfae-0ac4-42f3-a87d-164fbf0b64d9', 'version': 2, 'outline': [[-111.4948278, 40.6441882], [-111.494617, 40.6442547], [-111.4948024, 40.6445931], [-111.4950132, 40.6445268], [-111.4948278, 40.6441882]], 'wkb_hex': '01030000000100000005000000b4893842abdf5bc00cbc49c274524440ecc20fcea7df5bc0ab6521f076524440de7eafd7aadf5bc017ddd50682524440a745d84baedf5bc0a1b2abda7f524440b4893842abdf5bc00cbc49c274524440'}]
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
    R0=(-20.70, 16.85, -10.43, 10.43)  # three-story school block, flat slab + parapet
    volume(*R0,11.5,11.9,"flat")
    openings(R0,"front",12,1.2,3.2,1.35,"rect",skip=())
    openings(R0,"back",12,1.2,3.2,1.35,"rect",skip=())
    openings(R0,"left",5,1.2,3.2,1.35,"rect",skip=())
    openings(R0,"right",5,1.2,3.2,1.35,"rect",skip=())
    openings(R0,"front",12,4.9,6.9,1.35,"rect",skip=())
    openings(R0,"back",12,4.9,6.9,1.35,"rect",skip=())
    openings(R0,"left",5,4.9,6.9,1.35,"rect",skip=())
    openings(R0,"right",5,4.9,6.9,1.35,"rect",skip=())
    openings(R0,"front",12,8.6,10.6,1.35,"rect",skip=())
    openings(R0,"back",12,8.6,10.6,1.35,"rect",skip=())
    openings(R0,"left",5,8.6,10.6,1.35,"rect",skip=())
    openings(R0,"right",5,8.6,10.6,1.35,"rect",skip=())
    s.box(-16.34,-15.66,-10.71,-10.41,0,12.05,mat="wall")  # pilaster
    s.box(-16.48,-15.52,-10.76,-10.36,11.65,12.05,mat="trim")  # pilaster capital
    s.box(-16.34,-15.66,10.41,10.71,0,12.05,mat="wall")  # pilaster
    s.box(-16.48,-15.52,10.36,10.76,11.65,12.05,mat="trim")  # pilaster capital
    s.box(-6.96,-6.28,-10.71,-10.41,0,12.05,mat="wall")  # pilaster
    s.box(-7.10,-6.14,-10.76,-10.36,11.65,12.05,mat="trim")  # pilaster capital
    s.box(-6.96,-6.28,10.41,10.71,0,12.05,mat="wall")  # pilaster
    s.box(-7.10,-6.14,10.36,10.76,11.65,12.05,mat="trim")  # pilaster capital
    s.box(2.43,3.11,-10.71,-10.41,0,12.05,mat="wall")  # pilaster
    s.box(2.29,3.25,-10.76,-10.36,11.65,12.05,mat="trim")  # pilaster capital
    s.box(2.43,3.11,10.41,10.71,0,12.05,mat="wall")  # pilaster
    s.box(2.29,3.25,10.36,10.76,11.65,12.05,mat="trim")  # pilaster capital
    s.box(11.82,12.50,-10.71,-10.41,0,12.05,mat="wall")  # pilaster
    s.box(11.68,12.64,-10.76,-10.36,11.65,12.05,mat="trim")  # pilaster capital
    s.box(11.82,12.50,10.41,10.71,0,12.05,mat="wall")  # pilaster
    s.box(11.68,12.64,10.36,10.76,11.65,12.05,mat="trim")  # pilaster capital
    s.walls(-13.01,-9.61,-11.93,-10.43,0.4,7.59)  # two-story entrance portico
    s.box(-13.19,-9.43,-12.11,-10.33,7.59,7.91,mat="roof")
    s.band(-13.01,-9.61,-11.93,-10.43,7.91,8.27,mat="wall",off=0.08)  # portico parapet
    W((-13.01,-11.93),(-9.61,-11.93),[0.5],0.85,3.6,6.84)  # narrow vertical panel
    W((-13.01,-11.93),(-9.61,-11.93),[0.5],1.5,0.15,3.0,"door")
    s.walls(5.76,9.16,-11.93,-10.43,0.4,7.59)  # two-story entrance portico
    s.box(5.58,9.34,-12.11,-10.33,7.59,7.91,mat="roof")
    s.band(5.76,9.16,-11.93,-10.43,7.91,8.27,mat="wall",off=0.08)  # portico parapet
    W((5.76,-11.93),(9.16,-11.93),[0.5],0.85,3.6,6.84)  # narrow vertical panel
    W((5.76,-11.93),(9.16,-11.93),[0.5],1.5,0.15,3.0,"door")
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.9,0.15,2.75,"door")
    p,q=face_seg(R0,"front"); W(p,q,[0.25],1.5,0.15,2.75,"door")
    p,q=face_seg(R0,"front"); W(p,q,[0.75],1.5,0.15,2.75,"door")
    s.chimney(14.56,7.93,2.0,17.5,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],11.05,11.5,mat="trim",off=0.08)  # eave cornice
    # stage-5: 4 bays x 3 windows, pilasters/porticos full scale, brick chimney
    s.seg((R0[0],R0[2]),(R0[1],R0[2]),0.40,11.50,mat="wall",off=0.015)  # re-face principal facade
    for _bay in range(4):
        _bx=R0[0]+_bay*9.3875
        for _k in range(3):
            _u=_bx+2.35+_k*2.35
            for _h0,_h1 in ((1.10,3.40),(4.80,7.10),(8.50,10.80)):
                W((R0[0],R0[2]),(R0[1],R0[2]),[(_u-R0[0])/(R0[1]-R0[0])],1.55,_h0,_h1)
    for _u in (-20.45,-11.31,-1.93,7.46,16.60):
        s.box(_u-0.55,_u+0.55,-11.02,-10.38,0,12.35,mat="wall")  # pilaster
        s.box(_u-0.78,_u+0.78,-11.10,-10.30,11.68,12.52,mat="trim")  # capital
        s.cyl(_u,-10.70,0.22,12.52,13.15,mat="trim",seg=8)  # torch finial
        s.box(_u-0.55,_u+0.55,10.38,11.02,0,12.35,mat="wall")
        s.box(_u-0.78,_u+0.78,10.30,11.10,11.68,12.52,mat="trim")
    for _cu in (-11.31,7.46):  # two-storey entrance porticos
        s.walls(_cu-2.10,_cu+2.10,-12.65,-10.43,0.40,8.20)
        s.box(_cu-2.32,_cu+2.32,-12.87,-10.25,8.20,8.55,mat="roof")  # flat slab
        s.band(_cu-2.10,_cu+2.10,-12.65,-10.43,8.55,8.95,mat="wall",off=0.10)  # parapet
        s.seg((_cu-2.10,-11.95),(_cu-1.45,-12.65),0.40,8.20,mat="wall",off=0.02)  # clipped corner
        s.seg((_cu+1.45,-12.65),(_cu+2.10,-11.95),0.40,8.20,mat="wall",off=0.02)
        W((_cu-2.10,-12.65),(_cu+2.10,-12.65),[0.5],1.10,3.80,7.65)  # vertical panel
        W((_cu-2.10,-12.65),(_cu+2.10,-12.65),[0.5],1.85,0.15,3.15,"door")
        for _dx in (-1.55,1.55):
            s.box(_cu+_dx-0.20,_cu+_dx+0.20,-12.82,-12.58,0.40,8.20,mat="trim")
        s.steps(((_cu-2.10,-12.65),(_cu+2.10,-12.65)),0.5,w=3.2,top=0.9,n=5)
    s.box(13.55,15.45,6.75,8.85,0,17.50,mat="wall")  # tall brick chimney, seated
    s.box(13.35,15.65,6.55,9.05,17.15,17.72,mat="trim")
    s.band(R0[0],R0[1],R0[2],R0[3],11.50,11.98,mat="trim",off=0.18)  # terracotta coping
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 12.8397216796875 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
