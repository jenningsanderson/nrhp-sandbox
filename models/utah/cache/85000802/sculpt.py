#!/usr/bin/env python3
"""Logan Municipal Slaughterhouse (265 N. 600 West, Logan).
Evidence: 1934 Logan Municipal Slaughterhouse: 2-story box-like yellow-brick structure, projecting office wing at one corner, flat roof, heavy projecting wooden cornice, massive chimney at corner of front wing, 1-story grey-brick addition. Photo p.1 viewed (packing plant, office wing, tall stack).
MATCH: Point-in-footprint 1275 m2 score 90 but trace merges whole plant; historic block+office wing modelled in south portion, do not fill merged trace, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="85000802"; NAME='Logan Municipal Slaughterhouse'; GERS="d1a1691c-e908-4b04-ad25-6c84ab5d6fde"
ANG=0; EAVE=7.4; TOTAL=8.1
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.85042901, 41.73705795)
FOOTPRINTS=[
 {'gersId': 'd1a1691c-e908-4b04-ad25-6c84ab5d6fde', 'version': 2, 'outline': [[-111.8502398, 41.7371615], [-111.8502345, 41.737272], [-111.8505924, 41.7372814], [-111.8505973, 41.7371767], [-111.8505676, 41.7371759], [-111.8505783, 41.7369469], [-111.8506137, 41.7369478], [-111.8506184, 41.7368462], [-111.8502668, 41.736837], [-111.8502618, 41.7369433], [-111.8502939, 41.7369441], [-111.8502836, 41.7371626], [-111.8502398, 41.7371615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000007cb031546af65bc0662fdb4e5bde444094dbf63d6af65bc0d520cced5ede4440790e1b1b70f65bc07c79a63c5fde44403864a82f70f65bc0c5ef5cce5bde4440624216b36ff65bc01ef3a6c75bde4440fc4bf7df6ff65bc0bd31a94654de4440e4c1717470f65bc0f9ed354e54de44400e58288870f65bc04897edf950de4440f9b770c56af65bc0cbbdc0ac50de4440700278b06af65bc0cf40762854de4440401f1b376bf65bc0763d2c2f54de4440cf94e70b6bf65bc0cb6a15585bde44407cb031546af65bc0662fdb4e5bde4440',-111.85042901,41.73705795)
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
    # Stage 5: historic block shrunk in whole-plant trace, wooden cornice, grey addition
    vol(0.10,0.68,0.08,0.50,0,7.4); flat(0.10,0.68,0.08,0.50,7.4,par=0.35)
    band(0.10,0.68,0.08,0.50,6.9,7.45,mat='accent',off=0.22)
    vol(0.60,0.88,0.02,0.32,0,5.6); flat(0.60,0.88,0.02,0.32,5.6,par=0.3)
    band(0.60,0.88,0.02,0.32,5.2,5.6,mat='accent',off=0.16)
    vol(0.68,0.92,0.32,0.58,0,3.8,mat='roof'); flat(0.68,0.92,0.32,0.58,3.8,par=0.25)
    winS(0.10,0.68,0.08,[0.12,0.28,0.44,0.60,0.76,0.92],1.35,1.2,3.5)
    winS(0.10,0.68,0.08,[0.12,0.28,0.44,0.60,0.76,0.92],1.35,4.7,6.8)
    winS(0.60,0.88,0.02,[0.3],1.6,0.3,3.1,'door')
    winS(0.60,0.88,0.02,[0.68],1.4,1.1,3.3)
    winS(0.60,0.88,0.02,[0.3,0.68],1.2,3.9,5.2)
    winE(0.88,0.02,0.32,[0.3,0.7],1.15,1.1,3.3)
    winE(0.92,0.32,0.58,[0.3,0.7],1.2,1.0,3.2)
    winN(0.10,0.68,0.50,[0.15,0.35,0.55,0.75,0.92],1.3,1.2,3.5)
    winN(0.10,0.68,0.50,[0.15,0.35,0.55,0.75,0.92],1.3,4.7,6.8)
    winW(0.10,0.08,0.50,[0.22,0.5,0.78],1.25,1.2,3.5)
    winW(0.10,0.08,0.50,[0.22,0.5,0.78],1.25,4.7,6.8)
    cyl(0.86,0.40,0.95,0,16.0,mat='wall',seg=14)
    cyl(0.86,0.40,1.1,15.4,16.0,mat='accent',seg=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story industrial block + stack from photo; flat roof kept flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
