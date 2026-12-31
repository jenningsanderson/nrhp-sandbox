#!/usr/bin/env python3
"""Kelsey, Martin L., House (83003208), Burlington, Chittenden County, VT.
Evidence: Martin L. Kelsey House, 3-story 3-bay Late Victorian Stick/Second Empire, steep mansard dormers, clapboard/stickwork, gray/green slate fish-scale bands, entrance porch, bay window, redstone foundation.
Match: Chosen 4bcc70da score 90.0, dist 0.0m, area 460m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 30c0f903 (31, 9m), fcee8d0d (26, 14m).
Footprint problem: point-in but outline merged with rear garage/long ell; modelled main house mass within merged outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="83003208"; NAME='Kelsey, Martin L., House'; GERS="4bcc70da-e78a-4205-8e9d-bf5f3cb238d0"
ANG=2; EAVE=7.0; TOTAL=11.6; FRONT="N"
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-73.214026325, 44.4811427875)
FOOTPRINTS=[{'gersId': '4bcc70da-e78a-4205-8e9d-bf5f3cb238d0', 'version': 1, 'outline': [[-73.2137656, 44.4810891], [-73.213775, 44.4812402], [-73.2142786, 44.4812242], [-73.2142704, 44.4810925], [-73.2141737, 44.4810955], [-73.2141773, 44.4811531], [-73.2138874, 44.4811623], [-73.2138826, 44.4810854], [-73.2137656, 44.4810891]]}]
U0,U1,V0,V1=(-19.71, 20.49, -6.74, 10.06)  # footprint bounds in frame (m)
BANDS=[(1.0, 3.2), (4.4, 6.8), (7.6, 8.6)]; BAYS_FRONT=3; BAYS_SIDE=5; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000a140e955ae4d52c0257bdf53943d4640f46c567dae4d52c0a0426447993d4640e4ce96bdb64d52c09a852cc1983d46400e20329bb64d52c0eaec6470943d4640744a9b05b54d52c05b608f89943d4640ebc2b414b54d52c03c6fbe6c963d4640b201c754b04d52c0b948ebb9963d4640be0ba540b04d52c0a2cad534943d4640a140e955ae4d52c0257bdf53943d4640",-73.214026325,44.4811427875)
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
    # ---- stage 5 fix: documented main house inside merged outline (was long flat box): steep mansard with dormers and fish-scale bands, stickwork strips, entrance porch, bay window, regular dark sash.
    a,b,c,d=uc-6.5,uc+6.5,vc-5.5,vc+5.5   # main house in merged outline
    BLOCK(a,b,c,d,7.0,10.9,'mansard',inset=2.6)  # steep mansard
    GRID(a,b,c,d,3,3,[(1.0,3.2),(4.4,6.8)],'rect',w=1.05)
    for i in range(3): s.dormer(uc+(i-1)*4.2,d-0.7,'N',7.3,w=1.25,h=1.9)
    for sd in ('E','W'):
        for vv in (vc-2.8,vc+2.8):
            s.dormer((b-0.7) if sd=='E' else (a+0.7),vv,sd,7.3,w=1.15,h=1.7)
    for h in (8.15,9.35):  # fish-scale slate bands on mansard
        t=(h-7.0)/3.9*2.6
        s.band(a+t,b-t,c+t,d-t,h,h+0.22,mat='trim',off=0.1)
    for u in (a+0.4,uc-2.2,uc+2.2,b-0.4):  # stickwork strips, front
        s.box(u-0.13,u+0.13,d-0.02,d+0.14,0.6,7.0,mat='trim')
    PORCH(a,b,c,d,5.0,depth=2.0,deck=0.45,roofh=3.4)  # entrance porch
    s.cyl(b-0.6,d-2.6,1.65,0,6.6,mat='wall',seg=6)    # bay window
    s.cone(b-0.6,d-2.6,1.9,6.6,7.8,seg=6)
    BLOCK(a+1,b-1,c-6.0,c,4.2,6.2,'gable_u')  # rear ell (garage merged, lower)
    WINS(SEG('S',a+1,b-1,c-6.0,c),[0.3,0.7],0.95,1.0,2.9)
    s.chimney(uc+3,vc,9.8,11.6,w=0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
