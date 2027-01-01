#!/usr/bin/env python3
"""Warner, Andrew J., House (726 25th St., Ogden).
Evidence: Andrew J. Warner House: stone foundation, first floor rich red brick with sandstone sills/lintels, modified bay left flanked by sandstone columns, turned-post veranda, second floor patterned shingles, open sunporch over porch, Queen Anne tower housing circular stair. Photo p.1 viewed: white shingled upper, round tower with conical cap right, gabled bay left, wraparound porch. Wall colour in model is shingle tone; brick first floor noted (single wall material).
MATCH: Nearest 1.2 m, score 38.8, margin only 4.3 over similar neighbour west; point at NW corner of chosen trace, address/size convergence - accepted identity_held for small margin.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="77001328"; NAME='Warner, Andrew J., House'; GERS="0b4fd9e3-ac29-4533-9cb2-a22cfe23c211"
ANG=0; EAVE=6.4; TOTAL=11.5
WALL=[0.58, 0.28, 0.22, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-111.96107125, 41.22082160)
FOOTPRINTS=[
 {'gersId': '0b4fd9e3-ac29-4533-9cb2-a22cfe23c211', 'version': 2, 'outline': [[-111.9610224, 41.2209076], [-111.9611283, 41.2209086], [-111.96113, 41.2208099], [-111.9611164, 41.2208097], [-111.961117, 41.220778], [-111.9611037, 41.2207779], [-111.9611048, 41.220717], [-111.9609852, 41.2207159], [-111.9609821, 41.2208955], [-111.9610226, 41.2208959], [-111.9610224, 41.2209076]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000004dae186481fd5bc00bb842b3469c4440a5f0452083fd5bc0dc33a6bb469c4440164d672783fd5bc00791b17f439c44408d695cee82fd5bc0dd11047e439c44404ca8e0f082fd5bc091d61874429c444022e417b982fd5bc0fc164273429c4440d501b5bd82fd5bc0eb556474409c4440297c11c880fd5bc0861a2a6b409c4440a6e210bb80fd5bc0b22ac24d469c4440e26def6481fd5bc006291d51469c44404dae186481fd5bc00bb842b3469c4440",-111.96107125,41.22082160)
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
    # Stage 5 fix: two-material walls (red-brick first floor WALL, cream
    # shingle upper trim), tower/bay/veranda/sunporch, per-floor windows.
    a,b,c,d = U0+0.6,U1-1.2,V0+0.7,V1-1.4
    s.box(a-0.35,b+0.35,c-0.35,d+0.35,0,0.9,mat='trim')
    s.walls(a,b,c,d,0.9,3.9); s.walls(a,b,c,d,3.9,6.4,mat='trim')
    s.roof_gable(a,b,c,d,6.4,9.8,axis='v',over=0.55)
    s.walls(a+0.6,a+5.6,d-3.4,d+0.5,0.9,3.9); s.walls(a+0.6,a+5.6,d-3.4,d+0.5,3.9,6.2,mat='trim')
    s.roof_gable(a+0.6,a+5.6,d-3.4,d+0.5,6.2,9.2,axis='v',over=0.5)
    for u in (a+1.0,a+5.2): s.column(u,d+0.75,0.9,3.9,r=0.18)  # sandstone bay columns
    s.cyl(b-1.7,d-1.7,2.15,0.9,3.9,seg=14); s.cyl(b-1.7,d-1.7,2.15,3.9,8.4,mat='trim',seg=14)
    s.cone(b-1.7,d-1.7,2.6,8.4,11.1,seg=14); s.cyl(b-1.7,d-1.7,0.1,11.0,11.5,mat='trim',seg=8)
    s.box(a+4.6,b+0.6,d-0.4,d+1.9,0.9,1.3,mat='trim')  # veranda
    for u in (a+5.2,CU-0.5,CU+1.5,b-0.2): s.column(u,d+1.6,1.3,4.1,r=0.13)
    s.box(a+4.4,b+0.8,d-0.6,d+2.1,4.1,4.45,mat='roof')
    s.rail(((a+4.6,d+1.9),(b+0.6,d+1.9)),1.3,2.25,n=11)
    s.walls(a+5.0,b-0.4,d-0.2,d+1.7,4.45,6.3,mat='trim')  # sunporch over porch
    _orig_box(a+4.8,b-0.2,d-0.4,d+1.9,6.3,6.6,mat='roof')
    W(((a+5.0,d+1.7),(b-0.4,d+1.7)),[0.2,0.5,0.8],1.3,4.8,6.0)
    W(((a+4.6,d),(b,d)),[0.42],1.25,1.3,4.0,'door')
    W(((a+0.6,d+0.5),(a+5.6,d+0.5)),[0.5],2.0,1.5,3.7); W(((a+0.6,d+0.5),(a+5.6,d+0.5)),[0.5],1.5,4.5,6.0)
    for h0,h1 in ((1.7,3.6),(4.5,6.0)):
        W(((b,c),(b,d)),[0.3,0.65],1.2,h0,h1); W(((a,c),(a,d)),[0.3,0.65],1.2,h0,h1)
        W(((a,c),(b,c)),[0.35,0.7],1.2,h0,h1)
    s.band(a,b,c,d,3.75,4.05,mat='trim',off=0.11); s.band(a,b,c,d,6.05,6.4,mat='trim',off=0.11)
    s.chimney(CU-1,CV-2,8.0,10.4,w=0.75)
    s.steps(((a+4.6,d+1.9),(b+0.6,d+1.9)),0.42,w=1.9,top=1.3,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m, total 11.5 m from Section 7/photos scale vs footprint; Overture height 4.213330268859863 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
