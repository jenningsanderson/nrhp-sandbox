#!/usr/bin/env python3
"""Thompson, Gaylord, House (92000419), 1824 Seventeenth Ave., Lewiston, Idaho.
Evidence read/viewed: Dutch Colonial Revival, cross-gabled with broad gambrel profile each gable, concrete foundation, asphalt roof, exterior stone chimney west wall, Palladian window north gable third floor, triple-banked 12/1 windows south/east gables, bracketed bay window east first floor, curved one-story north porch across center/right bays becoming pergola wrapping NE corner to bay, Ionic columns, metal railing, door center north second floor onto porch roof, one-story covered south porch, dentil course. Photo p1 partly obscured by trees; form from text.
MATCH: Chosen 9171e150 v4 score36.9 dist3.1m area175m2 margin over 14.2. Rejected farther unnamed houses.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.5deg, W=11.5m D=15.3m center offset CU=0.3 CV=-2.5. Front north +v. Gambrel approximated by steep gable + flared eave band; curved porch as three straight segments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000419"; NAME='Thompson, Gaylord, House'; GERS="9171e150-ca4d-42bb-b24d-1fe7e5fad955"
ANG=1.5; EAVE=7.0; TOTAL=10.2; W=11.5; D=15.3; CU=0.3; CV=-2.5
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="clapboard"
ANCHOR=(-117.005296300,46.402802267)
FOOTPRINTS=[
 {'gersId': '9171e150-ca4d-42bb-b24d-1fe7e5fad955', 'version': 4, 'outline': [[-117.0052266, 46.4028488], [-117.0052909, 46.4028476], [-117.0052909, 46.4028487], [-117.0053767, 46.4028472], [-117.0053714, 46.4027093], [-117.0052213, 46.402712], [-117.0052266, 46.4028488]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006f04f3a155405dc0ce9daa8c90334740da9da4af56405dc0d4a2998290334740da9da4af56405dc039ded38b9033474044aa831758405dc080a43e7f903347405cd5480158405dc0c4a574fa8b334740872fb88b55405dc077da1a118c3347406f04f3a155405dc0ce9daa8c90334740",-117.005296300,46.402802267)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU,CV+2.0
    def _plain(seg,t,w,h0,h1,kind='rect',mat=None):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
                if w>1.45:
                    for f in (-1/6,1/6):
                        if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                        else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:  # diagonal facet: solid plain quads, trim behind
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    s.walls(u0,u1,CV-D2+2.2,v1,0,EAVE)
    # stage-5: true broad gambrel profiles (steep lower slope, shallow upper)
    def _quad(m,pts): s.B.g.quad(m,*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    def _tri(m,pts): s.B.g.triangle(m,*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    def gambrel_v(a,b,c,d,eave,brk,ridge,inset=1.7,over=0.4):
        um=(a+b)/2
        for sgn in (-1,1):
            eu=um+sgn*((b-a)/2+over); bu=um+sgn*((b-a)/2-inset)
            _quad('roof',[(eu,c-over,eave),(eu,d+over,eave),(bu,d+over,brk),(bu,c-over,brk)])
            _quad('roof',[(bu,c-over,brk),(bu,d+over,brk),(um,d+over,ridge),(um,c-over,ridge)])
        for vv in (c,d):
            _quad('wall',[(a,vv,eave),(b,vv,eave),(b-inset,vv,brk),(a+inset,vv,brk)])
            _tri('wall',[(a+inset,vv,brk),(b-inset,vv,brk),(um,vv,ridge)])
    def gambrel_u(a,b,c,d,eave,brk,ridge,inset=1.5,over=0.35):
        vm=(c+d)/2
        for sgn in (-1,1):
            ev=vm+sgn*((d-c)/2+over); bv=vm+sgn*((d-c)/2-inset)
            _quad('roof',[(a-over,ev,eave),(b+over,ev,eave),(b+over,bv,brk),(a-over,bv,brk)])
            _quad('roof',[(a-over,bv,brk),(b+over,bv,brk),(b+over,vm,ridge),(a-over,vm,ridge)])
        for uu in (a,b):
            _quad('wall',[(uu,c,eave),(uu,d,eave),(uu,d-inset,brk),(uu,c+inset,brk)])
            _tri('wall',[(uu,c+inset,brk),(uu,d-inset,brk),(uu,vm,ridge)])
    gambrel_v(u0,u1,CV-D2+2.2,v1,EAVE,8.85,TOTAL)
    gambrel_u(CU-3.4,CU+3.4,CV-1.0,v1,EAVE-0.5,8.35,TOTAL-0.5)
    s.walls(u0+0.8,u1-0.8,v0,CV-D2+2.6,0,3.3)
    s.roof_shed_v(u0+0.8,u1-0.8,v0,CV-D2+2.6,3.0,3.7,over=0.3)
    s.win(FN,0.5,1.2,0.2,2.7,'door')
    for t in (0.18,0.82): s.win(FN,t,1.05,1.0,2.8); s.win(FN,t,1.05,4.1,5.9)
    s.win(FN,0.5,1.35,7.25,8.95,'arch')  # Palladian centre, seated in gambrel wall
    for t in (0.38,0.62): s.win(FN,t,0.55,7.25,8.55)
    s.win(FN,0.5,1.05,4.1,6.4,'door')
    for t in (0.3,0.55,0.8): s.win(FE,t,1.0,1.0,2.8); s.win(FE,t,1.0,4.1,5.9)
    for dv in (-0.85,0,0.85): s.win(((u1,CV+3.6+dv-0.4),(u1,CV+3.6+dv+0.4)),0.5,0.55,7.05,8.5)  # triple-banked east
    for du in (-0.85,0,0.85): s.win(((CU+du-0.4,CV-D2+2.2),(CU+du+0.4,CV-D2+2.2)),0.5,0.55,7.05,8.5)  # triple-banked south
    for t in (0.3,0.7): s.win(FW,t,1.0,1.0,2.8); s.win(FW,t,1.0,4.1,5.9)
    s.box(u1,u1+0.85,CV+2.2,CV+5.2,0.7,3.5,mat='wall')
    s.roof_shed_u(u1,u1+0.95,CV+2.1,CV+5.3,3.9,3.55,over=0.15)
    s.brackets(((u1+0.9,CV+2.3),(u1+0.9,CV+5.1)),0.75,n=4)
    s.roof_shed_v(CU-1.2,u1+1.9,v1,v1+2.1,3.65,3.25,over=0.2)
    for uu in (CU-0.8,CU+1.6,CU+4.0,u1+1.6): s.column(uu,v1+1.9,0,3.3,0.11)
    s.rail(((CU-1.2,v1+2.05),(u1+1.85,v1+2.05)),0.25,1.05,n=12)
    for vv in (CV+5.6,CV+3.4): s.column(u1+1.75,vv,0,3.3,0.09)
    s.band(u0,u1,CV-D2+2.2,v1,EAVE-0.35,EAVE-0.05,mat='trim',off=0.1)
    # stage-5: bay windows seated on bay face, porch columns/fascia seated
    for vv in (CV+2.85,CV+3.7,CV+4.55): s.win(((u1+0.85,vv-0.35),(u1+0.85,vv+0.35)),0.5,0.55,1.15,3.05)
    s.box(CU-1.2,u1+1.9,v1+1.95,v1+2.12,3.18,3.48,mat='trim')
    for uu in (CU-0.8,CU+1.6,CU+4.0,u1+1.6): s.cyl(uu,v1+1.9,0.13,0,3.25,mat='trim')
    s.chimney(u0+0.25,CV-0.5,5.5,10.7,0.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
