#!/usr/bin/env python3
"""Patton, Augustus B., House (1506 24th St., Ogden).
Evidence: Augustus B. Patton House (1891): 2.5-story Shingle Style, frame sheathed roof-to-foundation in wood shingles, steeply pitched multi-planed east-west cross gable sweeping to first floor west, eaves close to walls, grouped windows, one-story veranda wrapping SW corner, three-part bays. Photo p.1 viewed (steep shingled gable, veranda, grouped windows).
MATCH: Nearest 24.1 m, score 15.9, 217 m2 house-size; no name/address proof in candidates - assumptive identity, sculpted identity_held.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="82004189"; NAME='Patton, Augustus B., House'; GERS="e3d5e530-2dac-4763-892a-8c78658f4d37"
ANG=0; EAVE=6.0; TOTAL=11
WALL=[0.44, 0.36, 0.3, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-111.93975952, 41.22267620)
FOOTPRINTS=[
 {'gersId': 'e3d5e530-2dac-4763-892a-8c78658f4d37', 'version': 3, 'outline': [[-111.9396885, 41.22276], [-111.9398274, 41.2227615], [-111.9398305, 41.2225924], [-111.9396917, 41.2225909], [-111.9396885, 41.22276]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000059fb3bdb23fc5bc0b16d5166839c44409fb8d22126fc5bc069a7e672839c44402252d32e26fc5bc0492b63e87d9c4440a6f4a7e823fc5bc090f1cddb7d9c444059fb3bdb23fc5bc0b16d5166839c4440",-111.93975952,41.22267620)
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
    # Stage 5 fix: grouped windows, three-part bay, veranda posts/rail wrap,
    # darker shingle palette, per-floor windows.
    a,b,c,d = U0+0.5,U1-0.5,V0+0.7,V1-0.7
    s.box(a-0.35,b+0.35,c-0.35,d+0.35,0,0.7,mat='trim')
    s.walls(a,b,c,d,0.7,6.0)
    s.roof_gable(a,b,c,d,6.0,10.6,axis='u',over=0.45)
    s.walls(CU-3.2,CU+3.2,c-0.6,c+5.0,0.7,5.8)
    s.roof_gable(CU-3.2,CU+3.2,c-0.6,c+5.0,5.8,9.8,axis='v',over=0.45)
    _quad('roof',(a-0.4,c-0.4,3.2),(a+4.9,c-0.4,3.2),(a+4.9,d+0.4,6.2),(a-0.4,d+0.4,6.2))  # roof sweeping low west
    s.walls(a+6.2,a+9.4,c-0.7,c+1.2,0.7,5.6)  # three-part bay
    s.roof_hip(a+6.2,a+9.4,c-0.7,c+1.2,5.6,6.5,inset=0.9,over=0.3)
    s.box(a-0.4,CU+3.4,c-2.0,c+0.2,0.7,1.1,mat='trim')  # veranda SW
    for u in (a-0.1,a+2.4,CU-1,CU+3.0): s.column(u,c-1.7,1.1,3.5,r=0.14)
    s.box(a-0.6,CU+3.6,c-2.2,c+0.4,3.5,3.9,mat='roof')
    s.rail(((a-0.4,c-2.0),(CU+3.4,c-2.0)),1.1,2.0,n=10)
    s.box(a-1.8,a-0.2,c-2.0,c+5.0,0.7,1.1,mat='trim')  # veranda wrap west
    for v in (c-1.6,c+1.5,c+4.6): s.column(a-1.5,v,1.1,3.5,r=0.14)
    s.box(a-2.0,a+0.1,c-2.2,c+5.2,3.5,3.9,mat='roof')
    W(((CU-3.2,c-0.6),(CU+3.2,c-0.6)),[0.5],1.25,1.1,3.5,'door')
    for h0,h1 in ((1.5,3.5),(4.2,5.7)):
        for t in (0.13,0.19,0.25,0.78,0.84,0.90): W(((a,c),(b,c)),[t],0.72,h0,h1)  # grouped
        W(((a+6.2,c-0.7),(a+9.4,c-0.7)),[0.22,0.5,0.78],0.8,h0,h1)
        W(((a,c),(a,d)),[0.3,0.65],1.3,h0,h1); W(((b,d),(b,c)),[0.35,0.7],1.3,h0,h1)
        W(((a,d),(b,d)),[0.35,0.7],1.3,h0,h1)
    W(((CU-3.2,c-0.6),(CU+3.2,c-0.6)),[0.5],1.6,6.4,8.2)
    s.band(a,b,c,d,5.65,6.0,mat='trim',off=0.1); s.band(a,b,c,d,3.7,3.95,mat='trim',off=0.09)
    s.chimney(b-2.4,CV+2,8.4,11.0,w=0.8)
    s.steps(((a-0.4,c-2.0),(CU+3.4,c-2.0)),0.5,w=2.2,top=1.1,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m, total 11 m from Section 7/photos scale vs footprint; Overture height 6.2203168869018555 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
