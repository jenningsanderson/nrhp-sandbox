#!/usr/bin/env python3
"""Ben Lomond Hotel Garage (455 25th St., Ogden).
Evidence: Ben Lomond Hotel Garage (1929): 148 ft on 25th St x 264 ft on Ogden Ave; north 25th St facade + part west single-story Spanish Colonial Revival cast concrete, flat roofs, highly ornamented; remainder west 2-3 story Commercial brick with ornamented concrete beam, flat-and-bow roofs, wood-framed roof monitors. Photos PDF not digitized; Section 7 read.
MATCH: Point-in-footprint, score 90.0, 2241 m2 L-shaped trace; accepted, model follows L trace sub-volumes, not filled rectangle.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="12000591"; NAME='Ben Lomond Hotel Garage'; GERS="b0d1e4f6-7d29-48c8-abed-e695d7f24d4a"
ANG=0; EAVE=10; TOTAL=11
WALL=[0.74, 0.62, 0.5, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96919992, 41.22237592)
FOOTPRINTS=[
 {'gersId': 'b0d1e4f6-7d29-48c8-abed-e695d7f24d4a', 'version': 1, 'outline': [[-111.9690694, 41.2225664], [-111.9695749, 41.2225729], [-111.9695912, 41.2220534], [-111.9693717, 41.2220486], [-111.9693028, 41.2220477], [-111.9692982, 41.2222848], [-111.969276, 41.222284], [-111.9692725, 41.2223428], [-111.9689138, 41.2223335], [-111.9689053, 41.2225681], [-111.9689792, 41.2225681], [-111.9689769, 41.2226069], [-111.9690671, 41.2226098], [-111.9690694, 41.2225664]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000007a23a93b05fe5bc01f98480e7d9c444070a1e1830dfe5bc0ea3ccf447d9c4440529f3fc80dfe5bc0997bed3e6c9c4440bf4a992f0afe5bc0b18fa9166c9c4440f57a9c0e09fe5bc075d31c0f6c9c4440964451fb08fe5bc0ee320dd4739c44400d33349e08fe5bc0483657cd739c4440611a868f08fe5bc0234097ba759c444028e906af02fe5bc011a7936c759c4440f31a608b02fe5bc001518b1c7d9c444046a055c103fe5bc001518b1c7d9c44401605b0b703fe5bc096ae05627e9c44404b88033205fe5bc07262597a7e9c44407a23a93b05fe5bc01f98480e7d9c4440",-111.96919992,41.22237592)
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
    # Stage 5 fix: single-story cast-concrete (trim) Spanish Revival north/west
    # front vs 2-3 story brick sections, bow roof, larger roof monitors.
    a,b,c,d = U0+0.4,U1-0.4,V0+0.4,V1-0.4
    s.walls(a,b,d-13,d,0,4.6,mat='trim')
    _orig_box(a-0.3,b+0.3,d-13.3,d+0.3,4.6,5.1,mat='roof')
    s.walls(a,a+24,c,d-13,0,10.0)
    for (ua,ub,ha,hb) in ((a-0.35,a+6,10.0,10.75),(a+6,a+12,10.75,11.0),(a+12,a+18,11.0,10.75),(a+18,a+24.35,10.75,10.0)):
        _quad('roof',(ua,c-0.35,ha),(ua,d-12.65,ha),(ub,d-12.65,hb),(ub,c-0.35,hb))
    s.walls(a+24,b,CV+0.7,d-13,0,7.0)
    _orig_box(a+23.7,b+0.3,CV+0.4,d-12.7,7.0,7.45,mat='roof')
    for u in (a+27,a+38):
        s.walls(u,u+5,CV+3,CV+8,7.45,9.1,mat='trim')
        s.roof_gable(u,u+5,CV+3,CV+8,9.1,10.0,axis='u',over=0.2)
        W(((u,CV+3),(u+5,CV+3)),[0.25,0.5,0.75],0.9,7.8,8.9)
    for i in range(8): W(((a,d),(b,d)),[0.07+i*0.123],2.7,0.6,3.8,'arch')
    for i in range(9):
        u=a+2+i*6.2; s.box(u-0.35,u+0.35,d-0.15,d+0.32,0,4.6,mat='wall')
        if i<8: W(((a,d),(b,d)),[0.07+i*0.123+0.061],0.85,3.95,4.5,'disc')
    for u in (a+8,a+24,a+40): s.box(u-2.2,u+2.2,d-0.2,d+0.35,5.1,5.85,mat='trim')
    for fl in range(3):
        h0=1.0+fl*3.1
        W(((a,c),(a,d-13)),[0.1+i*0.16 for i in range(6)],1.8,h0,h0+2.1)
        W(((a,c),(a+24,c)),[0.15,0.38,0.62,0.85],1.8,h0,h0+2.1)
    for fl in range(2):
        h0=1.0+fl*3.1
        W(((a+24,CV+0.7),(b,CV+0.7)),[0.18,0.42,0.66,0.88],2.2,h0,h0+2.1)
        W(((b,d-13),(b,CV+0.7)),[0.3,0.7],2.0,h0,h0+2.1)
    s.band(a,b,d-13,d,4.1,4.6,mat='wall',off=0.16); s.band(a,a+24,c,d-13,9.4,10.0,mat='trim',off=0.14)
    s.band(a+24,b,CV+0.7,d-13,6.5,7.0,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10 m, total 11 m from Section 7/photos scale vs footprint; Overture height None floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
