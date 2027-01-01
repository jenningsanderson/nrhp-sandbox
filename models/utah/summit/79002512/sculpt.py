#!/usr/bin/env python3
"""St. Mary Of The Assumption Church and School (79002512) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: Buff limestone church + school, each 33x60 ft with 10 ft walls, steep roofs; church 1 story+attic with stone Gothic arch entrance, 9-over-9 windows, attic windows, small bell tower with cross; school 2-story, central entrance, 2-over-2 windows, dormers (Section 7 + photos).
MATCH: Candidates 0+1 both accepted: candidate 0 named Saint Mary's Old Town Chapel (274.0 m2); the nomination describes two 33x60 ft stone buildings side by side connected at the rear, so the adjacent candidate 1 (193.1 m2) is modelled as the school. Both GERS ids recorded; no duplicate claim.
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
REF="79002512"; NAME='St. Mary Of The Assumption Church and School'; GERS="af047419-5324-4a16-a4ec-f898a72918a1"
ANG=145.00; EAVE=6.4; TOTAL=10.4
WALL=[0.79, 0.73, 0.61, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.49492158,40.63999835)
FOOTPRINTS=[{'gersId': 'af047419-5324-4a16-a4ec-f898a72918a1', 'version': 3, 'outline': [[-111.4947625, 40.639997], [-111.4948175, 40.6400897], [-111.4950807, 40.6399997], [-111.4950256, 40.639907], [-111.4947625, 40.639997]], 'wkb_hex': '0103000000010000000500000061325530aadf5bc0e144f46beb51444043ff0417abdf5bc0d3009475ee5144405fd8f566afdf5bc093799a82eb514440b3abda7faedf5bc0a1bdfa78e851444061325530aadf5bc0e144f46beb514440'}, {'gersId': 'e1e4678c-0ffd-4072-9c7f-ab00063af5c9', 'version': 3, 'outline': [[-111.494714, 40.6398903], [-111.4947666, 40.6399792], [-111.4949603, 40.6399132], [-111.4949078, 40.6398244], [-111.494714, 40.6398903]], 'wkb_hex': '01030000000100000005000000e5b7e864a9df5bc089c3e3ece7514440cd898741aadf5bc0640fa3d6ea5144406054f76daddf5bc0ad23fdace851444042e2c391acdf5bc0679714c4e5514440e5b7e864a9df5bc089c3e3ece7514440'}]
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
    R0=(-5.05, 5.05, -11.98, 6.32)  # stage-5: documented 33x60 ft church within trace  # documented volume 1: gable_v, eave 6.4 ridge 10.4
    volume(*R0,6.4,9.7,"gable_v")
    RS=(-17.6, -7.5, -5.47, 12.83)  # stage-5: documented 33x60 ft school  # school volume (second footprint)
    volume(*RS,6.8,9.9,"gable_v")
    openings(R0,"front",3,1.5,4.8,1.15,"arch",skip=(1,))
    openings(R0,"front",2,6.8,8.6,0.9,"rect",skip=())
    openings(R0,"left",6,1.5,4.9,1.15,"rect",skip=())
    openings(R0,"right",6,1.5,4.9,1.15,"rect",skip=())
    openings(RS,"front",3,1.4,3.8,1.05,skip=(1,)); openings(RS,"front",3,4.6,6.4,1.05)
    openings(RS,"left",6,1.4,3.8,1.05); openings(RS,"right",6,1.4,3.8,1.05)
    openings(RS,"left",6,4.6,6.4,1.05); openings(RS,"right",6,4.6,6.4,1.05)
    p,q=face_seg(RS,"front"); W(p,q,[0.5],1.4,0.45,3.4,"door")
    s.steps(face_seg(RS,"front"),0.5,w=2.0,top=0.5,n=3)
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.6,0.45,3.8,"arch")
    s.steps(face_seg(R0,"front"),0.5,w=2.2,top=0.5,n=3)
    s.walls(-0.95,0.95,-11.68,-9.78,8.4,11.3)
    s.pyramid(0.00,-10.73,1.25,1.25,11.3,13.2)  # bell tower
    s.box(-0.05,0.05,-10.78,-10.68,12.8,13.7,mat="trim")  # cross
    s.band(R0[0],R0[1],R0[2],R0[3],6.1000000000000005,6.4,mat="trim",off=0.08)  # eave cornice
    # ---- Stage-5 fix round (judge largest discrepancy) ----
    # stage-5: attic windows, school dormers, back rhythm, bell opening
    openings(R0,"left",6,5.3,6.15,0.8); openings(R0,"right",6,5.3,6.15,0.8)
    openings(R0,"back",3,1.5,4.9,1.15,"arch"); openings(RS,"back",4,1.4,3.8,1.05)
    openings(RS,"back",4,4.6,6.4,1.05)
    s.dormer(-16.85,1.5,"W",6.9,w=1.6,h=1.9,depth=2.0)
    s.dormer(-8.25,1.5,"E",6.9,w=1.6,h=1.9,depth=2.0)
    W((-0.95,-11.75),(0.95,-11.75),[0.5],1.0,9.3,10.9,"arch")
    s.box(-0.06,0.06,-10.79,-10.67,13.05,14.0,mat="trim")
    s.box(-0.42,0.42,-10.79,-10.67,13.55,13.72,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 5.27641487121582 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
