#!/usr/bin/env python3
"""Champlain School (82001761), Burlington, Chittenden County, VT.
Evidence: Champlain School, 94x66ft 2-story + raised basement red brick Richardsonian Romanesque, slate hip roof, round-arch fenestration 16 bays front/13 rear/10 ends, center projections, rusticated basement, sandstone trim.
Match: Chosen c4130b7d score 108.6, dist 0.0m, area 679m2, named 'Champlain School Apartments'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.74 'Champlain School Apartments'"]. Rejected neighbours: 1f103a33 (48, 11m), 94856ad5 (19, 110m).
Footprint problem: named point-in but school split into c413+1f10 footprints; modelled main fragment mass, full 94x66ft block extends into adjacent footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 91 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="82001761"; NAME='Champlain School'; GERS="c4130b7d-1898-462f-9b91-56f7d2bed3a2"
ANG=91; EAVE=9.8; TOTAL=14.4; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.2149583375, 44.4569755)
FOOTPRINTS=[{'gersId': 'c4130b7d-1898-462f-9b91-56f7d2bed3a2', 'version': 1, 'outline': [[-73.2147438, 44.4568431], [-73.2147533, 44.45712], [-73.2150241, 44.4571153], [-73.2150205, 44.4570089], [-73.2150593, 44.4570082], [-73.2150568, 44.4569345], [-73.2150061, 44.4569354], [-73.2150028, 44.4568386], [-73.2147438, 44.4568431]]}]
U0,U1,V0,V1=(-15.07, 15.69, -16.79, 7.96)  # footprint bounds in frame (m)
BANDS=[(0.7, 2.4), (3.4, 6.2), (7.2, 9.4)]; BAYS_FRONT=16; BAYS_SIDE=10; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000003381c75cbe4d52c09ef3aed5793a4640510da084be4d52c07c2c7de8823a4640845671f4c24d52c0280010c1823a46400dde57e5c24d52c08fbd83447f3a4640d70c1588c34d52c07d80a43e7f3a464013b2987dc34d52c002f566d47c3a464031fcf1a8c24d52c03db1f3db7c3a464019a31a9bc24d52c07446efaf793a46403381c75cbe4d52c09ef3aed5793a4640",-73.2149583375,44.4569755)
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
    # ---- stage 5 fix: documented 94x66ft block (was flat box with corner stripes): slate hip roof, chimneys, round-arch 16/10-bay fenestration on all sides, centre projection, rusticated basement.
    a,b,c,d=uc-14.3,uc+14.3,vc-10,vc+10   # documented 94x66ft school
    BLOCK(a,b,c,d,EAVE,13.8,'hip',inset=7.0)
    s.band(a,b,c,d,0,2.3,mat='accent',off=0.14)  # rusticated basement
    GRID(a,b,c,d,16,10,[(3.4,6.2),(7.2,9.4)],'arch',w=1.0,door=False)
    WINS(SEG(FRONT,a,b,c,d),[(i+0.5)/16 for i in range(16)],0.95,0.7,2.1,'arch')
    BLOCK(uc-4,uc+4,d,d+1.6,9.0,11.2,'hip',inset=2.2)  # centre projection
    s.win(((uc-4,d+1.6),(uc+4,d+1.6)),0.5,1.9,0.15,3.3,'arch')
    s.win(((uc-4,d+1.6),(uc+4,d+1.6)),0.5,1.6,4.0,6.4,'arch')
    s.win(((uc-4,d+1.6),(uc+4,d+1.6)),0.5,1.6,7.3,9.3,'arch')
    for u in (a+5,b-5): s.chimney(u,vc,12.2,14.4,w=1.0,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
