#!/usr/bin/env python3
"""Tracy, Lee, House (83004226), Shelburne, Chittenden County, VT.
Evidence: c.1875 Lee Tracy House, Italianate/Gothic brick 3x2-bay 2.5-story, steep N-S gable roof, rear ells, east facade French doors, Gothic dormer center, 1-story verandah east/south, bay window south, segmental-arch 2/2 sash.
Match: Chosen f608b103 score 18.1, dist 21.9m, area 243m2; evidence ['dist 21.9m']. Rejected neighbours: e23713cf (15, 25m), af24f3f4 (13, 27m).
Footprint problem: assumptive nearest 22m; ells merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 73 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="83004226"; NAME='Tracy, Lee, House'; GERS="f608b103-f8eb-4127-a55d-922b20ed496a"
ANG=73; EAVE=7.0; TOTAL=11.5; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.22742361666667, 44.38190491666666)
FOOTPRINTS=[{'gersId': 'f608b103-f8eb-4127-a55d-922b20ed496a', 'version': 1, 'outline': [[-73.227547, 44.381817], [-73.2273763, 44.38178], [-73.2273285, 44.3818925], [-73.2274335, 44.3819152], [-73.2273953, 44.3820053], [-73.2274611, 44.3820195], [-73.227547, 44.381817]]}]
U0,U1,V0,V1=(-11.27, 12.16, -6.56, 7.64)  # footprint bounds in frame (m)
BANDS=[(1.0, 3.2), (4.4, 6.4)]; BAYS_FRONT=3; BAYS_SIDE=2; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000063d34a21904e52c046072461df304640ac1853558d4e52c02922c32ade304640b83cd68c8c4e52c0390b7bdae1304640f3203d458e4e52c033ece698e2304640e73004a58d4e52c00833b78ce53046402e6700b98e4e52c09677d503e630464063d34a21904e52c046072461df304640",-73.22742361666667,44.38190491666666)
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
    # ---- stage 5 fix: Gothic dormer, verandah wrapping front+side, bay window, French doors, segmental-arch dark sash, rear ells articulated.
    a,b,c,d=uc-6,uc+6,vc-5,vc+5   # 3x2-bay brick, steep N-S gable
    BLOCK(a,b,c,d,EAVE,11.0,'gable_v')
    GRID(a,b,c,d,3,2,[(1.0,3.2),(4.4,6.4)],'arch',w=1.05)
    s.dormer(uc,d-0.7,'N',EAVE+0.5,w=1.3,h=2.0)  # Gothic dormer, centre
    PORCH(a,b,c,d,11.0,depth=1.9,deck=0.4,roofh=3.2)  # verandah front
    s.box(b,b+1.9,c,d,3.15,3.45,mat='roof')            # verandah wraps side
    for v in (c+0.6,vc,d-0.6): s.column(b+1.65,v,0.4,3.15,r=0.12)
    s.cyl(b+0.5,vc-2.4,1.6,0,6.2,mat='wall',seg=6)    # bay window, side
    s.cone(b+0.5,vc-2.4,1.85,6.2,7.4,seg=6)
    seg=SEG(FRONT,a,b,c,d)
    for t in (0.22,0.78): s.win(seg,t,1.25,0.2,3.3,'door')  # French doors
    BLOCK(a+1.5,b-2.0,c-5.5,c,4.4,6.8,'gable_u')  # rear ells
    BLOCK(a+3.0,b-3.5,c-9.5,c-5.5,3.8,5.8,'gable_u')
    s.chimney(uc-3.5,vc,9.4,11.5,w=0.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
