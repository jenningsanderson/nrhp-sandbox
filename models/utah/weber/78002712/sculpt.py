#!/usr/bin/env python3
"""Farr, Valasco, House (700 Canyon Rd., Ogden).
Evidence: Valasco Farr House (1887): one-story Queen Anne brick cottage, three porches, coloured-glass window insets, turned posts/cornice trim, white shutters. Photo p.1 viewed: front gable with shingled gablet, bay window right, open porch left with turned posts/rail.
MATCH: Nearest 1.8 m, score 38.2, 143 m2; second candidate 42 m2 is outbuilding by size - house-size convergence, accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="78002712"; NAME='Farr, Valasco, House'; GERS="e1506387-6f2f-43dc-b884-6884485f80e0"
ANG=0; EAVE=3.7; TOTAL=7.2
WALL=[0.58, 0.28, 0.22, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96187231, 41.23805914)
FOOTPRINTS=[
 {'gersId': 'e1506387-6f2f-43dc-b884-6884485f80e0', 'version': 3, 'outline': [[-111.9619078, 41.2380967], [-111.9619247, 41.2380965], [-111.9619268, 41.2379632], [-111.9618066, 41.2379627], [-111.9618037, 41.2380768], [-111.9618504, 41.2380766], [-111.9618506, 41.2381003], [-111.9619079, 41.2381003], [-111.9619078, 41.2380967]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001cb1bbe58ffd5bc08ce4e1f3799e4440bced9d2c90fd5bc0626534f2799e444057c96c3590fd5bc065d30094759e4440ed04453d8efd5bc07c15cf8f759e4440ff2a1b318efd5bc0daf7f24c799e444040e9faf48efd5bc0b078454b799e4440d5a8d1f58efd5bc07ad514127a9e4440e61027e68ffd5bc07ad514127a9e44401cb1bbe58ffd5bc08ce4e1f3799e4440",-111.96187231,41.23805914)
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
    # Stage 5 fix: turned-post porch/rail, bay, shingled gablet, white
    # shutters + coloured-glass discs, pulled inside footprint.
    a,b,c,d = U0+0.7,U1-1.6,V0+0.7,V1-0.7
    s.box(a-0.35,b+0.35,c-0.35,d+0.35,0,0.7,mat='trim')
    s.walls(a,b,c,d,0.7,3.7)
    s.roof_gable(a,b,c,d,3.7,6.9,axis='v',over=0.45)
    s.walls(b-3.2,b+0.7,c+1.2,c+6.4,0.7,3.6)  # front gable/bay east
    s.roof_gable(b-3.2,b+0.7,c+1.2,c+6.4,3.6,6.6,axis='u',over=0.45)
    _tri('trim',(b+0.72,c+2.0,3.6),(b+0.72,c+5.6,3.6),(b+0.72,c+3.8,5.9))  # shingled gablet
    W(((b+0.7,c+1.2),(b+0.7,c+6.4)),[0.5],0.8,4.3,5.1,'disc')  # coloured glass
    s.walls(b-0.2,b+1.0,c+7.2,c+10.2,0.7,3.5)  # bay window
    s.roof_hip(b-0.2,b+1.0,c+7.2,c+10.2,3.5,4.4,inset=0.8,over=0.3)
    W(((b+1.0,c+7.2),(b+1.0,c+10.2)),[0.5],1.7,1.3,3.2)
    s.box(b-0.2,b+1.9,d-5.2,d-0.4,0.7,1.1,mat='trim')  # porch
    for v in (d-4.8,d-2.8,d-0.9): s.column(b+1.6,v,1.1,3.35,r=0.13)
    _quad('roof',(b-0.4,d-5.5,3.7),(b-0.4,d-0.1,3.7),(b+2.1,d-0.1,3.35),(b+2.1,d-5.5,3.35))
    s.rail(((b+1.9,d-5.2),(b+1.9,d-0.4)),1.1,2.0,n=8)
    W(((b,d-5.2),(b,d-0.4)),[0.5],1.15,1.1,3.3,'door')
    W(((b+0.7,c+1.2),(b+0.7,c+6.4)),[0.5],1.9,1.3,3.3)
    for v in (c+2.0,c+5.6): s.box(b+0.72,b+0.9,v-0.3,v+0.3,1.3,3.3,mat='trim')  # shutters
    W(((a,d),(a,c)),[0.3,0.65],1.2,1.3,3.3); W(((a,c),(b,c)),[0.4,0.75],1.2,1.3,3.3)
    W(((b,d),(a,d)),[0.4],1.2,1.3,3.3)
    s.band(a,b,c,d,3.35,3.7,mat='trim',off=0.11)
    s.chimney(CU-1,CV+2,5.4,7.2,w=0.7)
    s.steps(((b+1.9,d-5.2),(b+1.9,d-0.4)),0.5,w=1.7,top=1.1,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7 m, total 7.2 m from Section 7/photos scale vs footprint; Overture height 3.044884443283081 floors 2.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
