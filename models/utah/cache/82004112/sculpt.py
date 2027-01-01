#!/usr/bin/env python3
"""Providence LDS Chapel and Meetinghouse (20 S. Main St., Providence).
Evidence: One-story stone Greek Revival temple-form meeting hall, gable roof, 4 bays long, entrance on gable end (west) centered between 2 windows, 4 evenly spaced round-arched multi-pane windows north wall, 22-in rubble walls, rusticated quoins, boxed cornice with returns, semicircular pediment motif, ram's-head arch over entrance; later additions removed 2 south windows. Photo p.1 viewed (hall + large later additions).
MATCH: Point-in-footprint 827 m2 score 90 but trace merges hall with later meetinghouse additions (photo); original hall modelled in west portion only, do not fill merged trace, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="82004112"; NAME='Providence LDS Chapel and Meetinghouse'; GERS="fe1ac5a4-851d-45c7-9dce-d03787e77449"
ANG=0; EAVE=5.2; TOTAL=8.8
WALL=[0.62, 0.57, 0.49, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='stone'
ANCHOR=(-111.81721892, 41.70765647)
FOOTPRINTS=[
 {'gersId': 'fe1ac5a4-851d-45c7-9dce-d03787e77449', 'version': 2, 'outline': [[-111.8172658, 41.7077783], [-111.8174709, 41.7077763], [-111.8174692, 41.707675], [-111.8173701, 41.7076759], [-111.8173669, 41.7074861], [-111.8171958, 41.7074878], [-111.817195, 41.7074405], [-111.817108, 41.7074413], [-111.8171108, 41.7076111], [-111.8170788, 41.7076114], [-111.8170798, 41.7076667], [-111.8171068, 41.7076664], [-111.8171073, 41.7076967], [-111.8171334, 41.7076965], [-111.8171348, 41.707786], [-111.8172432, 41.7077851], [-111.8172429, 41.7077678], [-111.8172611, 41.7077676], [-111.8172658, 41.7077783]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000013000000eac836154ef45bc0c4a8b57a98da4440a13b777151f45bc023b1ee6998da444030df556a51f45bc031992a1895da44409c0eaeca4ff45bc06c55b71f95da44404e1542bd4ff45bc0f2ef8ee78eda44406ddb9cef4cf45bc0d5a8d1f58eda44401add41ec4cf45bc0d5ae09698dda444033535a7f4bf45bc07cabbf6f8dda444056cd188b4bf45bc0af64220093da44405110e1044bf45bc06da3a60293da444039ce12094bf45bc0ef7b8ad294da4440b6d5517a4bf45bc0313d06d094da4440aab46a7c4bf45bc05afe32ce95da4440095ee3e94bf45bc0307f85cc95da44401b9bc2ef4bf45bc088484dbb98da444037386cb64df45bc04d8cc0b398da4440d8182ab54df45bc0b814a12298da4440c03280014ef45bc08e95f32098da4440eac836154ef45bc0c4a8b57a98da4440',-111.81721892,41.70765647)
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
    # Stage 5: hall shrunk to ~15.7x10.3 m 4-bay temple form inside merged trace
    vol(0.08,0.56,0.36,0.63,0,5.2); gable(0.08,0.56,0.36,0.63,5.2,8.6,axis='u',over=0.4)
    # cornice returns + quoins (thin wall-material corner strips, beige trim reduced)
    for fu in (0.08,0.56):
        for fv in (0.36,0.63): slab(fu-0.008,fu+0.008,fv-0.012,fv+0.012,0,5.2,mat='trim')
    band(0.08,0.56,0.36,0.63,4.95,5.2,mat='trim',off=0.14)
    slab(0.055,0.09,0.34,0.40,4.7,5.35,mat='trim'); slab(0.055,0.09,0.59,0.65,4.7,5.35,mat='trim')
    winW(0.08,0.36,0.63,[0.5],1.9,0.3,3.9,'arch')
    winW(0.08,0.36,0.63,[0.5],1.5,0.3,3.4,'door')
    winW(0.08,0.36,0.63,[0.16,0.84],1.25,1.5,4.5,'arch')
    winW(0.08,0.36,0.63,[0.5],1.1,5.6,7.2,'disc')
    winN(0.08,0.56,0.63,[0.14,0.38,0.62,0.86],1.3,1.5,4.6,'arch')
    winS(0.08,0.56,0.36,[0.14,0.38,0.62,0.86],1.3,1.5,4.6,'arch')
    winE(0.56,0.36,0.63,[0.28,0.72],1.25,1.5,4.6,'arch')
    stepsW(0.08,0.36,0.63,t=0.5,w=2.6,top=0.5)
    chim(0.48,0.495,7.2,9.0,w=0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tall one-story hall scaled from photo; Overture height 5.24 m ML near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
