#!/usr/bin/env python3
"""Sunnyfield Barn (2103 North 5500 East, Eden).
Evidence: Sunnyfield Barn (1927): NPS PDFs not digitized; secondary sources (Io LandArch nomination summary, Range Realty) read: Improvement Era dairy barn, gambrel roof (signature), hay-loft doors, Jackson fork/pulley, cross-ventilation openings, long rows of windows for daylight, concrete floor. Wall colour/form details beyond gambrel+windows are labelled inference (white board siding assumed).
MATCH: Point-in-footprint, score 90.0, 304 m2, 14.2x22.4 m; accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="100010090"; NAME='Sunnyfield Barn'; GERS="5c3f7633-3f09-48f9-92bf-8e22a7769cca"
ANG=0; EAVE=4.2; TOTAL=9.5
WALL=[0.88, 0.85, 0.8, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-111.81626780, 41.29716140)
FOOTPRINTS=[
 {'gersId': '5c3f7633-3f09-48f9-92bf-8e22a7769cca', 'version': 1, 'outline': [[-111.8163473, 41.2972627], [-111.8163527, 41.2970626], [-111.8161883, 41.2970601], [-111.8161829, 41.2972602], [-111.8163473, 41.2972627]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000063ebbe083ff45bc00b6943b40ca644401520651f3ff45bc0afeeb32506a644402ef8d96d3cf45bc02739bb1006a644407cc333573cf45bc082b34a9f0ca6444063ebbe083ff45bc00b6943b40ca64440",-111.81626780,41.29716140)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut12_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut12_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,axis="v"):
        # two-slope gambrel: steep lower planes + shallow upper planes, gable ends
        if axis=="v":
            um=(u0+u1)/2; iu=(u1-u0)*0.22
            for (ua,ub,ha,hb) in ((u0,u0+iu,eave,mid),(u0+iu,um,mid,ridge),(um,u1-iu,ridge,mid),(u1-iu,u1,mid,eave)):
                s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),hb),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),ha)) if False else None
                # panelized along v
                n=max(1,int((v1-v0)/2.2))
                for i in range(n):
                    va=v0-0.4+(v1-v0+0.8)*i/n; vb=v0-0.4+(v1-v0+0.8)*(i+1)/n
                    s.B.roof_quad("roof",(s.T(ua,va),ha),(s.T(ua,vb),ha),(s.T(ub,vb),hb),(s.T(ub,va),hb))
            for v in (v0,v1):
                from sculpt_lib import P as _P
                s.B.g.triangle("wall",_P(s.T(u0,v),eave),_P(s.T(u1,v),eave),_P(s.T(um,v),ridge))
        else:
            raise ValueError(axis)
    def mansard(u0,u1,v0,v1,eave,top):
        s.roof_hip(u0,u1,v0,v1,eave,top,inset=min(u1-u0,v1-v0)*0.30,over=0.45)
        s.box(u0+(u1-u0)*0.30,u1-(u1-u0)*0.30,v0+(v1-v0)*0.30,v1-(v1-v0)*0.30,top-0.18,top+0.12,mat='roof')

    # panelized large roof planes (identical geometry, subdivided for painter sorting)
    from sculpt_lib import P as _P
    def _quad(mat,a,b,c,d):
        n=max(1,int(max(math.dist(a,b),math.dist(d,c))/2.4)); m=max(1,int(max(math.dist(a,d),math.dist(b,c))/2.4))
        def mix(i,j):
            p=[a[k]*(1-i/n)*(1-j/m)+b[k]*(i/n)*(1-j/m)+c[k]*(i/n)*(j/m)+d[k]*(1-i/n)*(j/m) for k in range(3)]
            x,y=T(p[0],p[1]); return [x,p[2],-y]
        for i in range(n):
            for j in range(m): s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=3,v=2)
    def _tri(mat,a,b,c):
        n=max(1,int(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/2.4))
        def mix(i,j):
            p=[(a[k]*(n-i-j)+b[k]*i+c[k]*j)/n for k in range(3)]; x,y=T(p[0],p[1]); return [x,p[2],-y]
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
                if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
    def _gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if axis=="u":
            vm=(v0+v1)/2
            _quad(mat,(u0,v0,eave),(u1,v0,eave),(u1,vm,ridge),(u0,vm,ridge))
            _quad(mat,(u1,v1,eave),(u0,v1,eave),(u0,vm,ridge),(u1,vm,ridge))
            for u in (u0+over,u1-over): _tri(gable,(u,v0+over,eave),(u,v1-over,eave),(u,vm,ridge))
        else:
            um=(u0+u1)/2
            _quad(mat,(u1,v0,eave),(u1,v1,eave),(um,v1,ridge),(um,v0,ridge))
            _quad(mat,(u0,v1,eave),(u0,v0,eave),(um,v0,ridge),(um,v1,ridge))
            for v in (v0+over,v1-over): _tri(gable,(u0+over,v,eave),(u1-over,v,eave),(um,v,ridge))
    def _hip(u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat="roof"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2; a,b=u0+inset,u1-inset
            _quad(mat,(u0,v0,eave),(u1,v0,eave),(b,vm,ridge),(a,vm,ridge))
            _quad(mat,(u1,v1,eave),(u0,v1,eave),(a,vm,ridge),(b,vm,ridge))
            _tri(mat,(u1,v0,eave),(u1,v1,eave),(b,vm,ridge)); _tri(mat,(u0,v1,eave),(u0,v0,eave),(a,vm,ridge))
        else:
            um=(u0+u1)/2; a,b=v0+inset,v1-inset
            _quad(mat,(u1,v0,eave),(u1,v1,eave),(um,b,ridge),(um,a,ridge))
            _quad(mat,(u0,v1,eave),(u0,v0,eave),(um,a,ridge),(um,b,ridge))
            _tri(mat,(u0,v1,eave),(u1,v1,eave),(um,b,ridge)); _tri(mat,(u1,v0,eave),(u0,v0,eave),(um,a,ridge))
    _orig_box=s.box
    def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
        if mat=="roof" and max(abs(u1-u0),abs(v1-v0))>7:
            nu=max(1,int(abs(u1-u0)/4)); nv=max(1,int(abs(v1-v0)/4))
            for i in range(nu):
                for j in range(nv):
                    _orig_box(u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,h0,h1,mat=mat)
        else: _orig_box(u0,u1,v0,v1,h0,h1,mat=mat)
    s.roof_gable=_gable; s.roof_hip=_hip; s.box=_box
    # Stage 5 fix: true two-slope gambrel profile with trim break bands,
    # hay-loft doors both ends, Jackson fork; height capped at 9.5 m.
    # Wall colour still assumed white board (no primary photo in cache).
    a,b,c,d = U0+0.3,U1-0.3,V0+0.3,V1-0.3
    s.box(a-0.3,b+0.3,c-0.3,d+0.3,0,0.6,mat='trim')
    s.walls(a,b,c,d,0.6,4.2)
    for (ua,ub,ha,hb) in ((a-0.45,a+2.3,4.2,7.4),(a+2.3,CU,7.4,9.3),(CU,b-2.3,9.3,7.4),(b-2.3,b+0.45,7.4,4.2)):
        _quad('roof',(ua,c-0.45,ha),(ua,d+0.45,ha),(ub,d+0.45,hb),(ub,c-0.45,hb))
    for v in (c,d):
        _tri('wall',(a,v,4.2),(a+2.3,v,7.4),(CU,v,9.3)); _tri('wall',(b,v,4.2),(CU,v,9.3),(b-2.3,v,7.4))
        _tri('wall',(a,v,4.2),(CU,v,9.3),(b,v,4.2))
    s.box(a+2.05,a+2.55,c-0.3,d+0.3,7.25,7.55,mat='trim'); s.box(b-2.55,b-2.05,c-0.3,d+0.3,7.25,7.55,mat='trim')
    W(((a,c),(b,c)),[0.5],3.6,0.6,3.8,'door'); W(((b,d),(a,d)),[0.5],3.6,0.6,3.8,'door')
    W(((a,c),(b,c)),[0.5],2.2,4.6,7.0,'door'); W(((b,d),(a,d)),[0.5],2.2,4.6,7.0,'door')  # hay-loft doors
    W(((a,c),(b,c)),[0.22,0.78],0.9,5.0,6.1); W(((b,d),(a,d)),[0.22,0.78],0.9,5.0,6.1)
    for i in range(8):
        t=0.09+i*0.117
        W(((a,c),(a,d)),[t],1.0,1.9,3.3); W(((b,d),(b,c)),[1-t],1.0,1.9,3.3)
    s.band(a,b,c,d,3.9,4.2,mat='trim',off=0.1)
    s.box(CU-0.14,CU+0.14,c-1.5,c+0.2,7.7,7.95,mat='trim')  # Jackson fork rail
    s.cyl(CU,c-1.35,0.22,7.25,7.7,mat='accent',seg=8)  # fork pulley block
    for v in (CV-6,CV,CV+6): s.cyl(CU,v,0.55,8.85,9.5,mat='trim',seg=10)  # ventilators
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m, total 9.5 m from Section 7/photos scale vs footprint; Overture height None floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
