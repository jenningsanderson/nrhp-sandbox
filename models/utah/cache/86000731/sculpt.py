#!/usr/bin/env python3
"""Richmond Community Building (6 W. Main, Richmond).
Evidence: 1936-37 Richmond Community Building, PWA Moderne/Colonial Revival red brick: front section one story, 2 identical projecting wings connected by narrow hyphen, flat roof, grey concrete coping, rounded moderne corners, 3 brick belt courses below eaves, cast-concrete architrave entrances in each wing, hyphen entrance porch with stylized classical doorway/transom/sidelights; rear west gymnasium parapeted gable roof with concrete-capped piers + stylized finial, east rear lower section. Photo p.1 viewed (wings+hyphen front). Front taken south to Main St (inference).
MATCH: Point-in-footprint, score 90.0, margin 74.4; accepted. Distant 'Richmond City Library' candidate belongs to 84000147, rejected here.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="86000731"; NAME='Richmond Community Building'; GERS="8dfd7c6d-3325-49ca-bc27-6e5b83a02672"
ANG=0; EAVE=4.4; TOTAL=8.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.80917585, 41.92293145)
FOOTPRINTS=[
 {'gersId': '8dfd7c6d-3325-49ca-bc27-6e5b83a02672', 'version': 2, 'outline': [[-111.8091095, 41.9230681], [-111.8093842, 41.9230708], [-111.8093878, 41.9228661], [-111.8093454, 41.9228657], [-111.8093463, 41.9228165], [-111.8090512, 41.9228136], [-111.8090496, 41.9229013], [-111.8089879, 41.9229007], [-111.808986, 41.9230052], [-111.8091106, 41.9230065], [-111.8091095, 41.9230681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000082583673c8f35bc08dbd721827f644408b3963f3ccf35bc03ff2182f27f6444002b27c02cdf35bc0250bf37920f64440c10aa650ccf35bc0d20c987620f64440df686c54ccf35bc0c7dadfd91ef644408832af7ec7f35bc0ea268cc11ef64440e135f977c7f35bc0cb773aa121f6444006572f75c6f35bc04efa319c21f64440003b376dc6f35bc0db04ce0825f644403476d377c8f35bc06abfb51325f6444082583673c8f35bc08dbd721827f64440',-111.80917585,41.92293145)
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
    vol(0.04,0.38,0.04,0.42,0,4.4); flat(0.04,0.38,0.04,0.42,4.4,par=0.35)
    vol(0.62,0.96,0.04,0.42,0,4.4); flat(0.62,0.96,0.04,0.42,4.4,par=0.35)
    vol(0.38,0.62,0.14,0.42,0,4.1); flat(0.38,0.62,0.14,0.42,4.1,par=0.3)
    # rounded Moderne front corners
    for fu in (0.04,0.38,0.62,0.96): cyl(fu,0.04,0.85,0,4.4,seg=12)
    vol(0.06,0.52,0.42,0.96,0,7.4); gable(0.06,0.52,0.42,0.96,7.4,8.7,axis='v',over=0.3)
    vol(0.52,0.94,0.42,0.88,0,5.2); flat(0.52,0.94,0.42,0.88,5.2,par=0.35)
    # 3 belt courses below eaves (thin, wall/accent - beige trim reduced)
    for h in (3.55,3.85,4.15): band(0.04,0.96,0.04,0.42,h,h+0.14,mat='accent',off=0.08)
    for u0,u1 in ((0.04,0.38),(0.62,0.96)):
        slab((u0+u1)/2-0.045,(u0+u1)/2+0.045,0.02,0.055,0,3.7,mat='trim')
        winS(u0,u1,0.04,[0.5],1.8,0.3,3.3,'door')
        winS(u0,u1,0.04,[0.16,0.84],1.25,1.1,3.6)
    winS(0.38,0.62,0.14,[0.5],1.9,0.3,3.4,'door')
    winS(0.38,0.62,0.14,[0.5],1.6,3.5,4.0)
    porch(0.42,0.58,0.05,0.14,0.35,3.7,edge='S',cols=2,roof='flat',rail=False)
    # gym piers + finial + openings; rear/east rhythm
    for fv in (0.50,0.62,0.74,0.86):
        slab(0.045,0.075,fv-0.012,fv+0.012,0,7.8,mat='wall')
        slab(0.505,0.535,fv-0.012,fv+0.012,0,7.8,mat='wall')
    winW(0.06,0.42,0.96,[0.15,0.38,0.61,0.84],1.35,1.8,6.4)
    winE(0.52,0.42,0.96,[0.15,0.38,0.61,0.84],1.3,1.8,6.4)
    winN(0.06,0.52,0.96,[0.25,0.5,0.75],1.3,1.8,6.4)
    cone(0.29,0.96,0.45,8.2,9.6,seg=8)
    winE(0.94,0.42,0.88,[0.2,0.5,0.8],1.2,1.3,4.2)
    winN(0.52,0.94,0.88,[0.25,0.5,0.75],1.2,1.3,4.2)
    winW(0.04,0.04,0.42,[0.5],1.2,1.1,3.6); winE(0.96,0.04,0.42,[0.5],1.2,1.1,3.6)
    chim(0.85,0.8,5.2,7.2,w=0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front wings 1 story, rear gym taller, from photo/text.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
