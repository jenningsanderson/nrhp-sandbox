#!/usr/bin/env python3
"""Winooski Block (74000210), Winooski, Chittenden County, VT.
Evidence: 1867 Winooski Block, 3-story brick common bond, 18 bays front x 6 deep, flat roof, bracketed wood cornice raised central arch with lettering (plain band), cast-iron window caps/sills, storefronts.
Match: Chosen 819cca43 score 64.5, dist 0.5m, area 913m2, named 'Winooski Block'; evidence ['dist 0.5m', "name-sim 1.00 'Winooski Block'"]. Rejected neighbours: 3c8696fa (32, 8m), 7cbb2715 (28, 12m).
Footprint problem: none; named footprint 0.5m from point
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 1 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="74000210"; NAME='Winooski Block'; GERS="819cca43-5e9f-4f59-90c6-9a22a63c7de1"
ANG=1; EAVE=10.2; TOTAL=12.3; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.18595566666666, 44.4915849)
FOOTPRINTS=[{'gersId': '819cca43-5e9f-4f59-90c6-9a22a63c7de1', 'version': 3, 'outline': [[-73.186358, 44.4914787], [-73.1857425, 44.4914846], [-73.1857446, 44.491595], [-73.1857456, 44.4916525], [-73.1857821, 44.4916521], [-73.1863612, 44.4916465], [-73.186358, 44.4914787]]}]
U0,U1,V0,V1=(-32.15, 16.81, -11.38, 7.37)  # footprint bounds in frame (m)
BANDS=[(0.7, 3.6), (4.6, 7.0), (7.8, 9.8)]; BAYS_FRONT=18; BAYS_SIDE=6; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000045d61a4aed4b52c01e9727c6e83e46408cbe8234e34b52c06bbea5f7e83e4640279a513de34b52c045f0bf95ec3e46400f588341e34b52c0923f1878ee3e4640a9eb9adae34b52c03f41bd74ee3e464092cf8657ed4b52c0b058c345ee3e464045d61a4aed4b52c01e9727c6e83e4640",-73.18595566666666,44.4915849)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2

    # ---- stage-5 helpers (explicit rects in footprint frame; front=FRONT)
    def SEG(side,a,b,c,d):
        return {'N':((a,d),(b,d)),'S':((b,c),(a,c)),'E':((b,c),(b,d)),'W':((a,d),(a,c))}[side]
    def WINS(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def GRID(a,b,c,d,fb,sb,bands,kind='rect',w=1.0,door=True):
        back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
        sides=('E','W') if FRONT in 'NS' else ('N','S')
        for bi,(h0,h1) in enumerate(bands):
            for i in range(fb):
                t=(i+0.5)/fb
                if bi==0 and door and abs(t-0.5)<0.6/fb:
                    s.win(SEG(FRONT,a,b,c,d),t,1.5,0.15,min(h1,2.9),'door')
                else: s.win(SEG(FRONT,a,b,c,d),t,w,h0,h1,kind)
            WINS(SEG(back,a,b,c,d),[(i+0.5)/fb for i in range(fb)],w,h0,h1,kind)
            for sd in sides:
                WINS(SEG(sd,a,b,c,d),[(i+0.5)/sb for i in range(sb)],w,h0,h1,kind)
    def BLOCK(a,b,c,d,eave,ridge=None,roof='gable_u',mat='wall',inset=None):
        s.walls(a,b,c,d,0,eave,mat=mat)
        if roof=='gable_u': s.roof_gable(a,b,c,d,eave,ridge,axis='u',gable=mat)
        elif roof=='gable_v': s.roof_gable(a,b,c,d,eave,ridge,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,eave,ridge,inset=inset or min(b-a,d-c)*0.32)
        elif roof=='flat':
            s.box(a-0.15,b+0.15,c-0.15,d+0.15,eave,ridge or eave+0.5,mat='roof')
            s.band(a,b,c,d,eave-0.4,eave,mat='trim',off=0.1)
        elif roof=='mansard':  # steep hip + flat cap
            s.roof_hip(a,b,c,d,eave,ridge,inset=inset or 2.4)
            s.box(a+2.0,b-2.0,c+2.0,d-2.0,ridge-0.25,ridge+0.15,mat='roof')
        elif roof=='gambrel':  # steep lower hip, upper gable
            s.roof_hip(a,b,c,d,eave,eave+(ridge-eave)*0.55,inset=1.6)
            ia,ib,ic,id2=a+1.4,b-1.4,c+1.4,d-1.4
            s.walls(ia,ib,ic,id2,eave+(ridge-eave)*0.4,ridge-1.2,mat=mat)
            s.roof_gable(ia,ib,ic,id2,ridge-1.2,ridge,axis='u' if b-a>=d-c else 'v',gable=mat)
        s.band(a,b,c,d,0,0.6,mat='accent',off=0.07)       # foundation
        s.band(a,b,c,d,eave-0.36,eave,mat='trim',off=0.09) # cornice/entablature
    def PORCH(a,b,c,d,width,depth=1.9,deck=0.35,roofh=3.1,levels=1):
        # front-centred porch/veranda with columns + shed roof slab(s)
        for lv in range(levels):
            ph=deck+lv*(roofh-deck+0.25); pr=ph+roofh-deck
            if FRONT in 'NS':
                pa,pb=uc-width/2,uc+width/2; pv=d if FRONT=='N' else c; sgn=1 if FRONT=='N' else -1
                lo,hi=min(pv,pv+sgn*depth),max(pv,pv+sgn*depth)
                s.box(pa,pb,lo,hi,ph-0.3,ph,mat='trim')
                s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*(depth+0.2)),max(pv,pv+sgn*(depth+0.2)),pr,pr+0.26,mat='roof')
                n=max(2,int(width//2.4))
                for i in range(n+1): s.column(pa+width*i/n,pv+sgn*(depth-0.25),ph,pr,r=0.12)
            else:
                pa,pb=vc-width/2,vc+width/2; pu=b if FRONT=='E' else a; sgn=1 if FRONT=='E' else -1
                lo,hi=min(pu,pu+sgn*depth),max(pu,pu+sgn*depth)
                s.box(lo,hi,pa,pb,ph-0.3,ph,mat='trim')
                s.box(min(pu,pu+sgn*(depth+0.2)),max(pu,pu+sgn*(depth+0.2)),pa-0.15,pb+0.15,pr,pr+0.26,mat='roof')
                n=max(2,int(width//2.4))
                for i in range(n+1): s.column(pu+sgn*(depth-0.25),pa+width*i/n,ph,pr,r=0.12)
    def SHUTTERS(a,b,c,d,n,bands):
        # dark louvered shutter panels flanking front windows
        seg=SEG(FRONT,a,b,c,d); L=abs(seg[1][0]-seg[0][0])+abs(seg[1][1]-seg[0][1])
        for h0,h1 in bands:
            for i in range(n):
                t=(i+0.5)/n
                if h0<1 and abs(t-0.5)<0.6/n: continue
                for dt in (-0.85/L,0.85/L):
                    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t+dt,0.5,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'accent',0.06)
    def FANLIGHT(a,b,c,d,h=2.9):
        seg=SEG(FRONT,a,b,c,d)
        s.win(seg,0.5,1.5,h,h+0.75,'arch')
        L=abs(seg[1][0]-seg[0][0])+abs(seg[1][1]-seg[0][1])
        for dt in (-1.05/L,1.05/L): s.win(seg,0.5+dt,0.35,0.2,h)
    # ---- stage 5 fix: regular 18-bay front (dark sash, cast-iron-trim frames) on all elevations incl. sides, bracketed cornice, raised central arch with plain lettering band, 9 storefronts at grade.
    a,b,c,d=uc-23,uc+23,vc-8,vc+8   # 18-bay x 6-deep brick block
    BLOCK(a,b,c,d,EAVE,11.0,'flat')
    GRID(a,b,c,d,18,6,[(4.6,7.0),(7.8,9.8)],'rect',w=1.15,door=False)
    WINS(SEG(FRONT,a,b,c,d),[(i+0.5)/9 for i in range(9)],3.4,0.6,3.7)  # storefronts
    s.win(SEG(FRONT,a,b,c,d),0.5,1.7,0.15,3.4,'door')
    WINS(SEG('S',a,b,c,d),[(i+0.5)/12 for i in range(12)],1.1,0.9,3.4)
    for sd in ('N','S','E','W'): s.brackets(SEG(sd,a,b,c,d),10.15,n=36 if sd in 'NS' else 12)
    # raised central arch + plain lettering band on front parapet
    s.box(uc-3.2,uc+3.2,d-0.1,d+0.55,EAVE,12.3,mat='wall')
    s.win(((uc-3.2,d+0.55),(uc+3.2,d+0.55)),0.5,2.2,10.35,11.9,'arch')
    s.box(uc-2.6,uc+2.6,d+0.5,d+0.62,11.95,12.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
