#!/usr/bin/env python3
"""Hanson, Soren, House (166 W. Main St., Hyrum).
Evidence: Soren Hanson 'castle' 1905-07, 2.5-story Queen Anne brick, stone foundation, hipped core, gabled bays, circular SE tower with 20-ft peak, 3 wrap windows/story on tower, 5 dormers, main bay 4 windows + balcony with wrought-iron balustrade, segmental arch with SH keystone, wrap porch on 12 composite columns, 3 chimneys (east ornate). Photo p.1 viewed (tower left, porch, gables). Front taken south, tower SE per text.
MATCH: Score 35.0, 5.0 m, margin 16.9; accepted (>=34 with margin).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="82004109"; NAME='Hanson, Soren, House'; GERS="9845b4fd-7e4d-404c-9b32-b1fb0dfe91b7"
ANG=0; EAVE=7.2; TOTAL=15.5
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.24, 0.22, 0.22, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.85987068, 41.63441173)
FOOTPRINTS=[
 {'gersId': '9845b4fd-7e4d-404c-9b32-b1fb0dfe91b7', 'version': 2, 'outline': [[-111.8597883, 41.6343463], [-111.859784, 41.6344472], [-111.8598355, 41.6344485], [-111.859836, 41.6344368], [-111.8599882, 41.6344404], [-111.8599921, 41.6343512], [-111.8597883, 41.6343463]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000f17e81c506f75bc0576b724232d14440f16778b306f75bc0f684db9035d14440261c7a8b07f75bc0853fc39b35d144401afb928d07f75bc080b09d3935d144408a7cf20b0af75bc06ea1d05735d1444060144e1c0af75bc0d4168d6b32d14440f17e81c506f75bc0576b724232d14440',-111.85987068,41.63441173)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0

def build():
    if not getattr(Builder,'_ut17_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut17_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def X(f): return U0+f*Wd
    def Y(f): return V0+f*Dp
    def vol(u0,u1,v0,v1,h0,h1,mat='wall'): s.walls(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat)
    def slab(u0,u1,v0,v1,h0,h1,mat='trim'): s.box(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat)
    def flat(u0,u1,v0,v1,h,par=0.45):
        slab(u0,u1,v0,v1,h-0.28,h,mat='roof')
        if par: s.band(X(u0),X(u1),Y(v0),Y(v1),h,h+par,mat='wall',off=0.02)
    def gable(u0,u1,v0,v1,eave,ridge,axis='u',over=0.32):
        s.roof_gable(X(u0),X(u1),Y(v0),Y(v1),eave,ridge,axis=axis,over=over)
    def hip(u0,u1,v0,v1,eave,ridge,inset=2.2,over=0.32):
        s.roof_hip(X(u0),X(u1),Y(v0),Y(v1),eave,ridge,inset,over=over)
    def shed(u0,u1,v0,v1,h0,h1,axis='v'):
        if axis=='v': s.roof_shed_v(X(u0),X(u1),Y(v0),Y(v1),h0,h1)
        else: s.roof_shed_u(X(u0),X(u1),Y(v0),Y(v1),h0,h1)
    def pyr(fu,fv,hu,hv,eave,top,mat='roof'): s.pyramid(X(fu),Y(fv),hu,hv,eave,top,mat=mat)
    def cone(fu,fv,r,h0,h1,seg=10): s.cone(X(fu),Y(fv),r,h0,h1,seg=seg)
    def cyl(fu,fv,r,h0,h1,mat='wall',seg=12): s.cyl(X(fu),Y(fv),r,h0,h1,mat=mat,seg=seg)
    def chim(fu,fv,h0,h1,w=0.75,mat='wall'): s.chimney(X(fu),Y(fv),h0,h1,w=w,mat=mat)
    def band(u0,u1,v0,v1,h0,h1,mat='trim',off=0.07): s.band(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat,off=off)
    def winS(u0,u1,v,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u0),Y(v)),(X(u1),Y(v))),t,w,h0,h1,kind)
    def winN(u0,u1,v,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u1),Y(v)),(X(u0),Y(v))),t,w,h0,h1,kind)
    def winE(u,v0,v1,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u),Y(v0)),(X(u),Y(v1))),t,w,h0,h1,kind)
    def winW(u,v0,v1,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u),Y(v1)),(X(u),Y(v0))),t,w,h0,h1,kind)
    def porch(u0,u1,v0,v1,deck,roofh,edge='S',cols=4,roof='flat',rail=True):
        slab(u0,u1,v0,v1,0,deck,mat='trim')
        if roof=='flat': slab(u0-0.01,u1+0.01,v0-0.01,v1+0.01,roofh-0.22,roofh,mat='roof')
        elif roof=='hip': hip(u0,u1,v0,v1,roofh-0.9,roofh,inset=1.4,over=0.25)
        elif roof=='gableS': gable(u0,u1,v0,v1,roofh-0.8,roofh,axis='v',over=0.2)
        elif roof=='shedS': shed(u0,u1,v0,v1,roofh-0.7,roofh,axis='v')
        elif roof=='shedN': shed(u0,u1,v0,v1,roofh,roofh-0.7,axis='v')
        pts=[]
        if edge=='S': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]
        elif edge=='N': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]
        elif edge=='W': pts=[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols)]
        elif edge=='E': pts=[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols)]
        elif edge=='SW': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]+[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(1,cols)]
        elif edge=='SE': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]+[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(1,cols)]
        elif edge=='NW': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]+[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols-1)]
        elif edge=='NE': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]+[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols-1)]
        for fu,fv in pts: s.column(X(fu),Y(fv),deck,roofh-0.22,r=0.11)
        if rail:
            if 'S' in edge: s.rail(((X(u0),Y(v0+0.01)),(X(u1),Y(v0+0.01))),deck,deck+0.85,n=max(5,int(Wd*(u1-u0)/0.45)))
            if 'N' in edge: s.rail(((X(u0),Y(v1-0.01)),(X(u1),Y(v1-0.01))),deck,deck+0.85,n=max(5,int(Wd*(u1-u0)/0.45)))
            if 'W' in edge: s.rail(((X(u0+0.01),Y(v0)),(X(u0+0.01),Y(v1))),deck,deck+0.85,n=max(5,int(Dp*(v1-v0)/0.45)))
            if 'E' in edge: s.rail(((X(u1-0.01),Y(v0)),(X(u1-0.01),Y(v1))),deck,deck+0.85,n=max(5,int(Dp*(v1-v0)/0.45)))
    def stepsS(u0,u1,v,t=0.5,w=2.0,top=0.7): s.steps(((X(u0),Y(v)),(X(u1),Y(v))),t,w=w,top=top,n=4)
    def stepsN(u0,u1,v,t=0.5,w=2.0,top=0.7): s.steps(((X(u1),Y(v)),(X(u0),Y(v))),t,w=w,top=top,n=4)
    def stepsE(u,v0,v1,t=0.5,w=2.0,top=0.7): s.steps(((X(u),Y(v0)),(X(u),Y(v1))),t,w=w,top=top,n=4)
    def stepsW(u,v0,v1,t=0.5,w=2.0,top=0.7): s.steps(((X(u),Y(v1)),(X(u),Y(v0))),t,w=w,top=top,n=4)
    def dormS(fu,v,hb,w=1.0,h=1.4): s.dormer(X(fu),Y(v),'S',hb,w=w,h=h)
    def dormN(fu,v,hb,w=1.0,h=1.4): s.dormer(X(fu),Y(v),'N',hb,w=w,h=h)
    def dormE(u,fv,hb,w=1.0,h=1.4): s.dormer(X(u),Y(fv),'E',hb,w=w,h=h)
    def dormW(u,fv,hb,w=1.0,h=1.4): s.dormer(X(u),Y(fv),'W',hb,w=w,h=h)
    vol(0.05,0.88,0.25,0.97,0,7.2); hip(0.05,0.88,0.25,0.97,7.2,10.6,inset=3.4)
    vol(0.55,0.95,0.30,0.75,0,7.2); gable(0.55,0.95,0.30,0.75,7.2,10.0,axis='u')
    cyl(0.88,0.20,2.05,0,10.8,seg=16); cone(0.88,0.20,2.45,10.8,15.5,seg=16)
    # tower wrap windows: 3 per story on SE/S/SW faces, both stories + attic
    for ang in (-70,-25,20):
        import math as _m
        cx,cy=X(0.88),Y(0.20); r=2.08
        p=(cx+r*_m.cos(_m.radians(ang-28)),cy+r*_m.sin(_m.radians(ang-28)))
        q=(cx+r*_m.cos(_m.radians(ang+28)),cy+r*_m.sin(_m.radians(ang+28)))
        s.win((p,q),0.5,1.0,1.3,3.7); s.win((p,q),0.5,1.0,4.5,6.9); s.win((p,q),0.5,0.85,7.9,10.1)
    porch(0.02,0.80,0.0,0.25,0.6,3.7,edge='SW',cols=7,roof='hip')
    winS(0.05,0.88,0.25,[0.14,0.30,0.46,0.62],1.2,0.9,3.5,'arch')
    winS(0.05,0.88,0.25,[0.14,0.30,0.46,0.62,0.78],1.1,4.4,6.8)
    winS(0.05,0.30,0.25,[0.5],1.6,0.6,3.4,'door')
    # main-bay balcony with balustrade over porch roof, keystone arch below
    slab(0.38,0.68,0.10,0.25,3.85,4.03,mat='trim')
    s.rail(((X(0.38),Y(0.11)),(X(0.68),Y(0.11))),4.03,4.9,n=12)
    winE(0.95,0.30,0.97,[0.18,0.42,0.66,0.88],1.05,1.2,3.4)
    winE(0.95,0.30,0.97,[0.18,0.42,0.66,0.88],1.05,4.4,6.8)
    winN(0.05,0.88,0.97,[0.15,0.35,0.55,0.75,0.92],1.05,1.2,3.4)
    winN(0.05,0.88,0.97,[0.15,0.35,0.55,0.75,0.92],1.05,4.4,6.8)
    winW(0.05,0.25,0.97,[0.2,0.45,0.7,0.9],1.05,1.2,3.4)
    winW(0.05,0.25,0.97,[0.2,0.45,0.7,0.9],1.05,4.4,6.8)
    band(0.05,0.88,0.25,0.97,6.95,7.2,mat='wall')
    chim(0.94,0.85,6.0,11.2,w=0.95); chim(0.30,0.80,8.5,11.4,w=0.9); chim(0.12,0.45,7.0,10.8,w=0.85)
    dormS(0.22,0.24,7.3,w=1.25,h=1.7); dormS(0.45,0.24,7.3,w=1.25,h=1.7); dormS(0.68,0.24,7.3,w=1.25,h=1.7)
    dormN(0.30,0.92,7.5,w=1.25,h=1.7); dormN(0.62,0.92,7.5,w=1.25,h=1.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower peak 20 ft above tower windows per text; total scaled from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
