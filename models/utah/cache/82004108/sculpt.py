#!/usr/bin/env python3
"""Lee, John E., House (123 W. Center St., Hyde Park).
Evidence: 2-story brick modified-L house, stone foundation, hipped central mass, gabled bays south+east, front gable wood-shingled with half-round window, 3 sash windows behind 4 cast-iron Corinthian columns with flat entablature/balcony, three-sided bay with balcony above, wrap porch on 4 Doric columns, double front door, yellow-brick/stone lintels. Photo p.1 viewed (front gable, bay, porch right). Front taken south (inference).
MATCH: Nearest 9.6 m, score 30.4 (<34), margin 2.9 over 12.5 m candidate; size 221 m2 fits large 2-story house, assumptive nearest-convergence, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="82004108"; NAME='Lee, John E., House'; GERS="3d9f604f-92d7-4cd2-851b-3f2d255f9eb4"
ANG=0; EAVE=6.6; TOTAL=10.2
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.82224077, 41.79941017)
FOOTPRINTS=[
 {'gersId': '3d9f604f-92d7-4cd2-851b-3f2d255f9eb4', 'version': 2, 'outline': [[-111.8221719, 41.7994961], [-111.8223135, 41.7994944], [-111.8223096, 41.7993242], [-111.8221681, 41.799326], [-111.8221719, 41.7994961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002c8ce3769ef45bc0c86361e355e64440cc63cdc8a0f45bc0e6aa1ed555e64440f5cb71b8a0f45bc060f3604150e644402054f3669ef45bc0d76b7a5050e644402c8ce3769ef45bc0c86361e355e64440',-111.82224077,41.79941017)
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
    vol(0.08,0.92,0.22,0.97,0,6.6); hip(0.08,0.92,0.22,0.97,6.6,9.3,inset=3.0)
    vol(0.18,0.62,0.0,0.30,0,7.4); gable(0.18,0.62,0.0,0.30,7.4,10.2,axis='v')
    vol(0.62,0.95,0.30,0.62,0,6.6); gable(0.62,0.95,0.30,0.62,6.6,8.8,axis='u')
    # three-sided bay (prism) with balcony above
    bay=[(X(0.24),Y(0.10)),(X(0.32),Y(-0.03)),(X(0.50),Y(-0.03)),(X(0.58),Y(0.10))]
    s.prism(bay,0,3.4,mat='wall',cap='trim')
    for i in range(3):
        s.win((bay[i],bay[i+1]),0.5,1.15,1.0,3.1)
        s.rail((bay[i],bay[i+1]),3.55,4.4,n=6)
    slab(0.22,0.60,-0.04,0.12,3.4,3.58,mat='trim')
    # 4 Corinthian columns + entablature in front of 3 upper sash (front gable)
    for fu in (0.24,0.35,0.46,0.57): s.column(X(fu),Y(-0.01),3.58,6.9,r=0.14)
    slab(0.20,0.61,-0.03,0.03,6.9,7.25,mat='trim')
    winS(0.18,0.62,0.0,[0.22,0.5,0.78],1.1,3.95,6.5)
    winS(0.18,0.62,0.0,[0.5],1.35,7.7,9.4,'disc')
    winS(0.62,0.95,0.30,[0.5],1.4,0.4,3.0,'door')
    porch(0.60,0.98,0.02,0.30,0.55,3.5,edge='SE',cols=5,roof='hip')
    winE(0.95,0.30,0.97,[0.15,0.38,0.62,0.86],1.05,1.2,3.3)
    winE(0.95,0.30,0.97,[0.15,0.38,0.62,0.86],1.05,4.3,6.3)
    winW(0.08,0.22,0.97,[0.18,0.42,0.66,0.88],1.05,1.2,3.3)
    winW(0.08,0.22,0.97,[0.18,0.42,0.66,0.88],1.05,4.3,6.3)
    winN(0.08,0.92,0.97,[0.15,0.38,0.62,0.85],1.05,1.2,3.3)
    winN(0.08,0.92,0.97,[0.15,0.38,0.62,0.85],1.05,4.3,6.3)
    band(0.08,0.92,0.22,0.97,3.5,3.68,mat='wall')
    chim(0.16,0.85,7.5,10.0,w=0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + front gable scaled from photo; Overture height 5.07 m ML below eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
