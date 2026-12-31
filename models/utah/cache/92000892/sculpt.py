#!/usr/bin/env python3
"""Zollinger, Ferdinand, Jr., House (193 N. 100 East, Providence).
Evidence: 1909 Colonial Revival house, 2 stories, ~4000 sq ft, cedar drop siding, wrap-around veranda 800 sq ft on 15 Doric columns 8 ft, central 7x7 ft balcony above veranda, 2 oak front doors, 4x6 ft 1st-floor windows with diamond leaded transoms, truncated hip roof with 3 gables, fishscale/half-cove shingled tympana, concrete foundation. Photo p.1 viewed (veranda, balcony, hip roof). Front taken east to 100 East (inference).
MATCH: Nearest 10.1 m, score 29.9 (<34), margin 24.7; 182 m2 fits large house (veranda partly outside trace), assumptive, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="92000892"; NAME='Zollinger, Ferdinand, Jr., House'; GERS="7d6fc4f1-faf1-45ab-bb6b-01c83b8841c3"
ANG=0; EAVE=6.6; TOTAL=10.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-111.81551285, 41.7115271)
FOOTPRINTS=[
 {'gersId': '7d6fc4f1-faf1-45ab-bb6b-01c83b8841c3', 'version': 1, 'outline': [[-111.8154322, 41.7114657], [-111.8154285, 41.7115856], [-111.8155935, 41.7115885], [-111.8155972, 41.7114686], [-111.8154322, 41.7114657]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000bec6890a30f45bc0e5dcdc4e11db44407cee04fb2ff45bc0fb26a83c15db4440225514af32f45bc0d7dafb5415db4440632d99be32f45bc0c290306711db4440bec6890a30f45bc0e5dcdc4e11db4440',-111.81551285,41.7115271)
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
    vol(0.08,0.76,0.12,0.88,0,6.6); hip(0.08,0.76,0.12,0.88,6.6,9.6,inset=3.4,over=0.45)
    vol(0.34,0.58,0.30,0.70,9.2,9.9); flat(0.34,0.58,0.30,0.70,9.9,par=0.25)
    # 3 gables with fishscale tympana (trim gable panels)
    vol(0.58,0.84,0.38,0.62,5.6,7.4); gable(0.58,0.84,0.38,0.62,7.4,9.1,axis='u')
    vol(0.22,0.46,0.02,0.16,5.6,7.2); gable(0.22,0.46,0.02,0.16,7.2,8.8,axis='v')
    vol(0.22,0.46,0.84,0.98,5.6,7.2); gable(0.22,0.46,0.84,0.98,7.2,8.8,axis='v')
    winE(0.84,0.38,0.62,[0.5],1.0,7.6,8.7,'disc')
    # wrap veranda inside trace, 15 Doric columns total (8 east + 4 south + 4 north, corner shared)
    porch(0.76,0.97,0.04,0.96,0.7,3.9,edge='E',cols=8,roof='hip')
    porch(0.30,0.76,0.0,0.12,0.7,3.9,edge='S',cols=4,roof='hip')
    porch(0.30,0.76,0.88,1.0,0.7,3.9,edge='N',cols=4,roof='hip')
    winE(0.76,0.12,0.88,[0.36,0.64],1.35,0.7,3.6,'door')
    winE(0.76,0.12,0.88,[0.13,0.5,0.87],1.25,1.0,3.7)
    winE(0.76,0.12,0.88,[0.13,0.5,0.87],1.25,3.75,4.15)
    winE(0.76,0.12,0.88,[0.16,0.5,0.84],1.1,4.5,6.4)
    winS(0.08,0.76,0.12,[0.22,0.5,0.78],1.2,1.0,3.7)
    winS(0.08,0.76,0.12,[0.22,0.5,0.78],1.1,4.5,6.4)
    winN(0.08,0.76,0.88,[0.22,0.5,0.78],1.2,1.0,3.7)
    winN(0.08,0.76,0.88,[0.22,0.5,0.78],1.1,4.5,6.4)
    winW(0.08,0.12,0.88,[0.2,0.5,0.8],1.1,1.0,3.7)
    winW(0.08,0.12,0.88,[0.2,0.5,0.8],1.1,4.5,6.4)
    # central 7x7 ft balcony above veranda
    slab(0.76,0.92,0.40,0.60,3.9,4.08,mat='trim')
    s.rail(((X(0.92),Y(0.40)),(X(0.92),Y(0.60))),4.08,4.95,n=7)
    s.rail(((X(0.76),Y(0.40)),(X(0.92),Y(0.40))),4.08,4.95,n=5)
    s.rail(((X(0.76),Y(0.60)),(X(0.92),Y(0.60))),4.08,4.95,n=5)
    chim(0.28,0.5,8.2,10.4,w=0.85)
    band(0.08,0.76,0.12,0.88,6.35,6.6,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + truncated hip from photo/text.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
