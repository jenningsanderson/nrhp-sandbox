#!/usr/bin/env python3
"""Lewiston Tithing Office and Granary (81 E. 800 South, Lewiston).
Evidence: 1898 two-story brick Italianate tithing office box, long rectangular form, rectangular bay projecting from north half of west facade, low-pitch hip roof slight overhang, door to one side flanked by window, pair of windows above, brick string course dividing stories, hood over front door with spindle band on brackets, hood-shaped stone headers with keystones; granary (1905) second contributing building not modelled. Photo p.1 viewed (west facade, hip roof, hood).
MATCH: Nearest 6.1 m, score 33.9 (just under 34), margin 5.6; 123 m2 fits 2-story box, assumptive, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="85000252"; NAME='Lewiston Tithing Office and Granary'; GERS="304da774-9c12-4564-bce9-5dc68020e150"
ANG=0; EAVE=6.8; TOTAL=8.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.854541, 41.9616355)
FOOTPRINTS=[
 {'gersId': '304da774-9c12-4564-bce9-5dc68020e150', 'version': 1, 'outline': [[-111.854488, 41.961572], [-111.854487, 41.961698], [-111.854594, 41.961699], [-111.854595, 41.961573], [-111.854488, 41.961572]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c4b46feeaff65bc0e95f92ca14fb4440dcf63deaaff65bc0765089eb18fb4440e75608abb1f65bc047ccecf318fb4440cf143aafb1f65bc0badbf5d214fb4440c4b46feeaff65bc0e95f92ca14fb4440',-111.854541,41.9616355)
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
    vol(0.10,0.96,0.05,0.95,0,6.8); hip(0.10,0.96,0.05,0.95,6.8,8.5,inset=2.2,over=0.45)
    vol(0.0,0.14,0.50,0.95,0,6.8)
    # door hood with brackets + spindle band, aligned upper pair, hood headers (arch kind)
    winW(0.0,0.50,0.95,[0.68],1.35,0.3,3.15,'door')
    slab(-0.02,0.03,0.72,0.92,3.3,3.48,mat='roof')
    s.brackets(((X(0.0),Y(0.74)),(X(0.0),Y(0.90))),3.3,n=5)
    s.rail(((X(-0.01),Y(0.74)),(X(-0.01),Y(0.90))),2.85,3.3,n=9)
    winW(0.10,0.05,0.50,[0.5],1.15,1.1,3.4)
    winW(0.0,0.05,0.95,[0.30,0.70],1.15,4.3,6.5)
    winS(0.10,0.96,0.05,[0.25,0.55,0.85],1.05,1.1,3.4)
    winS(0.10,0.96,0.05,[0.25,0.55,0.85],1.05,4.3,6.5)
    winN(0.10,0.96,0.95,[0.25,0.55,0.85],1.05,1.1,3.4)
    winN(0.10,0.96,0.95,[0.25,0.55,0.85],1.05,4.3,6.5)
    winE(0.96,0.05,0.95,[0.2,0.5,0.8],1.05,1.1,3.4)
    winE(0.96,0.05,0.95,[0.2,0.5,0.8],1.05,4.3,6.5)
    band(0.10,0.96,0.05,0.95,3.72,3.92,mat='trim',off=0.09)
    band(0.10,0.96,0.05,0.95,6.55,6.8,mat='wall',off=0.1)
    chim(0.7,0.5,7.5,9.1,w=0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + low hip from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
