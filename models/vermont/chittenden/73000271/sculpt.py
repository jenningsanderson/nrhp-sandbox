#!/usr/bin/env python3
"""Old Stone House (73000271), Winooski, Chittenden County, VT.
Evidence: 1789-90 Old Stone House, 2-story stone colonial, 5 bays long end to street, gable roof half-fan lights in gable ends, 12/12 sash, wood clapboard rear addition.
Match: Chosen 4aa6a1e1 score 90.0, dist 0.0m, area 163m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 1c140f5e (29, 11m), 60ecb548 (20, 20m).
Footprint problem: none; point-in footprint, rear addition merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="73000271"; NAME='Old Stone House'; GERS="4aa6a1e1-31f7-496f-8281-7c18c9d3e653"
ANG=90; EAVE=5.6; TOTAL=8.6; FRONT="N"
WALL=[0.66, 0.6, 0.52, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-73.18311525, 44.4911980375)
FOOTPRINTS=[{'gersId': '4aa6a1e1-31f7-496f-8281-7c18c9d3e653', 'version': 2, 'outline': [[-73.1830361, 44.4912572], [-73.1831608, 44.4912572], [-73.1831637, 44.4912347], [-73.1831954, 44.4912353], [-73.1831963, 44.4911293], [-73.1830668, 44.4911293], [-73.1830668, 44.4911703], [-73.1830361, 44.491171], [-73.1830361, 44.4912572]]}]
U0,U1,V0,V1=(-7.6, 6.54, -6.29, 6.44)  # footprint bounds in frame (m)
BANDS=[(0.9, 2.7), (3.6, 5.2)]; BAYS_FRONT=5; BAYS_SIDE=2; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000031df0bddb64b52c057f61384e13e4640307a13e8b84b52c057f61384e13e46401e543df4b84b52c0879455c7e03e4640c5f13279b94b52c004125ecce03e4640e34ff97cb94b52c0becd2c53dd3e4640f0becf5db74b52c0becd2c53dd3e4640f0becf5db74b52c01da21babde3e464031df0bddb64b52c02fdffab0de3e464031df0bddb64b52c057f61384e13e4640",-73.18311525,44.4911980375)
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
    # ---- stage 5 fix: paired end chimneys (was one central), half-fan gable lights both ends, white clapboard rear addition, regular 5-bay front with dark sash + shutters.
    a,b,c,d=uc-6.5,uc+6.5,vc-5.0,vc+5.0   # stone house, 5 bays to street
    BLOCK(a,b,c,d,EAVE,8.6,'gable_u')
    GRID(a,b,c,d,5,2,[(0.9,2.7),(3.6,5.2)],'rect',w=1.0)
    SHUTTERS(a,b,c,d,5,[(0.9,2.7),(3.6,5.2)])
    for u in (a+0.9,b-0.9): s.chimney(u,vc,7.4,9.5,w=0.95,mat='wall')  # paired end chimneys
    for sd in ('E','W'):  # half-fan lights in gable ends
        s.win(SEG(sd,a,b,c,d),0.5,1.5,6.1,7.3,'disc')
    # clapboard rear addition (white trim material), lower, behind
    BLOCK(a+1.5,b-1.5,c-3.6,c,3.5,5.2,'gable_u',mat='trim')
    WINS(SEG('S',a+1.5,b-1.5,c-3.6,c),[0.2,0.5,0.8],0.95,0.9,2.7)
    s.steps(SEG(FRONT,a,b,c,d),0.5,w=2.2,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
