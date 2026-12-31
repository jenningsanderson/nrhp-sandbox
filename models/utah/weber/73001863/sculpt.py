#!/usr/bin/env python3
"""Browning, John Moses, House (505 27th St., Ogden).
Evidence: John Moses Browning House: sandstone blocks + smooth/ripple red brick front, beveled clear-glass windows, front porch (covered WWII). Photo p.1 viewed: 2.5-story cross-gabled house, very tall brick chimney on side elevation, steep gables, enclosed porch wing.
MATCH: Nearest 0.8 m, score 39.2, margin 12.1, 206 m2; accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="73001863"; NAME='Browning, John Moses, House'; GERS="3e7e0057-2d1e-4bf8-8889-30bd30ac17b3"
ANG=0; EAVE=6.2; TOTAL=10.5
WALL=[0.7, 0.48, 0.38, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96737039, 41.21610486)
FOOTPRINTS=[
 {'gersId': '3e7e0057-2d1e-4bf8-8889-30bd30ac17b3', 'version': 2, 'outline': [[-111.9673059, 41.2161782], [-111.9673057, 41.2161851], [-111.9673827, 41.2161864], [-111.9673829, 41.2161795], [-111.9674581, 41.2161808], [-111.9674586, 41.2161614], [-111.96746, 41.2161615], [-111.9674634, 41.216062], [-111.9674134, 41.216061], [-111.9674136, 41.2160539], [-111.9673949, 41.2160535], [-111.9673956, 41.2160338], [-111.9673387, 41.2160327], [-111.9673384, 41.2160407], [-111.9673166, 41.2160403], [-111.9673162, 41.2160519], [-111.9672943, 41.2160515], [-111.9672913, 41.2161389], [-111.9673071, 41.2161392], [-111.9673059, 41.2161782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000956e0157e8fd5bc0d88d2dbaab9b444000af2a56e8fd5bc0f5300ff4ab9b4440d6cd2099e9fd5bc084ebf6feab9b44406b8df799e9fd5bc0674815c5ab9b444005f060d5eafd5bc0f502fdcfab9b4440f9ce79d7eafd5bc02bd43f2dab9b44400b0c59ddeafd5bc0c093162eab9b4440edc49bebeafd5bc045f46beba79b444094ade419eafd5bc0757808e3a79b4440296dbb1aeafd5bc02d5679a7a79b44404d744ccce9fd5bc0da571ea4a79b4440d6123ccfe9fd5bc051eadcfea69b4440ee2994e0e8fd5bc0ecaea2f5a69b44408f0a52dfe8fd5bc06f8dbe38a79b44403078e283e8fd5bc01c8f6335a79b444006f93482e8fd5bc08c5eb296a79b4440dd065a26e8fd5bc039605793a79b444024cdc419e8fd5bc05b728170aa9b444012ec095ce8fd5bc01ab10573aa9b4440956e0157e8fd5bc0d88d2dbaab9b4440",-111.96737039,41.21610486)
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
    # Stage 5 fix: cross gables both axes, bay + porch wing, per-floor windows,
    # sandstone lower / red-brick upper.
    a,b,c,d = U0+0.5,U1-0.5,V0+0.6,V1-0.6
    s.box(a-0.35,b+0.35,c-0.35,d+0.35,0,0.8,mat='trim')
    s.walls(a,b,c,d,0.8,3.4,mat='trim'); s.walls(a,b,c,d,3.4,6.2)
    s.roof_gable(a,b,c,d,6.2,9.4,axis='v',over=0.55)
    s.roof_gable(a+1.5,a+7.5,c+2,d-2,6.2,8.9,axis='u',over=0.45)
    s.walls(a+1.5,a+7.5,d-3.0,d+0.5,0.8,3.4,mat='trim'); s.walls(a+1.5,a+7.5,d-3.0,d+0.5,3.4,6.0)
    s.roof_gable(a+1.5,a+7.5,d-3.0,d+0.5,6.0,8.8,axis='v',over=0.5)
    s.walls(b-4.2,b+0.4,c+2.0,c+7.0,0.8,3.6)
    s.roof_hip(b-4.2,b+0.4,c+2.0,c+7.0,3.6,5.0,inset=1.6,over=0.4)
    s.walls(b-0.2,b+1.1,CV+1.5,CV+4.5,0.8,5.9)
    s.roof_hip(b-0.2,b+1.1,CV+1.5,CV+4.5,5.9,6.9,inset=0.9,over=0.3)
    W(((a+1.5,d+0.5),(a+7.5,d+0.5)),[0.5],1.3,0.8,3.4,'door')
    for h0,h1 in ((1.7,3.5),(4.3,5.9)):
        W(((a,d),(b,d)),[0.72],1.25,h0,h1)
        if h0>4: W(((a+1.5,d+0.5),(a+7.5,d+0.5)),[0.5],1.25,h0,h1)
        W(((b,c),(b,d)),[0.25,0.55,0.85],1.2,h0,h1); W(((a,c),(a,d)),[0.3,0.65],1.2,h0,h1)
        W(((a,c),(b,c)),[0.35,0.7],1.2,h0,h1)
    W(((b+0.4,c+2.0),(b+0.4,c+7.0)),[0.3,0.7],1.4,1.6,3.3)
    W(((b+1.1,CV+1.5),(b+1.1,CV+4.5)),[0.5],1.6,1.7,3.5); W(((b+1.1,CV+1.5),(b+1.1,CV+4.5)),[0.5],1.6,4.3,5.7)
    s.dormer(CU,CV+3,'E',6.8,w=1.4,h=1.4,depth=1.4)
    s.chimney(b-0.6,CV+3.5,5.0,10.5,w=1.15)
    s.band(a,b,c,d,3.25,3.55,mat='trim',off=0.11); s.band(a,b,c,d,5.85,6.2,mat='trim',off=0.11)
    s.steps(((a+1.5,d+0.5),(a+7.5,d+0.5)),0.5,w=2.0,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2 m, total 10.5 m from Section 7/photos scale vs footprint; Overture height 6.005316734313965 floors 2.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
