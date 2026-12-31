#!/usr/bin/env python3
"""Burlington Montgomery Ward Building (91000673), Burlington, Chittenden County, VT.
Evidence: Burlington Montgomery Ward Building, flat-roof brick side/rear walls, terra-cotta front, 3-bay storefront, signboard/awning (plain band), elevator penthouse NE, integral chimney SE, large display/upper windows.
Match: Chosen e24992e6 score 90.0, dist 0.0m, area 605m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 218fe19e (40, 0m), 9bfcfc97 (25, 15m).
Footprint problem: point-in but footprint split into overlapping fragments; modelled main fragment mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="91000673"; NAME='Burlington Montgomery Ward Building'; GERS="e24992e6-e243-4952-b026-fe828b53c8da"
ANG=3; EAVE=10.4; TOTAL=13.0; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.21225744, 44.47887822)
FOOTPRINTS=[{'gersId': 'e24992e6-e243-4952-b026-fe828b53c8da', 'version': 1, 'outline': [[-73.2120471, 44.4788031], [-73.2120559, 44.4789395], [-73.2120792, 44.4789387], [-73.2125569, 44.4789231], [-73.2125481, 44.4787867], [-73.2120471, 44.4788031]]}]
U0,U1,V0,V1=(-23.58, 16.34, -9.17, 6.2)  # footprint bounds in frame (m)
BANDS=[(0.7, 3.8), (4.8, 7.2), (8.0, 10.0)]; BAYS_FRONT=3; BAYS_SIDE=8; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000060000008cedff2d924d52c099dc836b493d464020dbe852924d52c09da1b8e34d3d46405c0aa3b4924d52c0f6a402dd4d3d4640818241889a4d52c044e6255a4d3d4640ed9458639a4d52c04021f1e1483d46408cedff2d924d52c099dc836b493d4640",-73.21225744,44.47887822)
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
    # ---- stage 5 fix: terra-cotta front with pilasters and shaped parapet, 3-bay storefront with large display glass, signboard band and awning, regular upper windows on all sides (was corner shards).
    a,b,c,d=uc-15,uc+15,vc-7,vc+7   # main fragment mass, flat roof
    BLOCK(a,b,c,d,EAVE,11.2,'flat')
    GRID(a,b,c,d,9,4,[(4.8,7.2),(8.0,10.0)],'rect',w=1.6,door=False)
    seg=SEG(FRONT,a,b,c,d)
    WINS(seg,[0.2,0.5,0.8],6.2,0.6,3.9)          # 3-bay storefront, display glass
    s.win(seg,0.5,1.8,0.15,3.6,'door')
    s.box(a+1,b-1,d-0.05,d+0.35,4.05,4.65,mat='trim')   # signboard band (plain)
    s.box(a+1.5,b-1.5,d,d+1.5,3.85,4.05,mat='accent')   # awning
    for u in (a+2,uc-5,uc+5,b-2):  # terra-cotta front pilasters
        s.box(u-0.45,u+0.45,d-0.05,d+0.3,0,EAVE,mat='trim')
    s.box(uc-5,uc+5,d-0.4,d+0.4,EAVE,12.2,mat='trim')   # shaped parapet centre
    s.box(a+3,a+9,c+1,c+6,11.0,13.0,mat='wall')         # elevator penthouse
    s.chimney(b-2.5,c+2.5,10.4,12.6,w=1.0,mat='wall')   # integral chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
