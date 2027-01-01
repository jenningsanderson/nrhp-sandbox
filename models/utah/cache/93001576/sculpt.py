#!/usr/bin/env python3
"""Ewing, Samuel and Lana, House (107 S. 100 East, Smithfield).
Evidence: c.1904 Queen Anne cottage, one-story frame on tall stone foundation (plastered/scored ashlar N+E), central block with projecting bays, main entry in square tower facing east onto wrap porch (lathe-turned columns, bargeboard), smaller rear porch north, large pyramidal main roof with gables over bays, entry tower steep hip roof flared eaves on brackets, low hip porch roofs, brick chimney east gable. Photo p.1 viewed (tower, wrap porch, gables).
MATCH: Point-in candidate 139 m2 elongated 21.9x6.6 m rejected: shape contradicts cottage plan; reassigned to house-class 136 m2 footprint 12.9 m south (13.1x11.4 m, size/form convergence), identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="93001576"; NAME='Ewing, Samuel and Lana, House'; GERS="05f45a4f-497b-40a9-ac35-3921224b47e5"
ANG=0; EAVE=4.4; TOTAL=8.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-111.8302811, 41.83372017)
FOOTPRINTS=[
 {'gersId': '05f45a4f-497b-40a9-ac35-3921224b47e5', 'version': 1, 'outline': [[-111.8301845, 41.8337678], [-111.8302967, 41.8337676], [-111.8302967, 41.8337592], [-111.8303426, 41.8337591], [-111.8303423, 41.8336888], [-111.830301, 41.8336889], [-111.8303009, 41.8336649], [-111.8301841, 41.8336651], [-111.8301845, 41.8337678]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000005a492bbe21f55bc09bba3ce7b8ea4440831ec59423f55bc0723b8fe5b8ea4440831ec59423f55bc09c5e189fb8ea444070de495524f55bc0079f419eb8ea444011bf075424f55bc04f858950b6ea44408335cea623f55bc0e4446051b6ea4440b8d562a623f55bc05ca90c88b5ea444030ca7dbc21f55bc08528ba89b5ea44405a492bbe21f55bc09bba3ce7b8ea4440',-111.8302811,41.83372017)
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
    vol(0.08,0.70,0.14,0.90,0,4.4); hip(0.08,0.70,0.14,0.90,4.4,7.6,inset=2.9,over=0.5)
    # square entry tower, steep flared hip on brackets
    vol(0.70,0.92,0.36,0.68,0,5.7)
    pyr(0.81,0.52,Wd*0.15,Dp*0.21,5.7,8.9)
    band(0.68,0.94,0.34,0.70,5.35,5.7,mat='trim',off=0.16)
    s.brackets(((X(0.92),Y(0.38)),(X(0.92),Y(0.66))),5.35,n=5)
    vol(0.18,0.50,0.0,0.18,0,4.4); gable(0.18,0.50,0.0,0.18,4.4,6.9,axis='v')
    vol(0.18,0.50,0.82,1.0,0,4.4); gable(0.18,0.50,0.82,1.0,4.4,6.9,axis='v')
    porch(0.64,0.98,0.06,0.94,0.85,3.7,edge='NE',cols=6,roof='hip')
    porch(0.08,0.30,0.90,1.0,0.85,3.4,edge='N',cols=3,roof='hip')
    winE(0.92,0.36,0.68,[0.5],1.4,0.85,3.6,'door')
    winE(0.92,0.36,0.68,[0.5],1.0,4.2,5.4)
    winE(0.70,0.14,0.90,[0.14,0.86],1.25,1.4,3.9)
    winS(0.08,0.70,0.14,[0.2,0.5,0.8],1.15,1.4,3.9)
    winN(0.08,0.70,0.90,[0.2,0.5,0.8],1.15,1.4,3.9)
    winW(0.08,0.14,0.90,[0.2,0.5,0.8],1.1,1.4,3.9)
    winS(0.18,0.50,0.0,[0.5],1.3,1.4,3.9)
    winN(0.18,0.50,1.0,[0.5],1.3,1.4,3.9)
    chim(0.34,0.10,5.6,7.9,w=0.8)
    band(0.08,0.70,0.14,0.90,0.7,0.95,mat='trim',off=0.08)
    stepsE(0.98,0.36,0.68,t=0.5,w=2.1,top=0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story on tall foundation + tower roof from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
