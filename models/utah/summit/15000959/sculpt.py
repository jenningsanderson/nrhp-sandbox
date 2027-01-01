#!/usr/bin/env python3
"""Park City High School (15000959) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Collegiate Gothic T-plan, 3 stories, brick with terra-cotta coping/accents, flat classroom-bar roof, pilaster bays, two projecting Gothic entrance porticos on the east facade with arched multi-pane windows, paired/grouped sash, two short brick chimneys (Section 7 + photos).
MATCH: Candidate 0 accepted: score 90.0, point-in-footprint, 1551.4 m2. Historic T-plan modelled within the trace; 1993 rear addition not modelled as historic fabric.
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
REF="15000959"; NAME='Park City High School'; GERS="c3032b6b-406d-4b7c-b7df-0dab8123956c"
ANG=145.00; EAVE=11.5; TOTAL=13.0
WALL=[0.55, 0.29, 0.21, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.50317501,40.65064722)
FOOTPRINTS=[{'gersId': 'c3032b6b-406d-4b7c-b7df-0dab8123956c', 'version': 3, 'outline': [[-111.5030666, 40.6508446], [-111.5031356, 40.6509184], [-111.5033176, 40.6508203], [-111.5032349, 40.6507319], [-111.5033497, 40.6506701], [-111.5033986, 40.6507223], [-111.5035149, 40.6506597], [-111.5032626, 40.6503898], [-111.5031312, 40.6504606], [-111.5031928, 40.6505265], [-111.5031013, 40.6505757], [-111.5030178, 40.6504865], [-111.5028274, 40.650589], [-111.5028992, 40.6506657], [-111.5030666, 40.6508446]], 'wkb_hex': '0103000000010000000f0000006fad403e32e05bc09ce337e04e53444003dda85f33e05bc0ad2e4c4b5153444014e0055b36e05bc0550960144e5344402c6d270035e05bc0627bd22e4b534440e4fca8e136e05bc016fe6728495344408af6c2ae37e05bc092a34ade4a5344401e238f9639e05bc09f292ad1485344403213567435e05bc0745314f93f5344403966344d33e05bc0142bfe4a425344404ae5924f34e05bc03657cd7344534440ce84cbcf32e05bc041898510465344409313927131e05bc0a8fe41244353444018a2f9522ee05bc09411178046534440d04b20802fe05bc081107f03495344406fad403e32e05bc09ce337e04e534440'}]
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
    R0=(-24.62, 21.18, -22.14, 1.62)  # documented volume 1: flat, eave 11.5 ridge 11.85
    volume(*R0,11.5,11.85,"flat")
    R1=(-11.09, 7.65, 1.62, 25.39)  # documented volume 2: gable_v, eave 10.5 ridge 13.0
    volume(*R1,11.5,11.85,"flat")  # stage-5: flat roof everywhere, no gable stem
    openings(R0,"front",9,1.4,4.2,1.5,"rect",skip=())
    openings(R0,"front",9,5.4,8.2,1.5,"rect",skip=())
    openings(R0,"front",9,9.0,11.0,1.5,"rect",skip=())
    openings(R0,"left",4,1.4,4.2,1.4,"rect",skip=())
    openings(R0,"left",4,5.4,8.2,1.4,"rect",skip=())
    openings(R0,"right",4,1.4,4.2,1.4,"rect",skip=())
    openings(R0,"right",4,5.4,8.2,1.4,"rect",skip=())
    openings(R1,"back",5,2.0,5.0,1.5,"arch",skip=())
    openings(R1,"back",5,6.4,9.4,1.5,"arch",skip=())
    s.chimney(-9.05,-9.78,11.0,14.1,w=1.25,mat="wall")  # seated chimney
    s.chimney(5.61,-9.78,11.0,14.1,w=1.25,mat="wall")  # seated chimney
    s.walls(-17.14,-12.14,-24.74,-21.84,0.4,13.05)  # stage-5: Gothic portico full scale
    s.band(-17.14,-12.14,-24.74,-21.84,12.55,13.05,mat="trim",off=0.14)
    W((-17.14,-24.82),(-12.14,-24.82),[0.5],2.3,0.45,4.6,"arch")
    W((-17.14,-24.82),(-12.14,-24.82),[0.3,0.7],1.35,5.4,11.6,"arch")
    s.steps(((-17.24,-24.92),(-12.04,-24.92)),0.5,w=3.2,top=0.5,n=3)
    s.walls(8.51,13.51,-24.74,-21.84,0.4,13.05)  # stage-5: Gothic portico full scale
    s.band(8.51,13.51,-24.74,-21.84,12.55,13.05,mat="trim",off=0.14)
    W((8.51,-24.82),(13.51,-24.82),[0.5],2.3,0.45,4.6,"arch")
    W((8.51,-24.82),(13.51,-24.82),[0.3,0.7],1.35,5.4,11.6,"arch")
    s.steps(((8.41,-24.92),(13.61,-24.92)),0.5,w=3.2,top=0.5,n=3)
    s.band(R0[0],R0[1],R0[2],R0[3],10.879999999999999,11.2,mat="trim",off=0.09)  # cornice/belt course
    s.band(R0[0],R0[1],R0[2],R0[3],11.2,11.5,mat="trim",off=0.08)  # eave cornice
    # ---- Stage-5 fix round (judge largest discrepancy) ----
    # stage-5: pilaster bays + terra-cotta coping on flat parapet, paired sash
    for _i in range(10):
        _u=R0[0]+(R0[1]-R0[0])*_i/9
        s.box(_u-0.28,_u+0.28,R0[2]-0.22,R0[2]+0.05,0.5,11.5,mat="trim")
    s.band(R0[0],R0[1],R0[2],R0[3],11.78,12.12,mat="trim",off=0.16)
    s.band(R1[0],R1[1],R1[2],R1[3],11.78,12.12,mat="trim",off=0.16)
    openings(R1,"left",5,1.4,4.2,1.4); openings(R1,"left",5,5.4,8.2,1.4)
    openings(R1,"right",5,1.4,4.2,1.4); openings(R1,"right",5,5.4,8.2,1.4)
    openings(R0,"back",9,5.4,8.2,1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 10.046917915344238 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
