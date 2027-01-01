#!/usr/bin/env python3
"""Bankhead, Heber K. and Rachel H., House (185 E 800 South, Wellsville).
Evidence: 1897 1.5-story red-brick central-block-with-projecting-bays Victorian/Queen Anne house, concrete-covered stone foundation, 3-course brick water table, 2 main facades (south+east) each with decorative porch (scrollwork, brackets, lathe columns), fishscale gables, carved bargeboards/pendants, dentiled window heads, south gable fixed window+transom with stone lintel, east gable fixed+flanked sash with keystone hoodmolding, pair above. Photo p.1 viewed (brick mass, porches, gables).
MATCH: NRHP point displaced ~55 m north: nearest candidates 43.5/50.1 m score 0. Reassigned to house-class 142 m2 footprint whose centroid is ~7 m from secondary published coords 41.62222,-111.93028 (Wikipedia, from NRHP), size/form convergence; 49 m2 shed-like candidate rejected.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="97000261"; NAME='Bankhead, Heber K. and Rachel H., House'; GERS="7d07a832-134d-47d1-83fd-7dc78582112c"
ANG=0; EAVE=5.2; TOTAL=9.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.93037105, 41.62221598)
FOOTPRINTS=[
 {'gersId': '7d07a832-134d-47d1-83fd-7dc78582112c', 'version': 2, 'outline': [[-111.9302866, 41.6222604], [-111.9304498, 41.6222659], [-111.9304555, 41.6221715], [-111.9302923, 41.6221661], [-111.9302866, 41.6222604]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000dbaced089fb5bc046cc913aa6cf44407764517d8cfb5bc040f5b468a6cf444088b839958cfb5bc06b80d250a3cf44401f0eb7e889fb5bc006178623a3cf44400dbaced089fb5bc046cc913aa6cf4440',-111.93037105,41.62221598)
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
    vol(0.10,0.84,0.16,0.92,0,5.2); hip(0.10,0.84,0.16,0.92,5.2,8.1,inset=2.8,over=0.45)
    vol(0.28,0.62,0.0,0.20,0,5.8); gable(0.28,0.62,0.0,0.20,5.8,9.0,axis='v',over=0.35)
    vol(0.80,0.98,0.36,0.74,0,5.8); gable(0.80,0.98,0.36,0.74,5.8,9.0,axis='u',over=0.35)
    winS(0.28,0.62,0.0,[0.5],1.05,6.2,7.9,'disc')
    winE(0.98,0.36,0.74,[0.5],1.05,6.2,7.9,'disc')
    porch(0.04,0.30,0.0,0.18,0.6,3.5,edge='SW',cols=4,roof='hip')
    porch(0.80,1.0,0.08,0.36,0.6,3.5,edge='SE',cols=4,roof='hip')
    s.brackets(((X(0.04),Y(0.0)),(X(0.30),Y(0.0))),3.5,n=6)
    s.brackets(((X(1.0),Y(0.08)),(X(1.0),Y(0.36))),3.5,n=6)
    winS(0.28,0.62,0.0,[0.5],1.45,1.1,3.7)
    winS(0.28,0.62,0.0,[0.5],1.45,3.75,4.15)
    winS(0.28,0.62,0.0,[0.5],1.05,4.4,6.5)
    winS(0.10,0.84,0.16,[0.14],1.25,0.6,3.3,'door')
    winS(0.10,0.84,0.16,[0.82],1.0,1.2,3.5)
    winE(0.98,0.36,0.74,[0.5],1.55,1.1,3.7)
    winE(0.98,0.36,0.74,[0.30,0.70],0.95,4.4,6.5)
    winE(0.84,0.16,0.92,[0.14,0.88],1.0,1.2,3.5)
    winN(0.10,0.84,0.92,[0.2,0.5,0.8],1.0,1.2,3.5)
    winN(0.10,0.84,0.92,[0.2,0.5,0.8],0.95,4.0,5.6)
    winW(0.10,0.16,0.92,[0.2,0.5,0.8],1.0,1.2,3.5)
    winW(0.10,0.16,0.92,[0.2,0.5,0.8],0.95,4.0,5.6)
    # dentiled heads: thin trim strips over main windows; water table
    band(0.10,0.84,0.16,0.92,0.8,1.05,mat='trim',off=0.09)
    band(0.10,0.84,0.16,0.92,3.85,4.05,mat='trim',off=0.08)
    chim(0.45,0.6,7.0,9.3,w=0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories + steep gables from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
