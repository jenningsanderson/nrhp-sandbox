#!/usr/bin/env python3
"""Bentley, Wilson Alwyn "Snowflake", House (80004501), Jerico, Chittenden County, VT.
Evidence: Bentley 'Snowflake' House, 2.5-story gable-front main block 3 bays + two 1.5-story gabled wings, clapboard, asphalt shingle roof, granite foundation, polygonal bay east, wall dormers, rear studio addition, garage NW separate.
Match: Chosen a22e804e score 0.0, dist 0.0m, area 119m2; evidence ['assumptive nearest at published coordinates south side Nashville Rd; house split into a22e+4c50 footprints, modelled main fragment, wings/studio partly in adjacent fragment']. Rejected neighbours: 5609f29b (0, 173m), 5b68b853 (0, 198m), 464a7215 (0, 143m).
Footprint problem: assumptive nearest at published coordinates south side Nashville Rd; house split into a22e+4c50 footprints, modelled main fragment, wings/studio partly in adjacent fragment
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 93 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="80004501"; NAME='Bentley, Wilson Alwyn "Snowflake", House'; GERS="a22e804e-c05e-40de-ba73-95c478266d98"
ANG=93; EAVE=6.6; TOTAL=10.7; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.18, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.93266693333334, 44.44995566666666)
FOOTPRINTS=[{'gersId': 'a22e804e-c05e-40de-ba73-95c478266d98', 'version': 1, 'outline': [[-72.9327118, 44.4499078], [-72.9326637, 44.4499098], [-72.9325925, 44.4499127], [-72.9325996, 44.4500252], [-72.932719, 44.4500203], [-72.932715, 44.4499582], [-72.9327118, 44.4499078]]}]
U0,U1,V0,V1=(-5.1, 7.4, -5.75, 3.84)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9), (4.1, 6.0)]; BAYS_FRONT=3; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000f965d58cb13b52c08f9b2b9496394640a66a16c3b03b52c03093f2a496394640acff7398af3b52c00c4746bd96394640d0903bb6af3b52c01c30fe6c9a394640e75608abb13b52c09f84e3439a394640465f419ab13b52c094c8f43a98394640f965d58cb13b52c08f9b2b9496394640",-72.93266693333334,44.44995566666666)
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
    # ---- stage 5 fix: two 1.5-story wings, rear studio, porch and polygonal bay added (was main block only); regular dark-green sash, chimney no longer green.
    a,b,c,d=uc-5.5,uc+5.5,vc-4.5,vc+4.5   # 2.5-story gable-front main block
    BLOCK(a,b,c,d,EAVE,10.2,'gable_u')
    GRID(a,b,c,d,3,4,[(1.0,2.9),(4.1,6.0)],'rect',w=1.0)
    for sgn in (-1,1):  # two 1.5-story gabled wings
        wc,wd=(c-5.0,c) if sgn<0 else (d,d+5.0)
        BLOCK(a+0.8,b-0.8,wc,wd,4.3,6.8,'gable_u')
        WINS(SEG(FRONT,a+0.8,b-0.8,wc,wd),[0.3,0.7],0.95,1.0,2.9)
        s.dormer(b-0.7,(wc+wd)/2,'E',4.5,w=1.1,h=1.3)  # wall dormer
    BLOCK(a-5.0,a,vc-3.5,vc+3.5,4.0,6.2,'gable_u')  # rear studio
    s.cyl(b-1.2,d+0.6,1.7,0,5.6,mat='wall',seg=6)   # polygonal bay
    s.cone(b-1.2,d+0.6,1.95,5.6,6.9,seg=6)
    PORCH(a,b,c,d,4.8,depth=1.8,deck=0.4,roofh=3.0)
    s.chimney(uc-2.5,vc,8.6,10.7,w=0.85,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
