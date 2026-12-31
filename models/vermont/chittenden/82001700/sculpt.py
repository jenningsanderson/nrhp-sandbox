#!/usr/bin/env python3
"""McNeil Homestead (82001700), Charlotte, Chittenden County, VT.
Evidence: McNeil Homestead, Georgian-plan farmhouse Federal door east, gabled ell north, 2 interior chimneys, clapboard; inn 150ft east 2.5-story 3x7-bay Greek Revival and barn are separate contributing buildings.
Match: Chosen 072a1b15 score 20.4, dist 19.6m, area 299m2; evidence ['dist 19.6m']. Rejected neighbours: 7f8019ff (6, 34m), c5ada77c (0, 298m).
Footprint problem: assumptive nearest 20m in farm complex; modelled top footprint as homestead main mass, inn/barn identity in cluster flagged uncertain
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 92 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="82001700"; NAME='McNeil Homestead'; GERS="072a1b15-a828-4618-bf4e-f4bfe2126b86"
ANG=92; EAVE=6.6; TOTAL=10.9; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.18, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-73.30124464000001, 44.30353405)
FOOTPRINTS=[{'gersId': '072a1b15-a828-4618-bf4e-f4bfe2126b86', 'version': 1, 'outline': [[-73.301266, 44.303526], [-73.3012675, 44.3035629], [-73.3012698, 44.3036179], [-73.30127, 44.303622], [-73.301345, 44.30362], [-73.301336, 44.303402], [-73.301119, 44.303407], [-73.301124, 44.303529], [-73.3011888, 44.3035276], [-73.3012603, 44.3035261], [-73.301266, 44.303526]]}]
U0,U1,V0,V1=(-14.38, 9.79, -9.59, 7.78)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9), (4.1, 6.0)]; BAYS_FRONT=5; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000645930f1475352c02bbea1f0d926464040f67af7475352c0b4e32b26db26464070912001485352c0777d8bf3dc2646400551f701485352c04d2cf015dd2646400af4893c495352c0ad342905dd264640e146ca16495352c03fc571e0d5264640124da088455352c05130630ad62646409b02999d455352c09c31cc09da264640fa7a63ad465352c079b70dfed9264640520548d9475352c0c07d78f1d9264640645930f1475352c02bbea1f0d9264640",-73.30124464000001,44.30353405)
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
    # ---- stage 5 fix: shutters, Federal fanlight/sidelight door, gabled ell and paired chimneys now read; regular dark sash. Inn/barn remain separate unmodelled buildings, flagged.
    a,b,c,d=uc-7,uc+7,vc-5,vc+5   # homestead farmhouse in farm complex
    BLOCK(a,b,c,d,EAVE,10.0,'gable_u')
    GRID(a,b,c,d,5,3,[(1.0,2.9),(4.1,6.0)],'rect',w=1.0)
    SHUTTERS(a,b,c,d,5,[(1.0,2.9),(4.1,6.0)])
    FANLIGHT(a,b,c,d)  # Federal door
    for u in (a+2.6,b-2.6): s.chimney(u,vc,8.8,10.9,w=0.9,mat='roof')  # paired interior
    BLOCK(a+2.5,b-2.5,d,d+5.5,4.4,6.7,'gable_v')  # gabled ell
    WINS(SEG('N',a+2.5,b-2.5,d,d+5.5),[0.3,0.7],0.95,1.0,2.9)
    # inn (150ft east) and barn are separate buildings: not modelled, flagged
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
