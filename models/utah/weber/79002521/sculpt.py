#!/usr/bin/env python3
"""Maguire, Don, Duplex (549-551 25th St., Ogden).
Evidence: Don Maguire Duplex: 2.5-story bilaterally symmetrical duplex, two extended front wings with front porch between, red sandstone foundation, red brick, rusticated stone arch/belt courses, large front picture windows, fancy turned porch posts/spindles/brackets, truncated hip roof with gabled/hipped extensions, four corbeled brick chimneys, dormers. Photo p.1 viewed (north front).
MATCH: Nearest 4.9 m, score 35.1, margin 6.4, 254 m2; accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="79002521"; NAME='Maguire, Don, Duplex'; GERS="b3308c21-a28e-46d8-8d06-72c8061bcbde"
ANG=0; EAVE=7.2; TOTAL=10.2
WALL=[0.58, 0.28, 0.22, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96301569, 41.22016421)
FOOTPRINTS=[
 {'gersId': 'b3308c21-a28e-46d8-8d06-72c8061bcbde', 'version': 3, 'outline': [[-111.9629627, 41.2201402], [-111.9629866, 41.2201406], [-111.9629864, 41.2201456], [-111.9629973, 41.2201458], [-111.9629969, 41.220161], [-111.962986, 41.2201608], [-111.9629846, 41.2202157], [-111.9629347, 41.220215], [-111.9629321, 41.2203152], [-111.9630838, 41.2203175], [-111.9630855, 41.2201823], [-111.9630857, 41.2201721], [-111.9630858, 41.2201623], [-111.9630702, 41.2201622], [-111.9630705, 41.2201425], [-111.9630642, 41.2201425], [-111.9630649, 41.2200882], [-111.962986, 41.2200874], [-111.9629858, 41.2200938], [-111.962964, 41.2200935], [-111.9629627, 41.2201402]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000025f14d2ea1fd5bc078c4d78d2d9c44401e5f8c92a1fd5bc0cbc232912d9c44408a9fb591a1fd5bc0dd2d24bb2d9c4440b9686dbfa1fd5bc006add1bc2d9c44408fe9bfbda1fd5bc0656d533c2e9c444060200890a1fd5bc03ceea53a2e9c44404ee3288aa1fd5bc06ac82e07309c4440c02bddb8a0fd5bc0598b4f01309c44403171f5ada0fd5bc0e667d949339c4440ad133c2aa3fd5bc0459e245d339c44401e705d31a3fd5bc03bd400ef2e9c4440b22f3432a3fd5bc0ee7e70992e9c44407d8f9f32a3fd5bc0f4273b472e9c4440243031f1a2fd5bc05f6864462e9c4440834f73f2a2fd5bc0d7fa22a12d9c4440b3bc06d8a2fd5bc0d7fa22a12d9c44403c5bf6daa2fd5bc0259ea2d92b9c444060200890a1fd5bc07ea1ecd22b9c4440cb60318fa1fd5bc0b4869c082c9c44406ccec133a1fd5bc0f54718062c9c444025f14d2ea1fd5bc078c4d78d2d9c4440",-111.96301569,41.22016421)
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
    # Stage 5 fix: bilateral symmetry, twin wings + central porch, picture
    # windows, dormers, per-floor side windows.
    a,b,c,d = U0+0.5,U1-0.5,V0+1.2,V1-0.6
    s.box(a-0.35,b+0.35,c-0.35,d+0.35,0,0.9,mat='trim')
    s.walls(a,b,c,d-3.2,0.9,7.2)
    s.roof_hip(a,b,c,d-3.2,7.2,10.0,inset=3.6,over=0.55)
    s.box(a-0.2,b+0.2,c+2.2,d-5.4,9.55,10.05,mat='roof')
    for u0,u1 in ((a,a+4.4),(b-4.4,b)):
        s.walls(u0,u1,d-3.2,d+0.4,0.9,7.2); s.roof_gable(u0,u1,d-3.2,d+0.4,7.2,9.6,axis='v',over=0.5)
        _tri('trim',(u0,d+0.42,7.2),(u1,d+0.42,7.2),((u0+u1)/2,d+0.42,9.6))
    s.box(a+4.4,b-4.4,d-3.2,d+0.4,0.9,1.3,mat='trim')
    for u in (a+4.8,CU-1.2,CU+1.2,b-4.8): s.column(u,d+0.1,1.3,4.0,r=0.13)
    s.box(a+4.2,b-4.2,d-3.4,d+0.6,4.0,4.4,mat='roof')
    s.rail(((a+4.4,d+0.4),(b-4.4,d+0.4)),1.3,2.2,n=9)
    W(((a+4.4,d-3.2),(b-4.4,d-3.2)),[0.28,0.72],1.15,1.3,4.0,'door')
    W(((a,d+0.4),(a+4.4,d+0.4)),[0.5],2.5,1.6,4.1); W(((b-4.4,d+0.4),(b,d+0.4)),[0.5],2.5,1.6,4.1)
    W(((a,d+0.4),(a+4.4,d+0.4)),[0.5],1.4,4.8,6.7,'arch'); W(((b-4.4,d+0.4),(b,d+0.4)),[0.5],1.4,4.8,6.7,'arch')
    W(((a,d),(b,d)),[0.5],1.3,4.8,6.7)
    for h0,h1 in ((1.7,3.9),(4.7,6.7)):
        W(((a,c),(a,d)),[0.25,0.55,0.85],1.2,h0,h1); W(((b,d),(b,c)),[0.15,0.45,0.75],1.2,h0,h1)
        W(((a,c),(b,c)),[0.3,0.7],1.2,h0,h1)
    s.dormer(CU-2.2,d-4.6,'N',7.5,w=1.3,h=1.4,depth=1.3); s.dormer(CU+2.2,d-4.6,'N',7.5,w=1.3,h=1.4,depth=1.3)
    s.dormer(CU-2.2,c+4.6,'S',7.5,w=1.3,h=1.4,depth=1.3); s.dormer(CU+2.2,c+4.6,'S',7.5,w=1.3,h=1.4,depth=1.3)
    s.band(a,b,c,d,4.35,4.7,mat='trim',off=0.11); s.band(a,b,c,d,6.85,7.2,mat='trim',off=0.12)
    for u,v in ((a+2.2,CV+3),(b-2.2,CV+3),(a+2.2,CV-4),(b-2.2,CV-4)): s.chimney(u,v,8.3,10.2,w=0.8)
    s.steps(((a+4.4,d+0.4),(b-4.4,d+0.4)),0.5,w=2.4,top=1.3,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m, total 10.2 m from Section 7/photos scale vs footprint; Overture height 6.25412654876709 floors 2.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
