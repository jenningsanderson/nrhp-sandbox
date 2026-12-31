#!/usr/bin/env python3
"""Lewiston Community Building (29 S. Main St., Lewiston).
Evidence: Lewiston Community Building: nomination Text PDF in NPS host is a wrong-document scan (Los Ojos Hatchery, NM) — labelled; form from Photos p.1 viewed: large 2-story dark brick flat-roofed community block, regular rectangular window bays both floors, central entrance with canopy/sign band, slightly projecting corner/end bays, long side elevation with tall narrow windows. Inference: PWA-era brick detailing, parapet coping.
MATCH: Score 39.5, 0.5 m, margin 11.4; accepted. 1171 m2 large block fits photo.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="85000799"; NAME='Lewiston Community Building'; GERS="5195fc9f-73bd-4b8d-bc2f-51b0f9c79a52"
ANG=0; EAVE=7.6; TOTAL=8.3
WALL=[0.48, 0.3, 0.24, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.85623458, 41.97538104)
FOOTPRINTS=[
 {'gersId': '5195fc9f-73bd-4b8d-bc2f-51b0f9c79a52', 'version': 2, 'outline': [[-111.8562376, 41.9755969], [-111.8564856, 41.975595], [-111.8564799, 41.9751914], [-111.8560537, 41.9751947], [-111.856055, 41.9752892], [-111.8561636, 41.9752883], [-111.8561657, 41.9754467], [-111.8562355, 41.9754461], [-111.8562376, 41.9755969]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000c166ca98ccf65bc01ccaf55be0fc4440ad5ffaa8d0f65bc01092054ce0fc44409b0b1291d0f65bc0942b6112d3fc4440ab477595c9f65bc0c4dd0f2ed3fc4440f224e99ac9f65bc02d12c946d6fc4440a4816962cbf65bc0f2553c3fd6fc44403f5d386bcbf65bc0ddbefd6fdbfc4440268bfb8fccf65bc06041f56adbfc4440c166ca98ccf65bc01ccaf55be0fc4440',-111.85623458,41.97538104)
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
    # Stage 5: projecting corner/end bays + piers, enlarged bays, canopy/sign band.
    # Correct Section 7 not in cache (wrong-document PDF); form from photo, labelled.
    vol(0.06,0.94,0.08,0.92,0,7.6); flat(0.06,0.94,0.08,0.92,7.6,par=0.5)
    for u0,u1 in ((0.02,0.18),(0.82,0.98)):
        vol(u0,u1,0.04,0.96,0,7.9); flat(u0,u1,0.04,0.96,7.9,par=0.45)
    vol(0.40,0.60,0.0,0.10,0,8.1); flat(0.40,0.60,0.0,0.10,8.1,par=0.4)
    slab(0.36,0.64,-0.03,0.03,3.55,3.85,mat='accent')
    winS(0.40,0.60,0.0,[0.5],2.6,0.3,3.5,'door')
    for fu in (0.18,0.29,0.40,0.60,0.71,0.82):
        slab(fu-0.006,fu+0.006,0.06,0.095,0,7.6,mat='wall')
    winS(0.06,0.94,0.08,[0.12,0.235,0.345,0.655,0.765,0.88],1.8,1.1,3.6)
    winS(0.06,0.94,0.08,[0.12,0.235,0.345,0.5,0.655,0.765,0.88],1.8,4.5,7.0)
    winE(0.98,0.04,0.96,[0.14,0.32,0.5,0.68,0.86],1.7,1.1,3.8)
    winE(0.98,0.04,0.96,[0.14,0.32,0.5,0.68,0.86],1.7,4.5,7.0)
    winW(0.02,0.04,0.96,[0.14,0.32,0.5,0.68,0.86],1.7,1.1,3.8)
    winW(0.02,0.04,0.96,[0.14,0.32,0.5,0.68,0.86],1.7,4.5,7.0)
    winN(0.06,0.94,0.92,[0.12,0.3,0.5,0.7,0.88],1.7,1.1,3.6)
    winN(0.06,0.94,0.92,[0.12,0.3,0.5,0.7,0.88],1.7,4.5,7.0)
    band(0.06,0.94,0.08,0.92,3.95,4.15,mat='wall',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories from photo; flat roof kept flat. Text PDF wrong-document, heights inference.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
