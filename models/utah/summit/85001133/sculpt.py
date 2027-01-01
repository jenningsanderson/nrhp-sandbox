#!/usr/bin/env python3
"""Hewlett, Verner O., Ranch House (85001133) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: 1.5-story log ranch house 1929-30, concrete foundation, hip roof over main block with gable dormers on north+south slopes, large gable-roof crosswing on east elevation with large multi-pane picture window (added c.1930), smaller gable crosswing projecting south from southeast corner, front entrance on south facade, cobblestone chimney on south roof slope, horizontal flattened logs with ends extending 8-12 in beyond corners; contributing guest house to south not modelled (Section 7 + photo: log walls, snow hip roof, stone chimney).
MATCH: Candidate 0 accepted by nearest convergence but identity held: score 17.4, 22.6 m (within 25 m), but 69.1 m2 trace is small for main house + crosswings and larger traces 53-105 m south may be guest house/outbuildings of the ranch complex; documented main house modelled at scale centred on candidate 0, guest house flagged not modelled.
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
REF="85001133"; NAME='Hewlett, Verner O., Ranch House'; GERS="06a5022c-242e-400b-b690-515ca00f5852"
ANG=140.00; EAVE=4.2; TOTAL=7.9
WALL=[0.42, 0.34, 0.26, 1]; ROOF=[0.38, 0.3, 0.26, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.16412015,40.55415440)
FOOTPRINTS=[{'gersId': '06a5022c-242e-400b-b690-515ca00f5852', 'version': 4, 'outline': [[-111.1641923, 40.5541292], [-111.1641405, 40.5540961], [-111.164048, 40.5541796], [-111.1640998, 40.5542127], [-111.1641923, 40.5541292]], 'wkb_hex': '0103000000010000000500000052b06b2082ca5bc01be1a3b4ed464440bedc274781ca5bc0ab2bfa9eec46444059be2ec37fca5bc0200e6d5bef464440ee91729c80ca5bc091c31671f046444052b06b2082ca5bc01be1a3b4ed464440'}]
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
    R0=(-5.86, 2.75, -3.68, 4.11)  # log main block, hip roof
    volume(*R0,4.2,7.0,"hip")
    R1=(1.76, 5.86, -2.37, 2.55)  # large east gable crosswing, picture window
    volume(*R1,3.9,6.2,"gable_u")
    R2=(-0.21, 2.58, -6.06, -3.51)  # smaller south gable crosswing
    volume(*R2,3.6,5.6,"gable_v")
    openings(R1,"right",1,1.15,3.35,2.7,"rect",skip=())
    openings(R1,"front",1,1.15,3.2,1.05,"rect",skip=())
    openings(R1,"back",1,1.15,3.2,1.05,"rect",skip=())
    openings(R2,"front",1,1.1,3.1,1.2,"rect",skip=())
    openings(R0,"front",2,1.15,3.5,1.15,"rect",skip=(1,))
    p,q=face_seg(R0,"front"); W(p,q,[0.3],1.05,0.45,3.0500000000000003,"door")
    openings(R0,"left",2,1.15,3.5,1.05,"rect",skip=())
    openings(R0,"back",3,1.15,3.5,1.05,"rect",skip=())
    s.walls(-3.70,-2.00,-3.13,-1.93,3.8000000000000003,5.35)  # dormer
    s.roof_gable(-3.70,-2.00,-3.13,-1.93,5.35,6.15,axis="v",over=0.18)
    W((-3.70,-3.13),(-2.00,-3.13),[0.5],0.85,4.1000000000000005,5.15)
    s.walls(-2.41,-0.71,2.36,3.56,3.8000000000000003,5.35)  # dormer
    s.roof_gable(-2.41,-0.71,2.36,3.56,5.35,6.15,axis="v",over=0.18)
    W((-2.41,2.36),(-0.71,2.36),[0.5],0.85,4.1000000000000005,5.15)
    s.chimney(0.16,-2.69,2.0,7.9,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],3.9000000000000004,4.2,mat="trim",off=0.08)  # eave cornice
    # stage-5: log courses/ends, solid dormers, stone chimney
    for _p,_q in (((R0[0],R0[2]),(R0[1],R0[2])),((R0[1],R0[3]),(R0[0],R0[3])),
                  ((R0[0],R0[3]),(R0[0],R0[2]))):
        for _i in range(8):
            s.seg(_p,_q,0.65+_i*0.45,0.78+_i*0.45,mat="roof",off=0.02)  # log courses
    for _cu,_cv in ((-5.86,-3.68),(-5.86,4.11),(2.75,4.11)):
        for _i in range(8):
            _h=0.55+_i*0.45
            if _i%2: s.box(_cu-0.42,_cu+0.42,_cv-0.16,_cv+0.16,_h,_h+0.30,mat="wall")
            else: s.box(_cu-0.16,_cu+0.16,_cv-0.42,_cv+0.42,_h,_h+0.30,mat="wall")
    s.walls(-3.95,-1.75,-3.68,-1.85,3.70,5.55)  # solid south dormer
    s.roof_gable(-3.95,-1.75,-3.68,-1.85,5.55,6.45,axis="v",over=0.20)
    W((-3.95,-3.68),(-1.75,-3.68),[0.5],1.05,4.05,5.35)
    s.walls(-2.65,-0.45,2.28,4.11,3.70,5.55)  # solid north dormer
    s.roof_gable(-2.65,-0.45,2.28,4.11,5.55,6.45,axis="v",over=0.20)
    W((-2.65,4.11),(-0.45,4.11),[0.5],1.05,4.05,5.35)
    s.box(-0.48,0.82,-3.32,-2.02,0,7.90,mat="roof")  # cobblestone chimney
    for _i in range(6):
        s.box(-0.56,0.90,-3.40,-1.94,1.05+_i*1.10,1.28+_i*1.10,mat="trim")
    for _v in (-1.55,-0.75,0.05,0.85,1.65):
        s.box(5.78,5.98,_v-0.06,_v+0.06,1.15,3.35,mat="trim")  # picture mullions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 2.8919320106506348 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
