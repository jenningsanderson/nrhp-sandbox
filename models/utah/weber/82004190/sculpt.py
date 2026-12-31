#!/usr/bin/env python3
"""Smyth, Dennis A., House (635 25th St., Ogden).
Evidence: Dennis A. Smyth House: two-story brick Victorian Eclecticism, coved Mansard roof, monumental rounded NE bay with slender round-arch windows both stories, two distinctive towers (north conical roof+finial, east bellcast hip+Moorish dome) each with first-floor entrance porch + second-story balcony on columns, rounded NW corner, leaded/stained glass. Photo p.1 viewed (rounded bay center, conical tower right). Painted white/black slate noted in text; model uses brick tone from photo.
MATCH: REASSIGNED: top candidate west (477 m2, score 36.2) rejected as neighbouring merged block; second candidate east (191 m2, 5.3 m, score 34.7) accepted - its outline has the rounded bay/tower form documented, size matches house. Identity_held for reassignment.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="82004190"; NAME='Smyth, Dennis A., House'; GERS="87e1fa3b-7488-4758-b5fe-dfad09d9dfea"
ANG=0; EAVE=7.0; TOTAL=13.5
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.16, 0.16, 0.18, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96371367, 41.22030858)
FOOTPRINTS=[
 {'gersId': '87e1fa3b-7488-4758-b5fe-dfad09d9dfea', 'version': 1, 'outline': [[-111.9638214, 41.2203522], [-111.9638221, 41.22021], [-111.9637024, 41.2202065], [-111.9636762, 41.2202236], [-111.9636755, 41.2202501], [-111.963689, 41.2202614], [-111.9636695, 41.2202607], [-111.9636692, 41.2202892], [-111.9636866, 41.2202892], [-111.9636816, 41.2202952], [-111.9636779, 41.2203028], [-111.9636772, 41.2203098], [-111.9636792, 41.2203192], [-111.9636836, 41.2203257], [-111.96369, 41.2203315], [-111.9636967, 41.2203353], [-111.9637064, 41.2203388], [-111.9637131, 41.2203399], [-111.9637124, 41.2203439], [-111.9637128, 41.2203479], [-111.9637161, 41.2203527], [-111.9637218, 41.220356], [-111.9637299, 41.2203583], [-111.9638127, 41.2203585], [-111.9638184, 41.220356], [-111.9638214, 41.2203522]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a000000d60bf43faffd5bc0034d3a80349c44405faae342affd5bc047205ed72f9c4440e9c4d44cadfd5bc0eeee01ba2f9c4440bfbbf0deacfd5bc058e77349309c4440361d01dcacfd5bc06a38c027319c4440f5a0a014adfd5bc01cc98a86319c4440c5a9d6c2acfd5bc00a8cab80319c4440668a94c1acfd5bc0bdd4be6f329c4440fba58f0aadfd5bc0bdd4be6f329c444072f096f5acfd5bc09fbb13a2329c4440301812e6acfd5bc0ce9bd4e1329c4440a87922e3acfd5bc081fe8c1c339c444078f585ebacfd5bc02757676b339c4440426cfafdacfd5bc0f1fbeda1339c4440dd5ed218adfd5bc0aa6395d2339c4440d770ec34adfd5bc0c2d375f2339c44408abc9b5dadfd5bc01b05d20f349c444084ceb579adfd5bc080400c19349c4440fb2fc676adfd5bc0c22f9a3a349c444024af7378adfd5bc0031f285c349c44403c084b86adfd5bc0eb0a6c84349c44404e5c339eadfd5bc01bbd1aa0349c44405aab2cc0adfd5bc07af365b3349c44400c7e761baffd5bc0a47213b5349c44401dd25e33affd5bc01bbd1aa0349c4440d60bf43faffd5bc0034d3a80349c4440",-111.96371367,41.22030858)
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
    # Stage 5 fix: painted-white/black-slate palette, rounded bay with arched
    # windows both stories, both towers with porches/balconies, Moorish dome.
    a,b,c,d = U0+0.5,U1-0.5,V0+0.6,V1-0.6
    s.box(a-0.35,b+0.35,c-0.35,d+0.35,0,0.8,mat='trim')
    s.walls(a,b,c,d,0.8,7.0)
    mansard(a,b,c,d,7.0,9.6)
    s.band(a,b,c,d,6.65,7.0,mat='trim',off=0.14)
    s.cyl(CU+1.2,d-1.4,3.1,0.8,7.4,seg=16)  # monumental rounded bay NE
    s.cone(CU+1.2,d-1.4,3.5,7.4,9.3,seg=16)
    for h0,h1 in ((1.9,3.9),(4.7,6.7)):
        W(((CU-1.6,d+1.55),(CU+4.0,d+1.55)),[0.18,0.5,0.82],1.05,h0,h1,'arch')
        W(((a,d),(b,d)),[0.16],1.15,h0,h1,'arch')
        W(((a,c),(a,d)),[0.3,0.65],1.2,h0,h1,'arch'); W(((a,c),(b,c)),[0.3,0.65],1.2,h0,h1,'arch')
        W(((b,c),(b,d)),[0.14,0.86],1.15,h0,h1,'arch')
    s.cyl(b-1.5,d-2.2,2.0,0.8,8.2,seg=14); s.cone(b-1.5,d-2.2,2.5,8.2,12.6,seg=14)
    s.cyl(b-1.5,d-2.2,0.11,12.5,13.5,mat='trim',seg=8)
    s.cyl(b-1.3,CV-2.5,1.8,0.8,7.8,seg=14)  # east tower
    s.roof_hip(b-3.4,b+0.8,CV-4.6,CV-0.4,7.8,9.4,inset=1.4,over=0.35)
    s.cyl(b-1.3,CV-2.5,0.85,9.2,10.1,mat='trim',seg=12); s.cone(b-1.3,CV-2.5,1.05,10.1,11.4,mat='roof',seg=12)
    s.cyl(b-1.3,CV-2.5,0.09,11.3,12.0,mat='trim',seg=8)  # Moorish dome finial
    for (u0,u1,v0,v1) in ((b-3.6,b+0.9,d-0.6,d+1.8),(b-0.4,b+2.2,CV-4.6,CV-0.4)):
        s.box(u0,u1,v0,v1,0.8,1.2,mat='trim')  # porch deck
        s.box(u0-0.2,u1+0.2,v0-0.2,v1+0.2,4.2,4.6,mat='roof')  # balcony deck
    for u in (b-3.2,b+0.5):
        s.column(u,d+1.5,1.2,4.2,r=0.15); s.column(u,d+1.5,4.6,7.0,r=0.12)
    for v in (CV-4.2,CV-0.8):
        s.column(b+1.9,v,1.2,4.2,r=0.15); s.column(b+1.9,v,4.6,7.0,r=0.12)
    s.rail(((b-3.6,d+1.8),(b+0.9,d+1.8)),4.6,5.5,n=8)
    s.rail(((b+2.2,CV-4.6),(b+2.2,CV-0.4)),4.6,5.5,n=8)
    W(((b-3.6,d),(b+0.9,d)),[0.5],1.4,1.2,4.0,'arch')
    W(((b,CV-4.6),(b,CV-0.4)),[0.5],1.4,1.2,4.0,'arch')
    s.band(a,b,c,d,3.9,4.25,mat='trim',off=0.11)
    s.chimney(a+2.0,c+2.4,8.2,10.8,w=0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m, total 13.5 m from Section 7/photos scale vs footprint; Overture height None floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
