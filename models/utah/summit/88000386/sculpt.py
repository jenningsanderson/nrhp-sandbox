#!/usr/bin/env python3
"""Rogers, John H. and Margaretta, House (88000386) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: 2.5-story stone-and-frame house in three sections: original c.1881 T-cottage frame section (gable roof, drop siding, two double-hung windows in crosswing, door flanked by window in stemwing) raised over above-ground stone basement added 1887 (centre door flanked by pair + single double-hung windows), pyramid-roofed two-story rear section added c.1892 with standing-seam metal roof, gable dormer centred over front door, full-width two-story wrap-around front porch added early 1940s, large brick/stone chimney on north side (Section 7 + photo: stone lower level, frame upper, trees).
MATCH: Candidate 0 accepted: score 90.0, point-in-footprint, 145.6 m2, margin 56.2; three-section house fits trace.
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
REF="88000386"; NAME='Rogers, John H. and Margaretta, House'; GERS="4e5bd88f-e543-4dc7-a2ee-0e18803ff7f8"
ANG=115.00; EAVE=7.2; TOTAL=10.6
WALL=[0.84, 0.80, 0.72, 1]; ROOF=[0.42, 0.48, 0.54, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.49692663,40.64371188)
FOOTPRINTS=[{'gersId': '4e5bd88f-e543-4dc7-a2ee-0e18803ff7f8', 'version': 2, 'outline': [[-111.4967904, 40.6437141], [-111.496839, 40.6437919], [-111.4969765, 40.6437425], [-111.4969685, 40.6437297], [-111.4970053, 40.6437165], [-111.4969709, 40.6436613], [-111.4969343, 40.6436745], [-111.4969281, 40.6436645], [-111.4967904, 40.6437141]], 'wkb_hex': '01030000000100000009000000df3df669cbdf5bc0aebc3f39655244402618ce35ccdf5bc000f7e1c5675244405b988576cedf5bc0cc457c276652444019a9f754cedf5bc0617b1cbc65524440135c51efcedf5bc0a2b2614d6552444013a4085fcedf5bc0b599547e63524440afb085c5cddf5bc074620fed63524440a97d84abcddf5bc0508c2c9963524440df3df669cbdf5bc0aebc3f3965524440'}]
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
    R0=(-4.69, 4.89, -8.71, 2.70)  # above-ground stone basement level
    volume(*R0,3.1,3.1,"flat")
    R1=(-4.69, -0.45, -8.71, -1.95)  # frame T-cottage crosswing (upper)
    volume(*R1,7.2,9.8,"gable_v")
    R2=(-0.45, 4.89, -7.06, -2.32)  # frame stemwing (upper)
    volume(*R2,7.0,9.450000000000001,"gable_u")
    R3=(-3.78, 3.98, -2.50, 2.70)  # pyramid-roofed rear section
    volume(*R3,7.7,10.600000000000001,"pyramid")
    openings(R0,"front",3,0.85,2.75,1.1,"rect",skip=(1,))
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.05,0.45,3.0500000000000003,"door")
    openings(R0,"left",3,0.85,2.75,1.0,"rect",skip=())
    openings(R0,"right",3,0.85,2.75,1.0,"rect",skip=())
    openings(R0,"back",3,0.85,2.75,1.0,"rect",skip=())
    openings(R1,"front",2,4.25,6.55,1.1,"rect",skip=())
    openings(R1,"left",2,4.25,6.55,1.0,"rect",skip=())
    openings(R2,"front",1,4.25,6.55,1.5,"rect",skip=())
    p,q=face_seg(R2,"front"); W(p,q,[0.3],1.05,3.55,6.15,"door")
    openings(R2,"right",2,4.25,6.55,1.0,"rect",skip=())
    openings(R3,"back",3,4.25,6.7,1.05,"rect",skip=())
    openings(R3,"left",2,4.25,6.7,1.0,"rect",skip=())
    openings(R3,"right",2,4.25,6.7,1.0,"rect",skip=())
    porch(R1,"front",(0.02, 0.98),2.0,3.45,2,4,rail=True,gable=False,flat=False,screened=False)
    porch(R2,"front",(0.02, 0.98),2.0,3.45,2,4,rail=True,gable=False,flat=False,screened=False)
    s.walls(0.30,2.00,-6.51,-5.31,6.6,8.15)  # dormer
    s.roof_gable(0.30,2.00,-6.51,-5.31,8.15,8.95,axis="v",over=0.18)
    W((0.30,-6.51),(2.00,-6.51),[0.5],0.85,6.9,7.95)
    s.chimney(4.25,-2.43,2.0,10.6,w=0.78,mat="wall")  # seated chimney
    s.band(R1[0],R1[1],R1[2],R1[3],6.88,7.2,mat="trim",off=0.08)  # eave cornice
    # stage-5: stone/frame/metal distinction + unified wrap porch
    for _p,_q in (((R0[0],R0[2]),(R0[1],R0[2])),((R0[1],R0[3]),(R0[0],R0[3])),
                  ((R0[1],R0[2]),(R0[1],R0[3])),((R0[0],R0[3]),(R0[0],R0[2]))):
        s.seg(_p,_q,0.05,3.10,mat="roof",off=0.015)  # stone basement
    openings(R0,"front",3,0.85,2.75,1.10,"rect",skip=(1,))
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.05,0.45,3.05,"door")
    openings(R0,"left",3,0.85,2.75,1.0,"rect"); openings(R0,"right",3,0.85,2.75,1.0,"rect")
    s.box(-4.90,5.10,-10.85,-7.00,6.32,6.60,mat="roof")  # unified porch roof slab
    for _u in (-4.55,-2.70,-0.85,1.00,2.85,4.70):
        s.column(_u,-10.62,0.45,6.35,r=0.14)
    s.rail(((-4.55,-10.62),(4.70,-10.62)),0.50,1.42,n=27)
    s.rail(((-4.55,-10.62),(4.70,-10.62)),3.60,4.52,n=27)
    s.band(R2[0],R2[1],R2[2],R2[3],6.72,7.0,mat="trim",off=0.09)
    s.band(R3[0],R3[1],R3[2],R3[3],7.38,7.70,mat="trim",off=0.09)  # pyramid eave
    s.cyl(0.10,0.10,0.09,10.45,11.35,mat="trim",seg=6)  # pyramid finial
    s.box(-0.62,-0.28,-7.20,-1.80,6.85,7.12,mat="trim")  # valley band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 7.291585445404053 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
