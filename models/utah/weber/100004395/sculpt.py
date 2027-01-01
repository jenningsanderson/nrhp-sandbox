#!/usr/bin/env python3
"""Weber County Main Library (2464 Jefferson Ave., Ogden).
Evidence: Weber County Main Library: two-story rectangular 230x80 ft, New Formalism/Brutalism, pale brown stacked-bond brick, raised plinth, entrance toward north end of west side, symmetrical about N-S axis, concrete/brick/glass/bronze. NPS Photos PDF not digitized; Text PDF Section 7 read, form inferred from text (labelled inference for fenestration rhythm).
MATCH: Named 'Weber County Library', point-in, score 112.2; accepted. Trace 32x76 m slightly oversize vs documented 24x70 m - model inset to documented size.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="100004395"; NAME='Weber County Main Library'; GERS="44b3098b-6986-4461-94f8-595cc9af3729"
ANG=0; EAVE=9; TOTAL=10
WALL=[0.7, 0.58, 0.46, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.96440708, 41.22114134)
FOOTPRINTS=[
 {'gersId': '44b3098b-6986-4461-94f8-595cc9af3729', 'version': 4, 'outline': [[-111.9641808, 41.2214658], [-111.964544, 41.221471], [-111.9645508, 41.2212047], [-111.9645614, 41.2207852], [-111.9641984, 41.22078], [-111.9641808, 41.2214658]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000097db6223b5fd5bc05b17c8fd589c444065e3c116bbfd5bc097016729599c444029554733bbfd5bc05a1c846f509c4440f9febc5fbbfd5bc06db87eb0429c4440c1b6346db5fd5bc031cedf84429c444097db6223b5fd5bc05b17c8fd589c4440",-111.96440708,41.22114134)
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
    # Stage 5 fix: documented 24x70 m inset, single-slab flat roof (no notch),
    # raised plinth, north-end west entrance, regular two-story 8-bay fenestration.
    a,b,c,d = CU-12,CU+12,CV-35,CV+35
    _orig_box(a-0.6,b+0.6,c-0.6,d+0.6,0,1.0,mat='trim')  # raised plinth
    s.walls(a,b,c,d,1.0,8.8)
    _orig_box(a-0.25,b+0.25,c-0.25,d+0.25,8.8,9.4,mat='roof')  # flat roof, one slab
    s.band(a,b,c,d,8.35,8.8,mat='trim',off=0.12); s.band(a,b,c,d,4.75,5.15,mat='trim',off=0.1)
    s.walls(a-1.4,a,d-16,d-4,1.0,6.2)  # west entrance projection, north end
    _orig_box(a-1.65,a+0.2,d-16.3,d-3.7,6.2,6.65,mat='roof')
    W(((a-1.4,d-16),(a-1.4,d-4)),[0.5],7.0,1.2,5.7)
    for i in range(8):  # eight bays, narrow vertical window bands, two stories
        t=(i+0.5)/8
        for h0,h1 in ((1.9,4.4),(5.4,7.9)):
            W(((a,c),(a,d)),[t],1.8,h0,h1); W(((b,d),(b,c)),[1-t],1.8,h0,h1)
    for i in range(9):
        v=c+i*(d-c)/8
        s.box(a-0.22,a+0.08,v-0.3,v+0.3,1.0,8.8,mat='trim'); s.box(b-0.08,b+0.22,v-0.3,v+0.3,1.0,8.8,mat='trim')
    for h0,h1 in ((1.9,4.4),(5.4,7.9)):
        W(((a,c),(b,c)),[0.25,0.5,0.75],3.0,h0,h1); W(((b,d),(a,d)),[0.25,0.5,0.75],3.0,h0,h1)
    s.steps(((a-1.4,d-16),(a-1.4,d-4)),0.5,w=7.0,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9 m, total 10 m from Section 7/photos scale vs footprint; Overture height 6.215288162231445 floors 3.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
