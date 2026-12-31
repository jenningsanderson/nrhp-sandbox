#!/usr/bin/env python3
"""Eccles Building (385 24th St., Ogden).
Evidence: Eccles Building (1913): eight-story steel-frame Commercial Style, tripartite 2-story base + 5-story center + 1-story cap, heavy projecting cornice with cartouches/dentils/modillions, terra-cotta top lintels, Chicago windows (wide center + narrow sash), brick spandrels recessed behind piers. Photo p.1 viewed (8 stories, dense regular bays, columned base). Secondary: extant as Hampton Inn/Eccles Bank Building, 385 24th St.
MATCH: Nearest 2.2 m, score 50.6, but candidate named 'First Security Bank building' with height 45 m/13 floors contradicting documented 8 stories - name/height mismatch flagged, model built to documented 8 stories on chosen trace; identity_held.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="82004187"; NAME='Eccles Building'; GERS="3b5049c2-3823-4448-a4d4-947a45452c6b"
ANG=0; EAVE=27; TOTAL=28.2
WALL=[0.72, 0.6, 0.48, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96995105, 41.22251581)
FOOTPRINTS=[
 {'gersId': '3b5049c2-3823-4448-a4d4-947a45452c6b', 'version': 1, 'outline': [[-111.9702099, 41.2226253], [-111.970213, 41.2224836], [-111.9700753, 41.2224819], [-111.9699745, 41.2224807], [-111.9698788, 41.2224795], [-111.9697974, 41.2224785], [-111.9697313, 41.2224776], [-111.9697282, 41.2226194], [-111.9702099, 41.2226253]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000059b043eb17fe5bc08f615ffc7e9c4440dc4944f817fe5bc0bbf2b4577a9c4440130ab6b615fe5bc0d93972497a9c44400eddec0f14fe5bc0df3e613f7a9c44405cc5877e12fe5bc0e54350357a9c4440bc2f1d2911fe5bc015c8ec2c7a9c444016dade1310fe5bc0d90b60257a9c44409340de0610fe5bc0423ae1ca7e9c444059b043eb17fe5bc08f615ffc7e9c4440",-111.96995105,41.22251581)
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
    # Stage 5 fix: tripartite base/center/cap, projecting cornice + dentils,
    # cartouche discs, Chicago windows kept regular. Identity still unproven
    # (trace named First Security Bank, 45 m/13 floors vs documented 8 stories).
    a,b,c,d = U0+0.3,U1-0.3,V0+0.3,V1-0.3
    s.walls(a,b,c,d,0,6.7,mat='trim'); s.walls(a,b,c,d,6.7,23.85); s.walls(a,b,c,d,23.85,27.0,mat='trim')
    _orig_box(a-0.7,b+0.7,c-0.7,d+0.7,27.0,27.7,mat='trim')  # heavy projecting cornice
    for fl in range(8):
        h0=1.0+fl*3.25
        W(((a,c),(b,c)),[0.07+i*0.1075 for i in range(9)],2.5,h0,h0+2.3)
        W(((a,d),(b,d)),[0.07+i*0.1075 for i in range(9)],2.5,h0,h0+2.3)
        W(((a,c),(a,d)),[0.16,0.5,0.84],2.2,h0,h0+2.3)
        W(((b,d),(b,c)),[0.16,0.5,0.84],2.2,h0,h0+2.3)
    W(((a,c),(b,c)),[0.5],2.6,0.2,3.6,'door')
    s.band(a,b,c,d,6.7,7.15,mat='trim',off=0.18); s.band(a,b,c,d,23.4,23.85,mat='trim',off=0.18)
    s.band(a,b,c,d,26.3,27.0,mat='wall',off=0.2)
    for i in range(10):
        u=a+1.0+i*4.25
        s.box(u-0.32,u+0.32,c-0.3,c+0.12,0,27.0,mat='wall'); s.box(u-0.32,u+0.32,d-0.12,d+0.3,0,27.0,mat='wall')
        if i<9: W(((a,c),(b,c)),[(u+2.12-a)/(b-a)],0.8,25.9,26.7,'disc')  # cartouches
    s.brackets(((a,c),(b,c)),26.3,n=24); s.brackets(((b,d),(a,d)),26.3,n=24)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 27 m, total 28.2 m from Section 7/photos scale vs footprint; Overture height 45.0 floors 13.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
