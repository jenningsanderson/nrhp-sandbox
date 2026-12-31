#!/usr/bin/env python3
"""Dumke, John F., and Lillia, House (1607 Kiesel Ave., Ogden).
Evidence: Dumke House: brick/shingle Arts & Crafts bungalow, extended overhanging parasol roof with projecting rafters, long low shed dormer across east (primary) facade, prominent projecting gable at right of front facade over entrance porch, ridge parallel to street. Photo p.1 viewed (east front).
MATCH: Nearest candidate 7.3 m, score 32.7, 181 m2 house-size, margin 14.4 over garage-size traces; assumptive identity (score <34) - sculpted identity_held.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="07000078"; NAME='Dumke, John F., and Lillia, House'; GERS="08c1a03f-9724-40fc-b25d-8c19ae3dc61a"
ANG=0; EAVE=3.6; TOTAL=6.8
WALL=[0.58, 0.28, 0.22, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.97197295, 41.23850207)
FOOTPRINTS=[
 {'gersId': '08c1a03f-9724-40fc-b25d-8c19ae3dc61a', 'version': 2, 'outline': [[-111.9719083, 41.2385072], [-111.9719078, 41.2385705], [-111.9720622, 41.2385734], [-111.972066, 41.2384272], [-111.971947, 41.2384267], [-111.9719464, 41.2385074], [-111.9719083, 41.2385072]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000080cddebe33fe5bc026ee6767879e44408ceec5bc33fe5bc02ba5677a899e444061ab5f4436fe5bc00759bb92899e44406de34f5436fe5bc0093d51c8849e4440809c306134fe5bc0217f1fc4849e4440c15dac5e34fe5bc0506d1569879e444080cddebe33fe5bc026ee6767879e4440",-111.97197295,41.23850207)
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
    # Stage 5 fix: parasol roof lowered to stated 6.8 m total, long shed
    # dormer modelled explicitly, porch pulled inside footprint, two-material walls.
    a,b,c,d = U0+0.5,U1-2.2,V0+0.7,V1-0.7
    s.box(a-0.3,b+2.0,c-0.3,d+0.3,0,0.6,mat='trim')
    s.walls(a,b,c,d,0.6,2.0)  # brick lower
    s.walls(a,b,c,d,2.0,3.5,mat='trim')  # shingle upper
    s.roof_gable(a,b,c,d,3.5,6.3,axis='v',over=0.85)  # parasol roof, ridge N-S
    s.walls(b-3.2,b+1.4,c+0.4,c+5.0,0.6,3.4)  # projecting front gable SE
    s.roof_gable(b-3.2,b+1.4,c+0.4,c+5.0,3.4,5.4,axis='u',over=0.6)
    s.box(b,b+1.9,c+0.6,c+4.8,0.6,1.0,mat='trim')  # porch deck
    for v in (c+1.0,c+2.7,c+4.4): s.column(b+1.6,v,1.0,3.0,r=0.15)
    s.box(b-0.2,b+2.0,c+0.4,c+5.0,3.0,3.3,mat='roof')
    s.walls(b-1.9,b+0.25,CV-4.6,CV+4.6,3.9,5.25,mat='trim')  # long shed dormer, east
    _quad('roof',(b-2.2,CV-5.05,5.75),(b-2.2,CV+5.05,5.75),(b+0.55,CV+5.05,5.3),(b+0.55,CV-5.05,5.3))
    for i in range(5): W(((b+0.25,CV-4.6),(b+0.25,CV+4.6)),[0.1+i*0.2],1.25,4.15,5.05)
    W(((b+1.4,c+0.4),(b+1.4,c+5.0)),[0.5],1.2,1.0,3.1,'door')
    W(((b,c),(b,d)),[0.58,0.82],1.45,1.35,3.0); W(((a,d),(a,c)),[0.25,0.55,0.82],1.35,1.35,3.0)
    W(((a,c),(b,c)),[0.35,0.7],1.35,1.35,3.0); W(((b,d),(a,d)),[0.35,0.7],1.35,1.35,3.0)
    s.brackets(((b,c),(b,d)),3.45,n=10); s.brackets(((a,d),(a,c)),3.45,n=10)  # projecting rafters
    s.brackets(((a,c),(b,c)),3.45,n=7); s.brackets(((b,d),(a,d)),3.45,n=7)
    s.chimney(CU-2,CV+3,4.9,6.8,w=0.8)
    s.steps(((b+1.9,c+0.6),(b+1.9,c+4.8)),0.5,w=1.8,top=1.0,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m, total 6.8 m from Section 7/photos scale vs footprint; Overture height 4.869401454925537 floors 2.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
