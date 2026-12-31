#!/usr/bin/env python3
"""Winterbotham Estate (75000140), Burlington, Chittenden County, VT.
Evidence: Winterbotham Estate / Skiff Hall, c.1820 2.5-story brick house c.1845/1855 additions, connected carriage barn/stable and law office separate, slate/metal gable roofs, classical entry/porch, sash windows.
Match: Chosen c2409472 score 90.0, dist 0.0m, area 551m2, named 'Skiff Hall'; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 8b55c26f (2, 38m), 53533068 (0, 273m).
Footprint problem: named 'Skiff Hall' point-in; estate house+wings merged in outline, outbuildings not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 99 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="75000140"; NAME='Winterbotham Estate'; GERS="c2409472-e24e-4f22-b9d4-8a7402631e82"
ANG=99; EAVE=7.2; TOTAL=13.0; FRONT="S"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.20570774761904, 44.4756147047619)
FOOTPRINTS=[{'gersId': 'c2409472-e24e-4f22-b9d4-8a7402631e82', 'version': 1, 'outline': [[-73.2057709, 44.4754084], [-73.2056782, 44.475412], [-73.2056797, 44.4754278], [-73.2056601, 44.4754283], [-73.205661, 44.4755358], [-73.2055876, 44.4755375], [-73.2055907, 44.475604], [-73.2056231, 44.4756033], [-73.2056255, 44.475657], [-73.205665, 44.4756561], [-73.205666, 44.4756786], [-73.2056682, 44.4757247], [-73.2056283, 44.4757257], [-73.2056313, 44.4757907], [-73.2058238, 44.4757861], [-73.2058214, 44.4757354], [-73.2058604, 44.4757345], [-73.2058562, 44.4756437], [-73.2057944, 44.4756451], [-73.2057918, 44.4755869], [-73.2057791, 44.4755872], [-73.2057709, 44.4754084]]}]
U0,U1,V0,V1=(-22.5, 20.15, -9.04, 11.15)  # footprint bounds in frame (m)
BANDS=[(1.0, 3.0), (4.2, 6.4)]; BAYS_FRONT=5; BAYS_SIDE=6; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000016000000fc7db5592b4d52c0311fb52eda3c464002a0e5d4294d52c01f10e84cda3c4640df3c30db294d52c0fb4d72d1da3c4640e5e5fa88294d52c0e30ba4d5da3c46400344c18c294d52c0e2896a5bde3c4640a49de458284d52c0c442ad69de3c46402737e565284d52c063ec8497e03c46405673caed284d52c052afa591e03c4640506edbf7284d52c0868e1d54e23c4640a33b889d294d52c04bd2904ce23c46408bf9b9a1294d52c01b344f09e33c4640f134f4aa294d52c02033068ce43c464074e89903294d52c0f0ae6994e43c46402c222f10294d52c0d71eacb5e63c4640436f96372c4d52c019b2158fe63c46404974852d2c4d52c05546c8e5e43c4640a86219d12c4d52c01a8a3bdee43c464072ab7bbf2c4d52c033068ce4e13c4640cc6c46bc2b4d52c057804af0e13c46403db25eb12b4d52c0f9f31208e03c4640d22c1a7c2b4d52c0b732970ae03c4640fc7db5592b4d52c0311fb52eda3c4640",-73.20570774761904,44.4756147047619)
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
    # ---- stage 5 fix: main brick house with two white hip-roofed wings (was one all-red block), cupola, 2-story porch, three brick chimneys, regular dark sash.
    a,b,c,d=uc-8,uc+8,vc-5.5,vc+5.5   # 2.5-story brick main house
    BLOCK(a,b,c,d,EAVE,10.8,'gable_u')
    GRID(a,b,c,d,5,3,[(1.0,3.0),(4.2,6.4)],'rect',w=1.05)
    for sgn in (-1,1):  # white wings, hip roofs
        wa,wb=(a-7.5,a) if sgn<0 else (b,b+7.5)
        BLOCK(wa,wb,c+0.8,d-0.8,5.2,7.6,'hip',mat='trim')
        WINS(SEG(FRONT,wa,wb,c+0.8,d-0.8),[0.25,0.5,0.75],1.0,1.0,3.0)
        WINS(SEG(FRONT,wa,wb,c+0.8,d-0.8),[0.25,0.5,0.75],1.0,3.6,5.0)
    PORCH(a,b,c,d,8.0,depth=2.1,deck=0.4,roofh=3.4,levels=2)  # 2-story porch
    s.box(uc-1.1,uc+1.1,vc-1.1,vc+1.1,10.3,11.9,mat='trim')     # cupola
    s.pyramid(uc,vc,1.35,1.35,11.9,13.0)
    for u in (a+2.5,b-2.5): s.chimney(u,vc,9.4,11.5,w=0.9,mat='wall')
    s.chimney(uc+5,vc,9.4,11.3,w=0.85,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
