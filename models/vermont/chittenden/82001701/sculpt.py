#!/usr/bin/env python3
"""Robinson, Daniel Webster, House (82001701), Burlington, Chittenden County, VT.
Evidence: 1885/6 Daniel Webster Robinson House, Peabody & Stearns Shingle Style, 3-story main block + gambrel rear ell, piazza/porte-cochere front ends, corner turret, cedar shingle walls/roof, carriage house separate.
Match: Chosen 7002988d score 90.0, dist 0.0m, area 230m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 598b5193 (16, 24m), 8051725b (7, 33m).
Footprint problem: none; point-in footprint, ell merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 91 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="82001701"; NAME='Robinson, Daniel Webster, House'; GERS="7002988d-6b8d-4cd6-a6bb-9060d17901f8"
ANG=91; EAVE=8.6; TOTAL=13.9; FRONT="N"
WALL=[0.45, 0.34, 0.26, 1]; ROOF=[0.45, 0.34, 0.26, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="shingle"
ANCHOR=(-73.20371736923077, 44.476546976923075)
FOOTPRINTS=[{'gersId': '7002988d-6b8d-4cd6-a6bb-9060d17901f8', 'version': 1, 'outline': [[-73.2036975, 44.4766367], [-73.2038026, 44.4766356], [-73.2038017, 44.4765936], [-73.2038259, 44.4765933], [-73.2038232, 44.476468], [-73.2037831, 44.4764685], [-73.203664, 44.4764698], [-73.2036647, 44.4764987], [-73.2036196, 44.4764992], [-73.2036206, 44.4765473], [-73.203663, 44.4765468], [-73.2036637, 44.4765768], [-73.2036962, 44.4765764], [-73.2036975, 44.4766367]]}]
U0,U1,V0,V1=(-8.6, 9.91, -7.69, 8.56)  # footprint bounds in frame (m)
BANDS=[(1.0, 3.2), (4.4, 6.8), (7.8, 9.0)]; BAYS_FRONT=4; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000e000000ba313d61094d52c064496f6e023d4640bf750f1a0b4d52c0ff0d3565023d4640a11749160b4d52c0d0bde204013d4640faa4c97b0b4d52c0117f5e02013d4640a18a76700b4d52c096cb46e7fc3c46408f7e45c80a4d52c07f8978ebfc3c4640d8d7bad4084d52c00d4460f6fc3c46406176aad7084d52c0138bcee8fd3c4640c6b4801a084d52c0fb4800edfd3c4640ae72b21e084d52c0a13f7e80ff3c4640f01989d0084d52c0b9814c7cff3c464079b878d3084d52c02304f577003d46407254c95b094d52c0d0059a74003d4640ba313d61094d52c064496f6e023d4640",-73.20371736923077,44.476546976923075)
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
    # ---- stage 5 fix: corner turret with conical cap (was roof spike), gambrel rear ell, piazza and porte-cochere; regular dark sash in shingle walls.
    a,b,c,d=uc-7.5,uc+7.5,vc-6,vc+6   # 3-story Shingle Style main block
    BLOCK(a,b,c,d,8.6,12.6,'hip',inset=4.5)
    GRID(a,b,c,d,4,4,[(1.0,3.2),(4.4,6.8),(7.4,8.4)],'rect',w=1.05)
    tu,tv=b-1.0,d-1.0  # corner turret
    s.cyl(tu,tv,2.25,0,10.4,mat='wall',seg=14)
    s.cone(tu,tv,2.65,10.4,13.9,seg=14)
    for h0,h1 in [(1.2,3.2),(4.6,6.8),(8.0,9.8)]:
        s.win(((tu-1.1,tv+2.05),(tu+1.1,tv+2.05)),0.5,1.0,h0,h1,'arch')
    BLOCK(a+1.5,b-2.5,c-7.5,c,6.2,9.6,'gambrel')  # gambrel rear ell
    WINS(SEG('S',a+1.5,b-2.5,c-7.5,c),[0.25,0.5,0.75],0.95,1.0,3.0)
    PORCH(a,b,c,d,11.0,depth=2.2,deck=0.45,roofh=3.4)  # piazza
    s.box(b,b+5.5,d-4.5,d+0.5,3.7,4.05,mat='roof')      # porte-cochere
    for v in (d-4.0,d): s.column(b+5.1,v,0,3.7,r=0.16)
    s.chimney(uc-3,vc,11.0,13.1,w=0.95,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
