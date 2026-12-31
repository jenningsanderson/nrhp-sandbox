#!/usr/bin/env python3
"""Becker, Gustav, House (2408 Van Buren Ave., Ogden).
Evidence: Gustav Becker House: Wright 'Fireproof House' adaptation, burnt-plum brick with indented off-white mortar, concrete string course/lintels/caps, red clay pantile roof, perforated eaves/trellises, entrance under brick arch with porte-cochere/trellis, leaded glass, freestanding trellises to garage/south. Photo p.1 viewed: low broad hip roof, deep perforated eaves, brick piers + pergola front.
MATCH: Nearest 11.1 m, score 28.9, 255 m2, margin 24.1; assumptive identity - sculpted identity_held.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="77001327"; NAME='Becker, Gustav, House'; GERS="265c0378-2864-4705-a10a-03287a5f54b7"
ANG=0; EAVE=6.4; TOTAL=8.8
WALL=[0.44, 0.3, 0.34, 1]; ROOF=[0.62, 0.34, 0.26, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.95053058, 41.22218774)
FOOTPRINTS=[
 {'gersId': '265c0378-2864-4705-a10a-03287a5f54b7', 'version': 3, 'outline': [[-111.9505021, 41.2222688], [-111.950502, 41.2222771], [-111.9505813, 41.2222774], [-111.9505813, 41.2222693], [-111.9506043, 41.2222694], [-111.9506044, 41.2222544], [-111.950615, 41.2222544], [-111.9506158, 41.2221269], [-111.9506105, 41.2221269], [-111.9506106, 41.2221107], [-111.9505893, 41.2221106], [-111.9505894, 41.2221025], [-111.9505092, 41.2221022], [-111.9505091, 41.2221102], [-111.9504876, 41.2221101], [-111.9504875, 41.2221262], [-111.950472, 41.2221261], [-111.9504721, 41.2221139], [-111.950439, 41.2221138], [-111.9504382, 41.2222403], [-111.9504756, 41.2222405], [-111.9504756, 41.2222526], [-111.950481, 41.2222526], [-111.9504809, 41.2222688], [-111.9505021, 41.2222688]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000e091c206d5fc5bc0e975d54d739c444016325706d5fc5bc02a937593739c44401becf252d6fc5bc0e9d1f995739c44401becf252d6fc5bc0d1330752739c4440f7fb6ab3d6fc5bc066f3dd52739c4440c25bd6b3d6fc5bc030b209d5729c444092054ce0d6fc5bc030b209d5729c4440e503a7e3d6fc5bc0eb877da76e9c4440fd2e6ccdd6fc5bc0eb877da76e9c4440c88ed7cdd6fc5bc0bc4b981f6e9c44405ddb8074d6fc5bc0278cc11e6e9c4440273bec74d6fc5bc00feeceda6d9c444004238a24d5fc5bc051af4ad86d9c44403ac31e24d5fc5bc0d48d661b6e9c44403a50f1c9d4fc5bc03fce8f1a6e9c44406ff085c9d4fc5bc0d94a9ea16e9c4440e1f08288d4fc5bc0448bc7a06e9c4440ab50ee88d4fc5bc0563e703a6e9c4440f37519fed3fc5bc0c27e99396e9c44409f77befad3fc5bc0372dc25e729c444058699c97d4fc5bc060ac6f60729c444058699c97d4fc5bc0b939f0c5729c44400a9e42aed4fc5bc0b939f0c5729c4440403ed7add4fc5bc0e975d54d739c4440e091c206d5fc5bc0e975d54d739c4440",-111.95053058,41.22218774)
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
    # Stage 5 fix: perforated eave, porte-cochere/trellis piers + slats,
    # grouped leaded bays per floor.
    a,b,c,d = U0+0.6,U1-2.8,V0+0.8,V1-0.8
    s.box(a-0.35,b+2.7,c-0.35,d+0.35,0,0.6,mat='trim')
    s.walls(a,b,c,d,0.6,6.4)
    s.roof_hip(a,b,c,d,6.4,8.8,inset=3.4,over=1.0)
    for v in (c+1.6,c+5.2,CV,d-5.2,d-1.6): s.box(b+1.9,b+2.6,v-0.35,v+0.35,0.6,3.5,mat='wall')
    for i in range(9):
        v=c+1.2+i*1.95; s.box(b-0.2,b+2.7,v-0.11,v+0.11,3.5,3.72,mat='trim')
    for u in (b+0.4,b+1.5,b+2.55): s.box(u-0.11,u+0.11,c+1.0,d-1.0,3.72,3.92,mat='wall')
    for u in (a+2.0,a+5.5,a+9.0): s.box(u-0.32,u+0.32,c-0.75,c-0.1,0.6,3.1,mat='wall')
    for i in range(6):
        u=a+1.4+i*1.7; s.box(u-0.1,u+0.1,c-0.85,c+0.1,3.1,3.32,mat='trim')
    W(((b,c),(b,d)),[0.5],1.5,0.6,3.3,'arch')
    for h0,h1 in ((1.4,3.25),(4.3,5.95)):
        W(((b,c),(b,d)),[0.2,0.8],1.7,h0,h1)
        if h0>4: W(((b,c),(b,d)),[0.5],1.5,h0,h1)
        W(((a,d),(a,c)),[0.25,0.55,0.82],1.4,h0,h1)
        W(((a,c),(b,c)),[0.3,0.65],1.4,h0,h1); W(((b,d),(a,d)),[0.3,0.65],1.4,h0,h1)
    s.band(a,b,c,d,3.55,3.9,mat='trim',off=0.13); s.band(a,b,c,d,6.0,6.4,mat='trim',off=0.16)
    for i in range(9):
        W(((b,c),(b,d)),[0.07+i*0.1075],0.42,6.05,6.37,'disc'); W(((a,d),(a,c)),[0.07+i*0.1075],0.42,6.05,6.37,'disc')
    s.brackets(((b,c),(b,d)),6.35,n=10); s.brackets(((a,d),(a,c)),6.35,n=10)
    s.chimney(CU-1.4,CV,7.3,8.8,w=0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m, total 8.8 m from Section 7/photos scale vs footprint; Overture height 6.4491705894470215 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
