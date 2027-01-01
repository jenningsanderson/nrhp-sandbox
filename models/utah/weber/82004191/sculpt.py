#!/usr/bin/env python3
"""Skeen, William D., House (Address unknown at this time, Plain City).
Evidence: William D. Skeen House (c.1862): quartz/sandstone, 38x28 ft, three rooms wide x two deep, second story over front rooms only, roof extending back with continuous unbroken eave - New England saltbox long rear shed roof, five-bay facade (single windows outside rooms, paired windows+door center), Greek Revival cornice returns/frieze. Photos p.1 in cache; facade orientation assumed south (address unknown, labelled inference).
MATCH: Nearest 13.0 m, score 27.0, 112 m2 vs documented 99 m2, 11.8x9.8 m vs 11.6x8.5 m size convergence; address unknown - assumptive identity, sculpted identity_held.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="82004191"; NAME='Skeen, William D., House'; GERS="89f2e8ce-9358-4f8b-b47b-0606adb58962"
ANG=0; EAVE=5.8; TOTAL=8.4
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-112.08651630, 41.30458560)
FOOTPRINTS=[
 {'gersId': '89f2e8ce-9358-4f8b-b47b-0606adb58962', 'version': 5, 'outline': [[-112.0865848, 41.3045411], [-112.0864458, 41.3045431], [-112.0864478, 41.3046301], [-112.0865868, 41.3046281], [-112.0865848, 41.3045411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002a15f99a8a055cc0d964e833fba644401af8f65388055cc0795caf44fba64440ea735a5c88055cc048707e1efea64440fb905ca38a055cc0a878b70dfea644402a15f99a8a055cc0d964e833fba64440",-112.08651630,41.30458560)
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
    # Stage 5 fix: gable fins removed (saltbox-profile gable ends), grey stone
    # palette, regular five-bay facade, cornice returns, height capped.
    a,b,c,d = U0+0.3,U1-0.3,V0+0.5,V1-0.5
    s.box(a-0.3,b+0.3,c-0.3,d+0.3,0,0.6,mat='trim')
    s.walls(a,b,c,d,0.6,3.4); s.walls(a,b,CV-0.6,d,3.4,5.8)
    _quad('roof',(a-0.5,c-0.5,3.75),(b+0.5,c-0.5,3.75),(b+0.5,CV+1.0,8.0),(a-0.5,CV+1.0,8.0))  # saltbox rear slope
    _quad('roof',(a-0.5,CV+1.0,8.0),(b+0.5,CV+1.0,8.0),(b+0.5,d+0.5,5.65),(a-0.5,d+0.5,5.65))
    for u in (a,b):  # gable ends following saltbox profile, no fins
        _tri('wall',(u,c,3.4),(u,CV+1.0,8.0),(u,d,5.8)); _tri('wall',(u,c,3.4),(u,d,5.8),(u,d,3.4))
        s.box(u-0.18,u+0.18,d-0.9,d+0.35,5.45,5.8,mat='trim')  # cornice returns
    W(((a,d),(b,d)),[0.5],1.15,0.6,3.0,'door')
    W(((a,d),(b,d)),[0.12,0.36,0.64,0.88],1.05,1.4,3.0)  # five-bay facade
    W(((a,d),(b,d)),[0.18,0.5,0.82],1.0,4.1,5.5)
    W(((a,c),(a,d)),[0.3,0.7],1.0,1.4,3.0); W(((b,d),(b,c)),[0.3,0.7],1.0,1.4,3.0)
    W(((a,c),(b,c)),[0.35,0.65],1.0,1.4,3.0)
    s.band(a,b,c,d,5.45,5.8,mat='trim',off=0.12)
    s.chimney(CU,CV+1.2,6.6,8.4,w=0.8)
    s.steps(((a,d),(b,d)),0.5,w=1.9,top=0.6,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8 m, total 8.4 m from Section 7/photos scale vs footprint; Overture height 4.184313774108887 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
