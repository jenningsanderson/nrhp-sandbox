#!/usr/bin/env python3
"""Moquin's Bakery (97000645), Burlington, Chittenden County, VT.
Evidence: Moquin's Bakery, 2-story flat-roof brick industrial c.128x121ft 7x13 bays, 1-story north/south appendages, brick pilasters, corbeled belt/parapet, terra-cotta coping, skylight rear, segmental-arch windows.
Match: Chosen 7a5f792e score 90.0, dist 0.0m, area 1274m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 786d328b (25, 15m), 4bbf8db8 (20, 20m).
Footprint problem: none; point-in footprint, appendages merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 92 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="97000645"; NAME="Moquin's Bakery"; GERS="7a5f792e-531b-4ee5-9719-83cb7fbde4c8"
ANG=92; EAVE=8.4; TOTAL=9.85; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.21623191666667, 44.486958066666666)
FOOTPRINTS=[{'gersId': '7a5f792e-531b-4ee5-9719-83cb7fbde4c8', 'version': 1, 'outline': [[-73.2164651, 44.4871546], [-73.2164493, 44.4868788], [-73.2164464, 44.4868296], [-73.2160034, 44.4868426], [-73.2160053, 44.4868753], [-73.216022, 44.4871675], [-73.2164651, 44.4871546]]}]
U0,U1,V0,V1=(-13.6, 22.55, -17.69, 17.75)  # footprint bounds in frame (m)
BANDS=[(0.9, 3.6), (4.8, 7.8)]; BAYS_FRONT=7; BAYS_SIDE=13; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006c4e6f90da4d52c0488cf9145b3e46407e2f2a4eda4d52c0d08e650b523e464090550042da4d52c0c55cad6e503e4640cab4ecffd24d52c05aa6badb503e4640d0d0e407d34d52c0775d09ee513e4640db4df04dd34d52c0481630815b3e46406c4e6f90da4d52c0488cf9145b3e4640",-73.21623191666667,44.486958066666666)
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
    # ---- stage 5 fix: pilasters, corbeled belt and terra-cotta coping, 1-story appendages and rear skylight; regular segmental-arch dark windows on all sides (was corner stripes).
    a,b,c,d=uc-17,uc+17,vc-16,vc+16   # c.128x121ft bakery block
    BLOCK(a,b,c,d,EAVE,9.3,'flat')
    GRID(a,b,c,d,13,7,[(0.9,3.6),(4.8,7.8)],'arch',w=1.45,door=False)
    s.win(SEG(FRONT,a,b,c,d),0.5,1.9,0.15,3.4,'arch')
    s.band(a,b,c,d,4.05,4.5,mat='trim',off=0.12)   # corbeled belt
    s.band(a,b,c,d,EAVE-0.05,EAVE+0.35,mat='trim',off=0.14)  # terra-cotta coping
    for i in range(14):  # brick pilasters between front bays
        u=a+(b-a)*i/13
        s.box(u-0.32,u+0.32,d-0.02,d+0.26,0.6,EAVE,mat='wall')
    for sgn in (-1,1):  # 1-story appendages
        cc,dd=(c-5.0,c) if sgn<0 else (d,d+5.0)
        BLOCK(uc-10,uc+10,cc,dd,4.0,4.7,'flat')
        WINS(SEG('N' if sgn>0 else 'S',uc-10,uc+10,cc,dd),[(i+0.5)/7 for i in range(7)],1.3,0.9,3.2,'arch')
    s.box(uc-6,uc+2,vc-12,vc-6,9.25,9.85,mat='accent')  # rear skylight
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
