#!/usr/bin/env python3
"""Bertha Eccles Community Art Center (2580 Jefferson Ave., Ogden).
Evidence: Bertha Eccles Community Art Center (1893): Victorian red brick/red sandstone, steep metal-shingle roofs, turrets with finials, large porch from west front around north side, leaded-glass windows. Photo p.1 viewed: round corner tower with conical cap, smaller turret, steep cross gables, wraparound porch.
MATCH: Named 'Eccles Community Art Center' 21.1 m, score 41.0, margin 36.1; accepted (point offset, name+size convergence).
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="71000865"; NAME='Bertha Eccles Community Art Center'; GERS="28a4856e-3f82-42b5-8f15-b4b553c16cd6"
ANG=0; EAVE=8.5; TOTAL=14
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96447660, 41.21877980)
FOOTPRINTS=[
 {'gersId': '28a4856e-3f82-42b5-8f15-b4b553c16cd6', 'version': 2, 'outline': [[-111.9643636, 41.2188172], [-111.964362, 41.2188628], [-111.9644405, 41.218864], [-111.9644406, 41.2188607], [-111.9645708, 41.2188628], [-111.9645723, 41.2188108], [-111.9646106, 41.2188114], [-111.9646116, 41.2187749], [-111.9645773, 41.2187744], [-111.9645786, 41.218725], [-111.9645395, 41.2187244], [-111.9645393, 41.2187293], [-111.9644671, 41.2187282], [-111.9644676, 41.2187097], [-111.9643677, 41.2187081], [-111.9643671, 41.218728], [-111.9643525, 41.2187277], [-111.9643501, 41.218817], [-111.9643636, 41.2188172]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000fbdc1a22b8fd5bc0b1e6b633029c444054e0641bb8fd5bc0ce273cb2039c4440069ca564b9fd5bc0c9224dbc039c4440d1fb1065b9fd5bc099709ea0039c44404d2b2a87bbfd5bc0ce273cb2039c444029c8748dbbfd5bc07c0107fe019c4440ff17192ebcfd5bc0f97e0f03029c4440e7d54a32bcfd5bc0c457e0d0009c4440b27d6da2bbfd5bc0dc99aecc009c4440f95ae1a7bbfd5bc0a7e8482eff9b4440d00ce203bbfd5bc02a6b4029ff9b44403b4d0b03bbfd5bc0a7165b52ff9b4440592437d4b9fd5bc042db2049ff9b44404e0350d6b9fd5bc0b368f0adfe9b444066344d33b8fd5bc0666f84a0fe9b4440a8f5c830b8fd5bc0185c7347ff9b444037548cf3b7fd5bc05a1def44ff9b44403d597be9b7fd5bc088670932029c4440fbdc1a22b8fd5bc0b1e6b633029c4440",-111.96447660,41.21877980)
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
    # Stage 5 fix: per-floor windows, porch posts/rail/pitched roofs inside
    # footprint, finials capped, sandstone corner trim.
    a,b,c,d = U0+1.8,U1-0.6,V0+0.8,V1-1.6
    s.box(a-0.4,b+0.4,c-0.4,d+0.4,0,0.9,mat='trim')
    s.walls(a,b,c,d,0.9,8.5)
    s.roof_hip(a,b,c,d,8.5,12.6,inset=4.5,over=0.55)
    s.roof_gable(a+2,a+10,c+1,d-1,8.5,12.2,axis='v',over=0.4)
    s.cyl(a+1.6,c+2.2,2.5,0.9,10.6,seg=14); s.cone(a+1.6,c+2.2,3.0,10.6,13.6,seg=14)
    s.cyl(a+4.5,d-1.2,1.5,0.9,9.8,seg=12); s.cone(a+4.5,d-1.2,1.85,9.8,12.4,seg=12)
    s.cyl(a+1.6,c+2.2,0.14,13.5,14.0,mat='trim',seg=8); s.cyl(a+4.5,d-1.2,0.12,12.3,12.9,mat='trim',seg=8)
    s.box(a-2.2,a+0.2,c+1.0,d-0.5,0.9,1.35,mat='trim')
    for v in (c+1.4,c+4.2,CV,d-3.4,d-0.9): s.column(a-1.9,v,1.35,4.3,r=0.14)
    _quad('roof',(a-2.4,c+0.65,4.85),(a-2.4,d-0.15,4.85),(a+0.3,d-0.15,4.3),(a+0.3,c+0.65,4.3))
    s.rail(((a-2.2,c+1.0),(a-2.2,d-0.5)),1.35,2.3,n=12)
    s.box(a-2.2,b-3,d-0.5,d+1.7,0.9,1.35,mat='trim')
    for u in (a+1,CU-2,CU+2,b-3.6): s.column(u,d+1.4,1.35,4.3,r=0.14)
    _quad('roof',(a-2.55,d-0.7,4.3),(b-2.65,d-0.7,4.3),(b-2.65,d+2.05,4.85),(a-2.55,d+2.05,4.85))
    s.rail(((a-2.2,d+1.7),(b-3,d+1.7)),1.35,2.3,n=14)
    W(((a,c),(a,d)),[0.5],1.4,1.35,4.2,'door')
    for h0,h1,k in ((1.9,4.0,'rect'),(5.1,7.5,'arch')):
        W(((a,c),(a,d)),[0.2,0.8],1.3,h0,h1,k); W(((a,d),(b,d)),[0.3,0.6,0.85],1.3,h0,h1,k)
        W(((b,d),(b,c)),[0.3,0.65],1.3,h0,h1,k); W(((a,c),(b,c)),[0.35,0.7],1.3,h0,h1,k)
    s.band(a,b,c,d,8.0,8.5,mat='trim',off=0.13); s.band(a,b,c,d,4.6,4.95,mat='trim',off=0.1)
    for u,v in ((a,c),(b,c),(b,d)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.9,8.5,mat='trim')
    s.chimney(b-3,CV+2,10.2,13.2,w=0.85)
    s.steps(((a-2.2,c+1.0),(a-2.2,d-0.5)),0.5,w=2.2,top=1.35,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5 m, total 14 m from Section 7/photos scale vs footprint; Overture height 4.8250250816345215 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
