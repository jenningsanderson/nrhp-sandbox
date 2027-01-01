#!/usr/bin/env python3
"""Walker, Samuel D., House (84002368) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Two-story frame hall-and-parlor house c.1895, second story added c.1905 to one-story house (siding groove change at juncture), gable roof, door slightly off-centre between two first-floor windows, porch on lathe-turned piers spanning facade, identical 1-over-1 windows both stories, one-car garage added to north side, shutters added to facade (Section 7 + photo: light siding, cinder-block garage in front).
MATCH: Candidate 0 explicitly rejected: point-in footprint named 'Peter Clark House' is claimed by Clark 84002247 in SU-2 (1135 Park). Reassigned to candidate 1 (252.9 m2 merged trace, 3.5 m, score 36.5) south of the Clark trace by nearest/address-order convergence; identity held, trace oversize (house+garage+additions merged), documented house modelled within it.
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
REF="84002368"; NAME='Walker, Samuel D., House'; GERS="6441b023-9ff9-4fdc-aafe-d7ca1887607a"
ANG=0.00; EAVE=6.4; TOTAL=9.45
WALL=[0.74, 0.7, 0.62, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.50187154,40.65027844)
FOOTPRINTS=[{'gersId': '6441b023-9ff9-4fdc-aafe-d7ca1887607a', 'version': 1, 'outline': [[-111.5019703, 40.6503364], [-111.5020326, 40.6503056], [-111.5020011, 40.6502689], [-111.5019946, 40.6502721], [-111.5019852, 40.6502768], [-111.5019784, 40.6502688], [-111.5019878, 40.6502642], [-111.5019621, 40.6502343], [-111.5019206, 40.6502548], [-111.5018809, 40.6502087], [-111.5018479, 40.6502249], [-111.5018707, 40.6502514], [-111.5018386, 40.6502673], [-111.5017836, 40.6502033], [-111.5017017, 40.6502438], [-111.5017091, 40.6502524], [-111.5016693, 40.6502721], [-111.5017238, 40.6503356], [-111.5018152, 40.6502904], [-111.5018283, 40.6503057], [-111.50181, 40.6503148], [-111.5018276, 40.6503353], [-111.501846, 40.6503263], [-111.5018609, 40.6503436], [-111.5019421, 40.6503035], [-111.5019703, 40.6503364]], 'wkb_hex': '0103000000010000001a0000000d84094820e05bc0feb220393e534440a8a1574d21e05bc0ed33c2363d53444096c338c920e05bc08e8de5023c5344403171f5ad20e05bc02980bd1d3c534440dd44888620e05bc07cac2a453c53444019d3026a20e05bc0f9cd0e023c5344406cff6f9120e05bc03b6178db3b53444037d5a42520e05bc0659ea6e03a534440148c94771fe05bc094089e8c3b5344402cff10d11ee05bc08f09e7093a5344403e84a7461ee05bc0be45cc913a53444085d448a61ee05bc0d09618703b534440b5b7a51f1ee05bc0419479f53b534440d3eaf5381de05bc02aa09adc395344403f7672e11be05bc0a0b657303b534440c2267c001ce05bc0a0127c783b534440103a8d591be05bc02980bd1d3c534440fd27243e1ce05bc057b66a323e534440af2880bd1de05bc08e7340b73c534440442d72f41de05bc081f398373d53444092b3b0a71de05bc0690def833d534440bb8e82f11de05bc09977e62f3e5344403868af3e1ee05bc0461d67e43d53444008292e7d1ee05bc0da9486753e53444013ffc1d11fe05bc0b77c24253d5344400d84094820e05bc0feb220393e534440'}]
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
    R0=(-8.49, 0.80, -1.65, 7.20)  # two-story hall-and-parlor block
    volume(*R0,6.4,8.9,"gable_u")
    R1=(0.80, 4.69, -1.22, 4.39)  # one-car garage, north side
    volume(*R1,2.9,3.15,"flat")
    porch(R0,"front",(0.04, 0.96),1.9,3.55,1,5,rail=True,gable=False,flat=False,screened=False)
    openings(R0,"front",2,1.15,3.4,1.1,"rect",skip=())
    p,q=face_seg(R0,"front"); W(p,q,[0.54],1.05,0.45,3.0500000000000003,"door")
    openings(R0,"front",3,4.35,6.05,1.05,"rect",skip=())
    openings(R0,"left",2,1.15,3.4,1.0,"rect",skip=())
    openings(R0,"left",2,4.35,6.05,1.0,"rect",skip=())
    openings(R0,"right",2,1.15,3.4,1.0,"rect",skip=())
    openings(R0,"right",2,4.35,6.05,1.0,"rect",skip=())
    openings(R0,"back",3,1.15,3.4,1.0,"rect",skip=())
    openings(R0,"back",3,4.35,6.05,1.0,"rect",skip=())
    p,q=face_seg(R1,"front"); W(p,q,[0.5],2.6,0.15,2.55)  # garage door
    s.chimney(-1.52,2.77,2.0,9.450000000000001,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],3.72,3.95,mat="trim",off=0.08)  # eave cornice
    s.band(R0[0],R0[1],R0[2],R0[3],6.08,6.4,mat="trim",off=0.08)  # eave cornice
    # stage-5: one-car garage face/roof at scale + shutters + groove band
    s.seg((0.80,-1.22),(4.69,-1.22),0.40,2.92,mat="wall",off=0.02)
    W((0.80,-1.22),(4.69,-1.22),[0.5],2.20,0.15,2.32)  # garage door
    for _u in (2.02,2.75,3.48):
        s.box(_u-0.05,_u+0.05,-1.42,-1.30,0.15,2.32,mat="trim")
    s.box(1.55,3.95,-1.44,-1.30,1.18,1.32,mat="trim")
    s.roof_gable(0.80,4.69,-1.22,4.39,2.90,3.95,axis="v",over=0.30)
    for _u in (-7.05,-5.30,-2.40,-0.65):
        s.box(_u-0.16,_u+0.16,-1.80,-1.60,1.15,3.40,mat="trim")  # shutters
    s.band(R0[0],R0[1],R0[2],R0[3],3.48,3.72,mat="trim",off=0.09)  # groove juncture
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height None m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
