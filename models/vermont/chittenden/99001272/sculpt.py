#!/usr/bin/env python3
"""Howard Mortuary Chapel (99001272), Burlington, Chittenden County, VT.
Evidence: Howard Mortuary Chapel, High Victorian Gothic redstone ashlar, limestone trim/watertable, steep purple slate gable banded shingles, entrance porch/bellcote east front, buttresses, stained-glass lancets, 3-bay east wall.
Match: Chosen cdc280e0 score 25.0, dist 120.2m, area 136m2, named 'Howard Mortuary Chapel'; evidence ["name-sim 1.00 'Howard Mortuary Chapel'"]. Rejected neighbours: 72ccbec2 (32, 8m), 7a223907 (13, 27m).
Footprint problem: reassigned named 'Howard Mortuary Chapel' 120m from offset point; top candidate near cemetery gate rejected
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 29 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="99001272"; NAME='Howard Mortuary Chapel'; GERS="cdc280e0-8d46-472e-bfea-e8e8e6f8a0a9"
ANG=29; EAVE=5.8; TOTAL=12.9; FRONT="E"
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.38, 0.32, 0.42, 1]; ACCENT=[0.3, 0.24, 0.44, 1]; TEXTURE="ashlar"
ANCHOR=(-73.2291894, 44.492442475000004)
FOOTPRINTS=[{'gersId': 'cdc280e0-8d46-472e-bfea-e8e8e6f8a0a9', 'version': 1, 'outline': [[-73.2290847, 44.4924315], [-73.229146, 44.4925113], [-73.2292941, 44.4924535], [-73.2292328, 44.4923736], [-73.2290847, 44.4924315]]}]
U0,U1,V0,V1=(-6.7, 6.71, -5.1, 5.09)  # footprint bounds in frame (m)
BANDS=[(1.2, 4.8)]; BAYS_FRONT=3; BAYS_SIDE=4; KIND="gothic"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e5a0df52a94e52c09702d2fe073f46409700fc53aa4e52c089343b9c0a3f46409c2a29c1ac4e52c07fa65eb7083f4640eaca0cc0ab4e52c0f7b41e19063f4640e5a0df52a94e52c09702d2fe073f4640",-73.2291894,44.492442475000004)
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
    # ---- stage 5 fix: entrance porch with gable (was slab), bellcote, buttresses, limestone watertable/trim, regular stained-glass lancets, banded slate strips.
    a,b,c,d=uc-6.25,uc+6.25,vc-4.75,vc+4.75
    BLOCK(a,b,c,d,EAVE,10.6,'gable_u')
    GRID(a,b,c,d,3,4,[(1.2,4.8)],'gothic',w=1.15)  # stained-glass lancets
    s.band(a,b,c,d,0.95,1.25,mat='trim',off=0.12)   # limestone watertable
    for sd in ('N','S'):  # buttresses between side lancets + corners
        for i in range(5):
            u=a+(b-a)*i/4; vv=d if sd=='N' else c; sgn=1 if sd=='N' else -1
            s.box(u-0.38,u+0.38,min(vv,vv+sgn*0.8),max(vv,vv+sgn*0.8),0,5.4,mat='wall')
    PORCH(a,b,c,d,4.6,depth=2.0,deck=0.45,roofh=3.4)  # entrance porch
    s.pyramid(b+1.0,vc,1.35,2.55,3.9,5.2)              # porch gable read
    # bellcote on front gable ridge
    s.walls(b-1.5,b-0.1,vc-0.7,vc+0.7,9.9,11.7,mat='trim')
    s.win(((b-0.1,vc-0.7),(b-0.1,vc+0.7)),0.5,0.8,10.4,11.4,'gothic')
    s.pyramid(b-0.8,vc,0.95,0.95,11.7,12.9)
    for h in (7.4,8.6,9.8):  # banded slate shingle strips, approx
        s.band(a+0.4,b-0.4,c+ (h-5.8)/4.8*4.0,d-(h-5.8)/4.8*4.0,h,h+0.18,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
