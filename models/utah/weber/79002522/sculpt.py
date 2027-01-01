#!/usr/bin/env python3
"""New Brigham Hotel (2402--2410 Wall Ave., Ogden).
Evidence: New Brigham Hotel: three-story orange-red brick U-shaped Commercial building, first floor rusticated brick filling U (lobby), recessed double-door entries with plate glass + transoms, beveled corner entrance, 1/1 upper windows with continuous rounded stone belt-course lintels 2nd floor, simple metal cornice around seven facades. Photo p.1 viewed (corner, storefronts, regular upper bays).
MATCH: Nearest 3.5 m, score 36.5, margin 21.3, 810 m2, floors=3 matches; accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="79002522"; NAME='New Brigham Hotel'; GERS="5984f8b0-0d67-4cf7-96b6-56c8d604c96d"
ANG=0; EAVE=11.5; TOTAL=12.4
WALL=[0.64, 0.38, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.97851798, 41.22245664)
FOOTPRINTS=[
 {'gersId': '5984f8b0-0d67-4cf7-96b6-56c8d604c96d', 'version': 4, 'outline': [[-111.9784055, 41.2223676], [-111.9783864, 41.2223674], [-111.9783827, 41.2226769], [-111.978664, 41.2226788], [-111.9786636, 41.2225668], [-111.9786637, 41.2224733], [-111.9786633, 41.2223704], [-111.9784723, 41.2223691], [-111.9784726, 41.2223483], [-111.9784057, 41.2223478], [-111.9784055, 41.2223676]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007f2e1a329efe5bc052d8a08a769c44407ab6fde19dfe5bc02959f388769c444038de78d29dfe5bc08f8939ad809c44407171546ea2fe5bc09ac129bd809c444048f2a66ca2fe5bc07396a3117d9c44401252126da2fe5bc0d9dd4d017a9c4440e8d2646ba2fe5bc09acc1da2769c4440af22484a9ffe5bc00b123697769c44400e428a4b9ffe5bc01d69bae8759c444014eef0329efe5bc035ab88e4759c44407f2e1a329efe5bc052d8a08a769c4440",-111.97851798,41.22245664)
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
    # Stage 5 fix: courtyard lobby roof at one story over the U court (not a
    # mid-height slab), beveled corner entry, storefronts, belt lintels, cornice.
    a,b,c,d = U0+0.4,U1-0.4,V0+0.5,V1-0.5
    s.walls(a,b,c,d,0,4.2)  # rusticated first floor, U filled by lobby
    _orig_box(a,b-9,c+9,d-9,4.2,4.55,mat='roof')  # lobby roof in courtyard
    s.walls(a,b,d-9,d,4.2,11.5); s.walls(a,b,c,c+9,4.2,11.5); s.walls(b-9,b,c+9,d-9,4.2,11.5)
    _orig_box(a-0.25,b+0.25,d-9.25,d+0.25,11.5,12.0,mat='roof')
    _orig_box(a-0.25,b+0.25,c-0.25,c+9.25,11.5,12.0,mat='roof')
    _orig_box(b-9.25,b+0.25,c+8.75,d-8.75,11.5,12.0,mat='roof')
    s.seg((a,d-3.4),(a+3.4,d),0,4.2,'wall',off=0.06)  # beveled corner
    W(((a,d-3.4),(a+3.4,d)),[0.5],1.8,0.2,3.6,'door')
    W(((a,c),(a,d)),[0.18,0.42,0.66,0.88],3.2,0.4,3.7)  # storefronts west
    W(((a,c),(b,c)),[0.25,0.55,0.85],3.2,0.4,3.7)
    for fl in range(2):
        h0=5.1+fl*3.3
        W(((a,d),(b,d)),[0.12+i*0.152 for i in range(6)],1.35,h0,h0+2.2)
        W(((a,c),(b,c)),[0.12+i*0.152 for i in range(6)],1.35,h0,h0+2.2)
        W(((a,c),(a,d)),[0.1+i*0.133 for i in range(7)],1.35,h0,h0+2.2)
        W(((b,d),(b,c)),[0.1+i*0.133 for i in range(7)],1.35,h0,h0+2.2)
        W(((a,c+9),(a,d-9)),[0.25,0.5,0.75],1.3,h0,h0+2.2)  # courtyard inner
    s.band(a,b,c,d,7.3,7.6,mat='trim',off=0.12); s.band(a,b,c,d,10.6,10.9,mat='trim',off=0.12)
    s.band(a,b,c,d,11.05,11.5,mat='trim',off=0.2); s.band(a,b,c,d,3.9,4.25,mat='trim',off=0.12)
    s.brackets(((a,c),(a,d)),11.05,n=14); s.brackets(((a,d),(b,d)),11.05,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.5 m, total 12.4 m from Section 7/photos scale vs footprint; Overture height None floors 3.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
