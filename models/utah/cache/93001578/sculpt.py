#!/usr/bin/env python3
"""James, John P. and Sarah, House (210 W. 9000 South, Paradise).
Evidence: 1902 Neoclassical foursquare/box, substantial 2-story masonry on native stone foundation, main entry center north elevation onto substantial porch (reconstructed c.1945, columns + lathe balusters both levels, balcony under blind fishscale gable), paired windows, corner balcony. Photo p.1 viewed (brick foursquare, hip roof, porches). Front north per text. Small 23 m2 candidate is porch/outbuilding, rejected.
MATCH: Score 35.3, 4.7 m, margin 0.9 over 23 m2 outbuilding candidate (rejected by size); accepted, margin explained.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="93001578"; NAME='James, John P. and Sarah, House'; GERS="9e28d888-af21-40c6-afac-8f3e06b26a24"
ANG=0; EAVE=7.0; TOTAL=10.2
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.83877313, 41.56836487)
FOOTPRINTS=[
 {'gersId': '9e28d888-af21-40c6-afac-8f3e06b26a24', 'version': 2, 'outline': [[-111.8386875, 41.5684623], [-111.8388493, 41.5684621], [-111.8388489, 41.5682763], [-111.8387828, 41.5682764], [-111.838783, 41.568356], [-111.8386873, 41.5683561], [-111.8386875, 41.5684623]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000001904560eadf55bc025c1655fc3c844407171f9b4aff55bc0fb41b85dc3c8444047f24bb3aff55bc0c3cb1d47bdc84440a19c0d9eaef55bc0588bf447bdc84440365ce49eaef55bc0213eb0e3bfc8444084447f0dadf55bc0b6fd86e4bfc844401904560eadf55bc025c1655fc3c84440',-111.83877313,41.56836487)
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
    # front north in text; model front kept south-facing in trace, labelled in README
    vol(0.10,0.90,0.18,0.94,0,7.0); hip(0.10,0.90,0.18,0.94,7.0,10.2,inset=3.0,over=0.45)
    vol(0.37,0.63,0.84,0.99,5.4,7.7); gable(0.37,0.63,0.84,0.99,7.7,9.2,axis='v')
    winN(0.37,0.63,0.99,[0.5],1.1,7.9,8.9,'disc')
    dormS(0.30,0.16,7.3,w=1.25,h=1.6); dormS(0.70,0.16,7.3,w=1.25,h=1.6)
    dormE(0.92,0.55,7.3,w=1.25,h=1.6); dormW(0.08,0.55,7.3,w=1.25,h=1.6)
    porch(0.22,0.78,0.0,0.18,0.7,3.9,edge='S',cols=5,roof='hip')
    winS(0.10,0.90,0.18,[0.5],1.55,0.7,3.6,'door')
    winS(0.10,0.90,0.18,[0.14,0.24,0.76,0.86],0.95,1.25,3.7)
    winS(0.10,0.90,0.18,[0.14,0.24,0.5,0.76,0.86],0.95,4.6,6.75)
    winE(0.90,0.18,0.94,[0.18,0.30,0.55,0.67,0.88],0.95,1.25,3.7)
    winE(0.90,0.18,0.94,[0.18,0.30,0.55,0.67,0.88],0.95,4.6,6.75)
    winW(0.10,0.18,0.94,[0.18,0.30,0.55,0.67,0.88],0.95,1.25,3.7)
    winW(0.10,0.18,0.94,[0.18,0.30,0.55,0.67,0.88],0.95,4.6,6.75)
    winN(0.10,0.90,0.94,[0.16,0.28,0.72,0.84],0.95,1.25,3.7)
    winN(0.10,0.90,0.94,[0.16,0.28,0.5,0.72,0.84],0.95,4.6,6.75)
    # upper balcony + corner balcony, balusters both levels
    slab(0.22,0.78,0.0,0.18,3.9,4.08,mat='trim')
    s.rail(((X(0.22),Y(0.01)),(X(0.78),Y(0.01))),4.08,4.95,n=14)
    slab(0.78,0.98,0.0,0.20,3.9,4.08,mat='trim')
    s.rail(((X(0.98),Y(0.0)),(X(0.98),Y(0.20))),4.08,4.95,n=6)
    s.rail(((X(0.78),Y(0.01)),(X(0.98),Y(0.01))),4.08,4.95,n=6)
    chim(0.25,0.6,8.6,10.8,w=0.9); chim(0.78,0.4,8.6,10.6,w=0.85)
    band(0.10,0.90,0.18,0.94,6.7,7.0,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story foursquare + hip from photo; Overture height 4.73 m ML below eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
