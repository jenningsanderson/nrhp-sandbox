#!/usr/bin/env python3
"""Ogden Fire Station No. 2 (1585 25th St., Ogden).
Evidence: Ogden Fire Station No.2 (1928): NPS Text/Photos not digitized (placeholder); Utah SHPO nomination form read instead: one-story striated-brick clipped-gable Period Revival bungalow, taller attached garage/service bay on east end with gable facing north street, 11-ft garage door with concrete quoins/trim and 'O.F.D. 2' marker, stepped gable over door, broad north facade, 9-over-6 front windows, awning over entrance. Fenestration from SHPO text.
MATCH: Nearest candidate 22.9 m, score 17.1, 151 m2; no candidate <=25 m with name/address proof in candidate set and trace larger than documented 800 sq ft - assumptive identity, sculpted identity_held, model inset to documented scale.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="100004879"; NAME='Ogden Fire Station No. 2'; GERS="3ec036d8-6db7-48b0-9484-66062f0671f8"
ANG=0; EAVE=3.8; TOTAL=6.6
WALL=[0.62, 0.34, 0.26, 1]; ROOF=[0.48, 0.3, 0.24, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.93754014, 41.21996345)
FOOTPRINTS=[
 {'gersId': '3ec036d8-6db7-48b0-9484-66062f0671f8', 'version': 3, 'outline': [[-111.9375314, 41.2200111], [-111.9376265, 41.2200119], [-111.9376278, 41.2199186], [-111.9375333, 41.2199178], [-111.9375335, 41.2199034], [-111.9374695, 41.2199029], [-111.9374678, 41.2200207], [-111.9375313, 41.2200212], [-111.9375314, 41.2200111]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000477eb38300fc5bc0e5a0df52299c44403a57941202fc5bc08c9d9559299c44408234081802fc5bc01c64ed4a269c44404d9aab8b00fc5bc075673744269c4440e259828c00fc5bc0bda36bcb259c4440d7df1280fffb5bc0d5e539c7259c44406583f178fffb5bc0b57867a3299c44407d1e488300fc5bc09d3699a7299c4440477eb38300fc5bc0e5a0df52299c4440",-111.93754014,41.21996345)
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
    # Stage 5 fix: rescaled to documented ~800 sq ft sub-volume inside trace,
    # regular 9-over-6 windows, clipped gable, stepped garage gable + quoins.
    a,b,c,d = CU-5.5,CU+5.5,CV-3.8,CV+3.8
    s.box(a-0.3,b+0.3,c-0.3,d+0.7,0,0.5,mat='trim')
    s.walls(a,CU+0.5,c,d,0.5,3.3)  # bungalow residence, west
    gambrel(a,CU+0.5,c,d,3.3,4.7,5.7,axis='v')  # clipped-gable profile
    s.walls(CU+0.5,b,c,d+0.4,0.5,4.4)  # taller garage bay, east, gable north
    s.roof_gable(CU+0.5,b,c,d+0.4,4.4,6.4,axis='v',over=0.45)
    for i,(w,h0,h1) in enumerate(((4.6,4.4,5.0),(3.6,5.0,5.6),(2.4,5.6,6.15))):
        s.box(CU+3.0-w/2,CU+3.0+w/2,d+0.35,d+0.62,h0,h1,mat='trim')  # stepped gable
    for u in (CU+0.7,b-0.2):
        for i in range(5): s.box(u-0.28,u+0.28,d+0.32,d+0.58,0.6+i*0.78,1.15+i*0.78,mat='trim')  # quoins
    W(((CU+0.5,d+0.4),(b,d+0.4)),[0.5],3.35,0.5,3.8)  # 11-ft apparatus door
    for u in (CU+1.9,CU+3.0,CU+4.1): s.box(u-0.05,u+0.05,d+0.42,d+0.55,0.5,3.8,mat='trim')
    W(((a,d),(CU+0.5,d)),[0.28,0.74],1.1,1.5,3.0)  # 9-over-6 front windows
    W(((a,d),(CU+0.5,d)),[0.51],1.1,0.5,2.9,'door')
    W(((a,c),(a,d)),[0.3,0.7],1.1,1.5,3.0); W(((b,d),(b,c)),[0.3,0.7],1.1,1.8,3.4)
    W(((a,c),(b,c)),[0.25,0.55,0.85],1.2,1.5,3.1)
    s.band(CU+0.5,b,c,d+0.4,4.05,4.4,mat='trim',off=0.12)
    s.box(CU+1.8,b-1.8,d+0.42,d+0.66,3.95,4.35,mat='trim')  # O.F.D. 2 marker (lettering not modelled)
    s.chimney(a+1.5,CV+1,4.4,6.2,w=0.7)
    s.box(a+2.3,a+4.3,d,d+0.95,2.95,3.18,mat='roof')  # entrance awning
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8 m, total 6.6 m from Section 7/photos scale vs footprint; Overture height 3.504549264907837 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
