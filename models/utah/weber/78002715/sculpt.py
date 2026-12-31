#!/usr/bin/env python3
"""Scowcroft Warehouse (23rd St., Ogden).
Evidence: Scowcroft Warehouse: four-story 120x206 ft brick box, stone foundation, regular rows of tall segmentally-arched 2/2 windows, horizontal brick banding first story, slight corner/north-entry tower extensions with corbeled dentil cornice, stepped north cornice, 4-ft parapet. Photo p.1 viewed (north front, dense regular bays).
MATCH: Point-in, score 90.0, 2585 m2; trace 45x72 m oversize vs documented 37x63 m - model inset to documented size, accepted.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="78002715"; NAME='Scowcroft Warehouse'; GERS="405a2d76-0981-4189-882d-e40446c3830d"
ANG=0; EAVE=16.5; TOTAL=17.8
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.97823222, 41.22442875)
FOOTPRINTS=[
 {'gersId': '405a2d76-0981-4189-882d-e40446c3830d', 'version': 3, 'outline': [[-111.9781337, 41.2248198], [-111.9785658, 41.2248234], [-111.9785751, 41.2241755], [-111.9782771, 41.2241731], [-111.9782763, 41.2242319], [-111.9781469, 41.2242309], [-111.9781443, 41.2244205], [-111.9780329, 41.2244196], [-111.9780318, 41.224496], [-111.9781383, 41.2244968], [-111.9781337, 41.2248198]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000642717be99fe5bc0233f2ce5c69c4440fbfe72d2a0fe5bc011305f03c79c444084cb74f9a0fe5bc0408864c8b19c44403fbb8d179cfe5bc04c9242b4b19c4440ecbc32149cfe5bc0279c82a1b39c4440c38b74f599fe5bc057201f99b39c444034d18cea99fe5bc0a7069acfb99c44405ffa4d1798fe5bc06b4a0dc8b99c4440acdcb01298fe5bc09a0af148bc9c4440c35d62d199fe5bc04007a74fbc9c4440642717be99fe5bc0233f2ce5c69c4440",-111.97823222,41.22442875)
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
    a,b,c,d = CU-18.3,CU+18.3,CV-31.4,CV+31.4
    s.box(a-0.4,b+0.4,c-0.4,d+0.4,0,1.0,mat='trim')
    s.walls(a,b,c,d,1.0,16.5)
    s.box(a-0.25,b+0.25,c-0.25,d+0.25,16.5,17.1,mat='roof')  # flat roof inside parapet
    for u,v in ((a+2,c+2),(b-2,c+2),(a+2,d-2),(b-2,d-2)):
        s.walls(u-2.2,u+2.2,v-2.2,v+2.2,1.0,17.3)  # corner tower extensions
        s.box(u-2.5,u+2.5,v-2.5,v+2.5,17.3,17.8,mat='trim')
    s.walls(CU-5,CU+5,d-1,d+1.8,1.0,17.3); s.box(CU-5.4,CU+5.4,d-1.4,d+2.2,17.3,17.9,mat='trim')  # north entry tower
    # --- stage 2 openings ---
    W(((CU-5,d+1.8),(CU+5,d+1.8)),[0.5],3.2,1.0,4.4,'door')
    for fl in range(4):
        h0=2.0+fl*3.7
        W(((a,d),(b,d)),[0.08+i*0.105 for i in range(9)],1.25,h0,h0+2.5,'arch')
        W(((a,c),(b,c)),[0.08+i*0.105 for i in range(9)],1.25,h0,h0+2.5,'arch')
        W(((a,c),(a,d)),[0.06+i*0.0735 for i in range(13)],1.25,h0,h0+2.5,'arch')
        W(((b,d),(b,c)),[0.06+i*0.0735 for i in range(13)],1.25,h0,h0+2.5,'arch')
    # --- stage 3 refinement ---
    s.band(a,b,c,d,4.7,5.15,mat='trim',off=0.12); s.band(a,b,c,d,15.9,16.5,mat='trim',off=0.15)
    s.brackets(((a,d),(b,d)),16.45,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 16.5 m, total 17.8 m from Section 7/photos scale vs footprint; Overture height 12.36362361907959 floors 4.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
