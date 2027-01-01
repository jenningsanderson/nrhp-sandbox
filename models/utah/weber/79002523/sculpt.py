#!/usr/bin/env python3
"""U.S. Post Office and Courthouse (298 W. 24th St., Ogden).
Evidence: US Post Office & Courthouse: three-story sandstone Classical Revival, originally square 5-bay, 1930 expansion west+north doubling size, central pedimented three-bay projection each facade with Corinthian columns (square east, round south), rusticated first floor entrances (three door pairs south), matching pedimented pavilion west. Photo p.1 viewed (SE corner, pediments, columns).
MATCH: Point-in, score 90.0, 1537 m2, 49.6x32 m; accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="79002523"; NAME='U.S. Post Office and Courthouse'; GERS="af98c1a4-4832-4126-9d5d-0765cb42baac"
ANG=0; EAVE=13.5; TOTAL=15.5
WALL=[0.76, 0.68, 0.56, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.97379045, 41.22311255)
FOOTPRINTS=[
 {'gersId': 'af98c1a4-4832-4126-9d5d-0765cb42baac', 'version': 2, 'outline': [[-111.9734942, 41.2232508], [-111.9740814, 41.2232571], [-111.9740867, 41.2229743], [-111.9734995, 41.222968], [-111.9734942, 41.2232508]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000020f69dba4dfe5bc02667727b939c44401529835957fe5bc0c68c4bb0939c4440fdfdbd6f57fe5bc09b2cff6b8a9c444008cbd8d04dfe5bc0fb0626378a9c444020f69dba4dfe5bc02667727b939c4440",-111.97379045,41.22311255)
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
    # Stage 5 fix: pediments raised above roofline on three pavilions,
    # full-height columns, rusticated base, regular windows, thin roof slab.
    a,b,c,d = U0+0.5,U1-0.5,V0+0.5,V1-0.5
    s.box(a-0.4,b+0.4,c-0.4,d+0.4,0,1.0,mat='trim')
    s.walls(a,b,c,d,1.0,4.6,mat='trim'); s.walls(a,b,c,d,4.6,13.5)  # rusticated base
    _orig_box(a-0.3,b+0.3,c-0.3,d+0.3,13.5,13.9,mat='roof')
    s.walls(CU-9,CU+9,c-2.2,c+0.6,1.0,13.5)
    _tri('wall',(CU-9.6,c-2.25,13.5),(CU+9.6,c-2.25,13.5),(CU,c-2.25,15.5))
    s.walls(b-0.6,b+2.2,CV-7,CV+7,1.0,13.5)
    _tri('wall',(b+2.25,CV-7.6,13.5),(b+2.25,CV+7.6,13.5),(b+2.25,CV,15.5))
    s.walls(a-2.2,a+0.6,CV-7,CV+7,1.0,13.5)
    _tri('wall',(a-2.25,CV-7.6,13.5),(a-2.25,CV+7.6,13.5),(a-2.25,CV,15.5))
    s.walls(CU-9,CU+9,d-0.6,d+2.2,1.0,13.5)
    _tri('wall',(CU-9.6,d+2.25,13.5),(CU+9.6,d+2.25,13.5),(CU,d+2.25,15.5))
    for u in (CU-7.5,CU-4.5,CU-1.5,CU+1.5,CU+4.5,CU+7.5):
        s.column(u,c-2.55,4.8,12.9,r=0.44); s.column(u,d+2.55,4.8,12.9,r=0.44)
    for v in (CV-5,CV-1.7,CV+1.7,CV+5):
        s.column(b+2.55,v,4.8,12.9,r=0.4); s.column(a-2.55,v,4.8,12.9,r=0.4)
    W(((CU-9,c-2.2),(CU+9,c-2.2)),[0.25,0.5,0.75],2.0,1.0,4.2,'door')
    W(((b+2.2,CV-7),(b+2.2,CV+7)),[0.5],2.0,1.0,4.2,'door')
    for fl,h0 in ((0,5.2),(1,9.6)):
        W(((a,c),(b,c)),[0.08+i*0.105 for i in range(9)],1.5,h0,h0+3.0,'arch' if fl==0 else 'rect')
        W(((a,d),(b,d)),[0.08+i*0.105 for i in range(9)],1.5,h0,h0+3.0)
        W(((a,c),(a,d)),[0.14,0.38,0.62,0.86],1.5,h0,h0+3.0)
        W(((b,d),(b,c)),[0.14,0.38,0.62,0.86],1.5,h0,h0+3.0)
    W(((a,c),(b,c)),[0.1,0.9],1.4,1.8,4.0,'arch')
    for h in (1.9,2.8,3.7): s.band(a,b,c,d,h,h+0.18,mat='wall',off=0.08)  # rustication grooves
    s.band(a,b,c,d,4.35,4.8,mat='trim',off=0.15); s.band(a,b,c,d,12.85,13.5,mat='trim',off=0.17)
    s.steps(((CU-9,c-2.2),(CU+9,c-2.2)),0.5,w=8.0,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.5 m, total 15.5 m from Section 7/photos scale vs footprint; Overture height 9.973983764648438 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
