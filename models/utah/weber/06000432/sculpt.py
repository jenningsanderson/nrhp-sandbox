#!/usr/bin/env python3
"""US Forest Service Building (507 25th St., Odgen).
Evidence: US Forest Service Building 1933-34: four stories + basement, Art Deco, brick/terra-cotta, flat built-up roof, rectangular basement/first floor, U-shaped 2nd-4th floors with open light well to south, centered indented north entrance, terra-cotta stringcourse between 1st/2nd, brick pilasters dividing upper windows into vertical bays, stepped central penthouse in photo p.1.
MATCH: Named 'Forest Service Building', point-in-footprint, score 113.5, margin 97.5; accepted. Footprint 32x32 m square.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="06000432"; NAME='US Forest Service Building'; GERS="ff006997-9f24-49fd-b837-cee08aef9304"
ANG=0; EAVE=15; TOTAL=17.5
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96715117, 41.22024415)
FOOTPRINTS=[
 {'gersId': 'ff006997-9f24-49fd-b837-cee08aef9304', 'version': 1, 'outline': [[-111.9669591, 41.2203853], [-111.9673355, 41.220391], [-111.9673432, 41.220103], [-111.9669669, 41.2200973], [-111.9669591, 41.2203853]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000074c46ba8e2fd5bc07302e495359c4440a13028d3e8fd5bc097aab4c5359c4440830074f3e8fd5bc03160c9552c9c444021f422c9e2fd5bc00db8f8252c9c444074c46ba8e2fd5bc07302e495359c4440",-111.96715117,41.22024415)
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
    # --- stage 1 massing ---
    a,b,c,d = U0+0.3,U1-0.3,V0+0.3,V1-0.3
    s.box(a-0.4,b+0.4,c-0.4,d+0.4,0,1.2,mat='trim')
    s.walls(a,b,c,d,1.2,5.2)  # basement + first floor, full rectangle
    s.box(a,b,c,d,5.2,5.45,mat='roof')
    s.walls(a,b,CV+1.5,d,5.2,15.0)  # north bar of U
    s.walls(a,a+9,c,CV+1.5,5.2,15.0); s.walls(b-9,b,c,CV+1.5,5.2,15.0)  # U wings, south light well open
    s.box(a,b,CV+1.5,d,15.0,15.3,mat='roof'); s.box(a,a+9,c,CV+1.5,15.0,15.3,mat='roof'); s.box(b-9,b,c,CV+1.5,15.0,15.3,mat='roof')
    s.walls(CU-5,CU+5,CV+2,CV+9,15.3,17.0); s.box(CU-5.4,CU+5.4,CV+1.6,CV+9.4,17.0,17.5,mat='trim')  # stepped penthouse
    # --- stage 2 openings ---
    W(((a,d),(b,d)),[0.5],2.6,1.2,4.6,'door')
    for fl in range(3):
        h0=6.0+fl*3.1
        W(((a,d),(b,d)),[0.08+i*0.105 for i in range(9)],1.5,h0,h0+2.2)
        W(((a,c),(a,d)),[0.15,0.4,0.65,0.88],1.5,h0,h0+2.2); W(((b,d),(b,c)),[0.15,0.4,0.65,0.88],1.5,h0,h0+2.2)
    W(((a,d),(b,d)),[0.1,0.22,0.34,0.66,0.78,0.9],1.5,2.0,4.4)
    W(((a,c),(b,c)),[0.2,0.5,0.8],1.5,2.0,4.4)
    # --- stage 3 refinement ---
    s.band(a,b,c,d,4.9,5.4,mat='trim',off=0.16)  # terra-cotta stringcourse
    s.band(a,b,CV+1.5,d,14.4,15.0,mat='trim',off=0.14)
    for i in range(10):
        u=a+1.2+i*3.25; s.box(u-0.28,u+0.28,d-0.1,d+0.28,5.2,15.0,mat='wall')  # pilasters
    s.steps(((a,d),(b,d)),0.5,w=3.4,top=1.2,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15 m, total 17.5 m from Section 7/photos scale vs footprint; Overture height None floors 4.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
