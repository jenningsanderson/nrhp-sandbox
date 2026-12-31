#!/usr/bin/env python3
"""Wells-Jackson Carriage House Complex (82001764), Burlington, Chittenden County, VT.
Evidence: Wells-Jackson Carriage House Complex, carriage house wings + coachman's house 192 Jackson Ct 2.5-story gambrel shingle/clapboard dormers; stable/carriage openings, slate/shingle roofs.
Match: Chosen 9d5e2d19 score 33.5, dist 6.5m, area 172m2; evidence ['dist 6.5m']. Rejected neighbours: dc81ceaf (31, 9m), 14ab1a27 (28, 12m).
Footprint problem: assumptive nearest 6.5m in complex; modelled one main carriage-house block, coachman's house separate footprint not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="82001764"; NAME='Wells-Jackson Carriage House Complex'; GERS="9d5e2d19-6b7e-4215-a08c-7a61cd92b154"
ANG=3; EAVE=5.4; TOTAL=9.8; FRONT="S"
WALL=[0.45, 0.34, 0.26, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="shingle"
ANCHOR=(-73.2042846625, 44.4750144375)
FOOTPRINTS=[{'gersId': '9d5e2d19-6b7e-4215-a08c-7a61cd92b154', 'version': 1, 'outline': [[-73.2042228, 44.4750087], [-73.2041788, 44.4750104], [-73.2041838, 44.4750782], [-73.2044184, 44.4750694], [-73.2044129, 44.4749954], [-73.2043209, 44.4749988], [-73.2043191, 44.4749754], [-73.2042206, 44.4749792], [-73.2042228, 44.4750087]]}]
U0,U1,V0,V1=(-10.29, 8.37, -4.17, 6.62)  # footprint bounds in frame (m)
BANDS=[(0.8, 3.0), (3.8, 5.2)]; BAYS_FRONT=4; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000003ec681fc114d52c061e8c715cd3c46405622f543114d52c044a10a24cd3c4640dfd7ed58114d52c07205ca5ccf3c4640d7ace930154d52c0492af812cf3c46405a18d819154d52c00e6036a6cc3c4640ead8f797134d52c0d3d1bbc2cc3c4640af1c6b90134d52c0c7b370fecb3c4640d98a47f3114d52c0df23511ecc3c46403ec681fc114d52c061e8c715cd3c4640",-73.2042846625,44.4750144375)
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
    # ---- stage 5 fix: coachman's house added beside carriage house, arched carriage opening with fanlight, gambrel roofs with regular dormers (no floating fragments), dark sash.
    a,b,c,d=uc-9.5,uc+1.5,vc-4.5,vc+4.5   # carriage house
    BLOCK(a,b,c,d,5.4,9.4,'gambrel')
    GRID(a,b,c,d,4,3,[(3.9,5.1)],'rect',w=0.95,door=False)
    seg=SEG(FRONT,a,b,c,d)
    s.win(seg,0.5,3.3,0.1,3.5,'arch')    # arched carriage opening
    s.win(seg,0.5,2.2,3.5,4.35,'disc')   # fanlight
    WINS(seg,[0.14,0.86],1.0,0.9,2.9)
    for i in range(3): s.dormer(a+(b-a)*(i+0.5)/3,c+0.7,'S',5.7,w=1.15,h=1.4)
    # coachman's house beside it (was absent)
    BLOCK(b+1.0,b+8.0,vc-4.0,vc+4.0,6.0,9.8,'gambrel')
    GRID(b+1.0,b+8.0,vc-4.0,vc+4.0,3,2,[(1.0,2.9),(4.0,5.7)],'rect',w=0.95)
    for i in range(2): s.dormer(b+1.0+7.0*(i+0.5)/2,vc-3.3,'S',6.3,w=1.1,h=1.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
