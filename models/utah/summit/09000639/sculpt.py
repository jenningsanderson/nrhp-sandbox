#!/usr/bin/env python3
"""O'Mahony Dining Car No. 1107 (09000639) -- hand-sculpted from NRHP nomination Section 7 + photos.
Evidence: 1939 O'Mahony monitor-roof diner, 11 bays, central vestibule, rounded corners, porcelain enamel + stainless bands, plate glass, glass-block corners, raised monitor with clerestory windows, rooftop blade sign, rear annex (Section 7 + colour photo).
MATCH: Candidate 0 accepted: named Tommy's/Road Island Diner, score 35.9, 4.1 m. Trace includes rear annex; the 16x60 ft car is modelled at documented size within it.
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
REF="09000639"; NAME="O'Mahony Dining Car No. 1107"; GERS="71891f76-f774-44da-8697-618eaa1d7f13"
ANG=180.00; EAVE=3.6; TOTAL=5.6
WALL=[0.93, 0.94, 0.92, 1]; ROOF=[0.72, 0.75, 0.76, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"  # stage-5: porcelain enamel + stainless
ANCHOR=(-111.29988347,40.71615612)
FOOTPRINTS=[{'gersId': '71891f76-f774-44da-8697-618eaa1d7f13', 'version': 2, 'outline': [[-111.3000162, 40.7161294], [-111.2999593, 40.716048], [-111.299748, 40.7161328], [-111.2997797, 40.7161783], [-111.2997999, 40.7161702], [-111.2998261, 40.7162076], [-111.2999071, 40.7161751], [-111.2999145, 40.7161858], [-111.2999462, 40.7161731], [-111.2999377, 40.7161609], [-111.3000162, 40.7161294]], 'wkb_hex': '0103000000010000000b0000004bd1257733d35bc0205ad020aa5b444063e87d8832d35bc0e02efb75a75b4440a6423c122fd35bc0e4cb553daa5b44404de031972fd35bc06d4d04bbab5b44400576ebeb2fd35bc055af1177ab5b44402f7fcf5930d35bc0c592cdb0ac5b4440a5958cad31d35bc0d25a2ca0ab5b4440284696cc31d35bc0076eeef9ab5b4440cee38b5132d35bc03163658fab5b44409915e52d32d35bc043160e29ab5b44404bd1257733d35bc0205ad020aa5b4440'}]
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
    R0=(-9.27, 9.03, -2.50, 2.40)  # documented volume 1: flat, eave 3.6 ridge 3.95
    volume(*R0,3.6,3.95,"flat")
    R1=(-6.22, 5.98, 2.40, 8.50)  # stage-5: annex abuts car, no detached gap  # documented volume 2: flat, eave 3.4 ridge 3.75
    volume(*R1,3.4,3.75,"flat")
    openings(R0,"front",11,1.1,3.0,1.25,"rect",skip=())
    openings(R1,"back",6,1.1,2.8,1.1,"rect",skip=())
    openings(R0,"left",3,1.1,3.0,1.0,"rect",skip=())
    openings(R0,"right",3,1.1,3.0,1.0,"rect",skip=())
    p,q=face_seg(R0,"front"); W(p,q,[0.5],1.1,0.45,2.7,"door")
    s.walls(-1.37,1.13,-4.20,-2.30,0.4,3.5)  # enclosed vestibule
    gambrel(-1.37,1.13,-4.20,-2.30,3.5,4.7,"v")
    W((-1.37,-4.20),(1.13,-4.20 ),[0.5],1.05,0.45,3.0,"door")
    s.walls(-6.77,6.53,-1.30,1.20,4.15,5.35)  # raised monitor roof
    s.box(-6.97,6.73,-1.50,1.40,5.35,5.6,mat="roof")
    openings((-6.77,6.53,-1.30,1.20),"front",17,4.45,5.15,0.55)  # documented 17 clerestory lights
    openings((-6.77,6.53,-1.30,1.20),"back",17,4.45,5.15,0.55)
    s.box(-3.4,3.2,-1.72,-1.5,6.05,7.15,mat="trim")  # stage-5: blade sign to scale (lettering not modelled)
    s.column(-2.6,-1.60,5.55,6.1,r=0.1); s.column(2.4,-1.60,5.55,6.1,r=0.1)  # seated on monitor roof
    s.band(R0[0],R0[1],R0[2],R0[3],3.3000000000000003,3.6,mat="trim",off=0.08)  # eave cornice
    # ---- Stage-5 fix round (judge largest discrepancy) ----
    # stage-5: stainless bands, sign border, glass-block corners, round corners
    for _h in (0.62,3.18):
        s.seg((R0[0],R0[2]-0.05),(R0[1],R0[2]-0.05),_h,_h+0.3,mat="roof",off=0.1)
        s.seg((R0[1],R0[3]+0.05),(R0[0],R0[3]+0.05),_h,_h+0.3,mat="roof",off=0.1)
    s.box(-3.5,3.3,-1.76,-1.46,7.08,7.22,mat="accent")
    s.box(-3.5,3.3,-1.76,-1.46,5.98,6.12,mat="accent")
    for _u,_v in ((-9.27,-2.5),(9.03,-2.5),(-9.27,2.4),(9.03,2.4)):
        s.cyl(_u,_v,0.55,0.4,3.6,mat="wall",seg=10)
        s.box(_u-0.42,_u+0.42,_v-0.42,_v+0.42,1.05,3.05,mat="accent")
    openings(R1,"left",3,1.1,2.8,0.95); openings(R1,"right",3,1.1,2.8,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
    "Eave {EAVE} m / total {TOTAL} m from nomination storey heights and photo proportions; Overture height 3.9943861961364746 m treated as ML estimate.",
    photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
          texture_from_stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
