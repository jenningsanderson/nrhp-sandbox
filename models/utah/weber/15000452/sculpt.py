#!/usr/bin/env python3
"""Ogden Union Stockyard Exchange Building (600 W. Exchange Rd., Ogden).
Evidence: Ogden Union Stockyard Exchange Building: 9,588 sq ft, two-story central block with two projecting wings, horizontal massing/vertical divisions, brick veneer/cast concrete/terra-cotta Art Deco, fluted capitals over pilasters, cast livestock-head figures, 6-over-6 windows, two-story arched entry. Photos PDF not digitized; Section 7 read. Frame rotated to diagonal footprint axis.
MATCH: Named 'Union Stock Yards Exchange Building', point-in, score 112.3; accepted. Trace is rotated rectangle; ANG=-38 aligns frame to long axis.
Frame u/v at ANG=-38 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="15000452"; NAME='Ogden Union Stockyard Exchange Building'; GERS="9541fc9b-6725-4ea6-89f3-9b0e4a9cfd30"
ANG=-38; EAVE=8; TOTAL=9
WALL=[0.62, 0.34, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.99174490, 41.22560707)
FOOTPRINTS=[
 {'gersId': '9541fc9b-6725-4ea6-89f3-9b0e4a9cfd30', 'version': 1, 'outline': [[-111.9914455, 41.2255216], [-111.9919509, 41.2257915], [-111.9920443, 41.2256925], [-111.9915389, 41.2254227], [-111.9914455, 41.2255216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000c91d3d773ff5bc053454ce4dd9c444038afa01f7cff5bc07e1b62bce69c4440ba2b60a77dff5bc0eb39e97de39c44408e0d935f75ff5bc05523aaa6da9c44400c91d3d773ff5bc053454ce4dd9c4440",-111.99174490,41.22560707)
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
    # Stage 5 fix: central block + projecting wings, two-story arched entry,
    # pilasters/capitals + livestock discs, single-slab roofs, end openings.
    a,b,c,d = U0+1.0,U1-1.0,CV-7.5,CV+7.5
    _orig_box(a-0.4,b+0.4,c-0.4,d+0.4,0,0.8,mat='trim')
    s.walls(a,b,c,d,0.8,8.0)
    _orig_box(a-0.3,b+0.3,c-0.3,d+0.3,8.0,8.5,mat='roof')
    s.walls(CU-6,CU+6,d-1.0,d+2.2,0.8,8.55)
    _orig_box(CU-6.3,CU+6.3,d-1.3,d+2.5,8.55,9.0,mat='roof')
    for u in (a+2,b-8):
        s.walls(u,u+6,d-0.8,d+1.8,0.8,7.4); _orig_box(u-0.3,u+6.3,d-1.1,d+2.1,7.4,7.85,mat='roof')
    W(((CU-6,d+2.2),(CU+6,d+2.2)),[0.5],3.0,0.8,6.8,'arch')
    W(((CU-6,d+2.2),(CU+6,d+2.2)),[0.18,0.82],1.5,4.8,7.8,'arch')
    W(((CU-6,d+2.2),(CU+6,d+2.2)),[0.18,0.82],1.5,1.7,4.1)
    for i in range(11):
        t=0.07+i*0.086
        for h0,h1 in ((4.9,7.3),(1.7,4.1)):
            W(((a,d),(b,d)),[t],1.2,h0,h1); W(((a,c),(b,c)),[t],1.2,h0,h1)
    for h0,h1 in ((4.9,7.3),(1.7,4.1)):
        W(((a,c),(a,d)),[0.3,0.7],1.2,h0,h1); W(((b,d),(b,c)),[0.3,0.7],1.2,h0,h1)
    s.band(a,b,c,d,7.5,8.0,mat='trim',off=0.14); s.band(a,b,c,d,4.35,4.7,mat='trim',off=0.1)
    for i in range(12):
        u=a+1.5+i*4.1
        s.box(u-0.3,u+0.3,d-0.1,d+0.34,0.8,7.5,mat='trim')
        s.box(u-0.45,u+0.45,d-0.1,d+0.4,7.5,8.0,mat='trim')
        if i<11: W(((a,d),(b,d)),[(u+2.05-a)/(b-a)],0.8,7.55,8.0,'disc')
    s.steps(((CU-6,d+2.2),(CU+6,d+2.2)),0.5,w=3.6,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8 m, total 9 m from Section 7/photos scale vs footprint; Overture height None floors 2.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
