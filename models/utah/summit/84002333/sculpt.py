#!/usr/bin/env python3
"""Meadowcroft, Charles, House (84002333) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: 1-story frame T/L cottage c.1889, gable roofs, stem-wing roof sloping to rear (saltbox-like), porch spanning east side of stem-wing wrapping north side, simple square piers with jigsaw brackets, two windows in cross-wing gable end (+ later square window above), two doors off porch (north cross-wing, east stem-wing flanked by window, original screen door), 2-over-2 windows, shed extension rear of stem-wing (Section 7 + photo: weathered siding).
MATCH: Candidate 0 accepted but identity held: score 38.1, 1.9 m, margin only 1.4 over candidate 1; 102.3 m2 fits T/L + rear shed by size/nearest convergence.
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
REF="84002333"; NAME='Meadowcroft, Charles, House'; GERS="6d6c37a3-64e5-4971-a44e-4c055256c113"
ANG=35.00; EAVE=3.8; TOTAL=7.1499999999999995
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.38, 0.3, 0.26, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.50087940,40.64838863)
FOOTPRINTS=[{'gersId': '6d6c37a3-64e5-4971-a44e-4c055256c113', 'version': 2, 'outline': [[-111.5008994, 40.6483318], [-111.5007694, 40.6483991], [-111.500824, 40.6484598], [-111.5009384, 40.6484005], [-111.5009148, 40.6483743], [-111.5009304, 40.6483663], [-111.5008994, 40.6483318]], 'wkb_hex': '0103000000010000000700000081655bbc0ee05bc079fa5289fc5244409af5189b0ce05bc0bfa0e0bdfe52444052431b800de05bc0a6e210bb00534440e053ef5f0fe05bc0e31a9fc9fe5244404605f3fc0ee05bc09008d7edfd5244409f64613e0fe05bc00d2abbaafd52444081655bbc0ee05bc079fa5289fc524440'}]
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
    R0=(-3.85, 0.12, -4.11, 2.22)  # cross-wing, gable end to front
    volume(*R0,3.8,6.6,"gable_v")
    R1=(0.12, 6.81, -2.66, 1.49)  # stem-wing
    volume(*R1,3.6999999999999997,6.35,"gable_u")
    R2=(0.57, 5.72, 1.49, 3.93)  # rear shed extension
    volume(*R2,3.1,4.4,"shed_back")
    porch(R1,"front",(0.05, 0.95),1.9,3.3499999999999996,1,5,rail=False,gable=False,flat=False,screened=False)
    porch(R1,"right",(0.05, 0.8),1.7,3.3499999999999996,1,3,rail=False,gable=False,flat=False,screened=False)
    openings(R0,"front",2,1.1,3.3,1.0,"rect",skip=())
    openings(R0,"front",1,4.1499999999999995,5.699999999999999,0.9,"rect",skip=())
    openings(R0,"left",3,1.1,3.1999999999999997,1.0,"rect",skip=())
    p,q=face_seg(R0,"right"); W(p,q,[0.3],0.95,0.45,3.0500000000000003,"door")
    openings(R1,"front",2,1.1,3.25,1.05,"rect",skip=())
    p,q=face_seg(R1,"front"); W(p,q,[0.5],1.05,0.45,3.0500000000000003,"door")
    openings(R1,"right",3,1.1,3.25,1.0,"rect",skip=())
    openings(R1,"back",2,1.1,3.25,1.0,"rect",skip=())
    openings(R2,"back",2,1.0,2.7,0.9,"rect",skip=())
    p,q=face_seg(R2,"right"); W(p,q,[0.5],0.9,0.45,3.0500000000000003,"door")
    s.chimney(-1.87,-0.95,2.0,7.1499999999999995,w=0.78,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],3.48,3.8,mat="trim",off=0.08)  # eave cornice
    s.band(R1[0],R1[1],R1[2],R1[3],3.38,3.6999999999999997,mat="trim",off=0.08)  # eave cornice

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

    s.brackets(face_seg(R1,"front"),3.3,n=8)
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.05,4.35,5.85)
    hdr(R0,"front",[0.25,0.75],1.15,3.3,sill=1.1); corners(R0,3.8); corners(R1,3.7)
    s.rail(((R1[0]+0.3,R1[2]-1.72),(R1[1]-0.3,R1[2]-1.72)),0.5,1.4,n=11)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 4.956785202026367 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
