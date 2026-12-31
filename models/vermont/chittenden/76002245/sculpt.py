#!/usr/bin/env python3
"""Old Red Mill and Mill House (Boundary Increase) (76002245), Jericho, Chittenden County, VT.
Evidence: Old Red Mill House, 1.5-story frame clapboard house c.60ft west of mill, 3-bay main N-S ridge + center east gable + smaller north wing + storage ell, steep slate striped gable roofs, veranda east/south, bay window, vergeboard.
Match: Chosen 586f5630 score 13.4, dist 26.6m, area 214m2; evidence []. Rejected neighbours: c04c3a04 (90, 0m), f0505177 (6, 34m).
Footprint problem: reassigned west house footprint; top candidate is the mill itself (72000113) rejected for this boundary-increase ref; wings/ell merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 86 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="76002245"; NAME='Old Red Mill and Mill House (Boundary Increase)'; GERS="586f5630-9614-4b4a-bc7c-89bf120a7078"
ANG=86; EAVE=5.2; TOTAL=8.7; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.18, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.999842425, 44.50454184166667)
FOOTPRINTS=[{'gersId': '586f5630-9614-4b4a-bc7c-89bf120a7078', 'version': 1, 'outline': [[-72.9998963, 44.5045177], [-72.9999071, 44.504414], [-72.9997889, 44.5044077], [-72.9997797, 44.5045053], [-72.9997913, 44.5045125], [-72.9997868, 44.5045561], [-72.9998208, 44.5045579], [-72.999816, 44.5046042], [-72.9998545, 44.5046062], [-72.9998499, 44.5046495], [-72.9999019, 44.5046522], [-72.9999159, 44.5045188], [-72.9998963, 44.5045177]]}]
U0,U1,V0,V1=(-14.5, 11.84, -5.27, 5.64)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9)]; BAYS_FRONT=3; BAYS_SIDE=5; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000000df90c4dfe3f52c067e03609944046407262597afe3f52c080d250a390404640d819958afc3f52c0e0ac776e904046401aadfe63fc3f52c04f1432a193404640d214a694fc3f52c02bf697dd934046403d3ec681fc3f52c0a83f564b9540464013776110fd3f52c01fb86f5a954046401f813ffcfc3f52c04e36d4de964046408a90ba9dfd3f52c0ee2d9bef964046402b5a6f8afd3f52c0ac38d55a9840464054ed8964fe3f52c05f6d7b71984046400750429ffe3f52c0cc1b7112944046400df90c4dfe3f52c067e0360994404640",-72.999842425,44.50454184166667)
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
    # ---- stage 5 fix: centre front gable, north wing and storage ell articulated (was one low block), bay/arch window, veranda, vergeboard band, regular sash; striped slate noted, roof kept plain slate.
    a,b,c,d=uc-4.25,uc+4.25,vc-5.0,vc+5.0   # 3-bay main, N-S ridge
    BLOCK(a,b,c,d,5.2,8.2,'gable_v')
    GRID(a,b,c,d,3,4,[(1.0,2.9),(3.5,4.9)],'rect',w=0.95)
    # centre front gable (east gable read) + bay window
    BLOCK(uc-2.5,uc+2.5,c-2.4,c,4.4,6.6,'gable_v')
    s.win(((uc-2.5,c-2.4),(uc+2.5,c-2.4)),0.5,1.6,0.9,3.2,'arch')
    # north wing + storage ell
    BLOCK(a-6.5,a,vc-3.5,vc+3.5,3.8,6.0,'gable_u')
    WINS(SEG(FRONT,a-6.5,a,vc-3.5,vc+3.5),[0.3,0.7],0.95,0.9,2.7)
    BLOCK(b,b+5.0,vc+0.5,vc+5.0,3.2,5.0,'gable_u')
    PORCH(a,b,c,d,8.5,depth=1.8,deck=0.35,roofh=2.9)  # veranda, front
    s.band(a,b,c,d,5.0,5.28,mat='trim',off=0.16)       # vergeboard band
    s.chimney(uc,vc+2.5,6.8,8.7,w=0.8,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
