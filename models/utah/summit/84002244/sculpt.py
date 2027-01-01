#!/usr/bin/env python3
"""Carling, Benedictus, House (84002244) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: 1-story hall-and-parlor c.1890, gable roof, original rear shed extension, drop siding facade / board-and-batten gable ends, door slightly off-center between two 2-over-2 windows, second east door into rear shed, small stairs/platform (Section 7 + photo).
MATCH: Candidate 0 accepted (1ba1d115, score 90.0, point-in-footprint) but identity held: 415.6 m2 / 23-point trace is merged/oversize for the documented hall-and-parlor; the house is modelled at documented scale within the trace near the NRHP point.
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
REF="84002244"; NAME='Carling, Benedictus, House'; GERS="1ba1d115-02b7-4e3e-bdb3-fc24ffeee810"
ANG=125.00; EAVE=3.9; TOTAL=6.8
WALL=[0.36, 0.26, 0.19, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.48842905,40.64445854)
FOOTPRINTS=[{'gersId': '1ba1d115-02b7-4e3e-bdb3-fc24ffeee810', 'version': 2, 'outline': [[-111.4884386, 40.644353], [-111.4882023, 40.6443988], [-111.4882246, 40.6444652], [-111.4882761, 40.6444552], [-111.4882838, 40.6444781], [-111.4883104, 40.644473], [-111.4883208, 40.6445041], [-111.4883757, 40.6444935], [-111.4883812, 40.6445099], [-111.4884066, 40.644505], [-111.4884145, 40.6445286], [-111.4884559, 40.6445206], [-111.4884632, 40.6445421], [-111.4885668, 40.644522], [-111.4885496, 40.6444707], [-111.4885891, 40.6444631], [-111.4885762, 40.6444248], [-111.4885616, 40.6444277], [-111.4885526, 40.644401], [-111.4885277, 40.6444058], [-111.4885144, 40.6443663], [-111.4884475, 40.6443793], [-111.4884386, 40.644353]], 'wkb_hex': '01030000000100000017000000a846f99342df5bc02d0abb287a5244403f15dcb43edf5bc073caeda87b524440928664123fdf5bc07eb4eed57d524440c73a66ea3fdf5bc05bde0b827d524440aa0ab20a40df5bc07e3e25427e524440fd92437a40df5bc0d7135d177e524440387de2a540df5bc0a7d13f1c7f52444050ea268c41df5bc0077e54c37e524440cd7e38a341df5bc06039e74c7f524440a389c10d42df5bc0e38dcc237f5244401a19e42e42df5bc0182bc5e97f524440730289dc42df5bc0954ca9a67f5244402b5327fb42df5bc09532045b8052444054faaead44df5bc0b9c667b27f524440549e8a6544df5bc078dd11047e524440a76b370b45df5bc049fd50c47d524440a7261cd544df5bc09d5d08837c5244403685df9744df5bc079115c9b7c5244400dd81f7244df5bc03e4162bb7b5244402bacaf0944df5bc0262da6e37b52444001e8e6d143df5bc080924c987a52444008944db942df5bc014dc59057b524440a846f99342df5bc02d0abb287a524440'}]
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
    R0=(-0.66, 8.84, -1.11, 6.89)  # documented volume 1: gable_u, eave 3.9 ridge 6.8
    volume(*R0,3.9,6.8,"gable_u")
    R1=(0.09, 8.09, 6.89, 10.69)  # stage-5: rear shed abuts main volume, no slope overlap  # documented volume 2: shed_back, eave 3.2 ridge 4.8
    volume(*R1,3.2,4.3,"shed_back")  # stage-5: rear shed subordinate
    openings(R0,"front",2,1.0,3.4,1.25,"rect",skip=())
    openings(R0,"left",2,1.1,3.3,1.0,"rect",skip=())
    openings(R0,"right",2,1.1,3.3,1.0,"rect",skip=())
    openings(R1,"back",2,1.0,2.9,0.95,"rect",skip=())
    p,q=face_seg(R0,"front"); W(p,q,[0.44],1.05,0.45,3.1,"door")
    s.steps(face_seg(R0,"front"),0.44,w=2.2,top=0.5,n=3)
    s.chimney(4.09,2.09,2.0,7.4,w=1.0,mat="wall")  # seated chimney
    s.band(R0[0],R0[1],R0[2],R0[3],3.6,3.9,mat="trim",off=0.08)  # eave cornice
    # ---- Stage-5 fix round (judge largest discrepancy) ----
    # stage-5: clean continuous gable planes, east shed door, platform/stairs,
    # board-and-batten gable-end strips, side rhythm
    # (overlay roof removed in regression pass: duplicate plane)
    W(face_seg(R1,"right")[0],face_seg(R1,"right")[1],[0.5],1.05,0.45,2.95,"door")
    s.box(2.6,5.6,R0[2]-1.5,R0[2]-0.05,0.05,0.48,mat="trim")
    for _v in (-0.4,0.9,2.2,3.5,4.8,6.1):
        s.box(R0[0]-0.16,R0[0]+0.02,_v-0.08,_v+0.08,0.5,3.85,mat="trim")
        s.box(R0[1]-0.02,R0[1]+0.16,_v-0.08,_v+0.08,0.5,3.85,mat="trim")
    openings(R1,"left",2,1.0,2.9,0.9); openings(R1,"right",2,1.0,2.9,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 7.4214887619018555 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
