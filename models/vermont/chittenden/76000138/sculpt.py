#!/usr/bin/env python3
"""Carnegie Building of the Fletcher Free Library (76000138), Burlington, Chittenden County, VT.
Evidence: Carnegie Building Fletcher Free Library, high 1-story brick Beaux-Arts/English Renaissance, hip slate roof metal cresting, projecting gabled entrance pavilion round-arch window/pedimented porch, rear stack wing, terra-cotta trim, rusticated granite foundation, brick chimneys.
Match: Chosen dad12e76 score 43.7, dist 12.0m, area 1423m2, named 'Fletcher Free Library'; evidence ['dist 12.0m', "name-sim 0.63 'Fletcher Free Library'"]. Rejected neighbours: 0ecc5880 (19, 21m), d8650205 (18, 22m).
Footprint problem: named footprint; Carnegie block merged with later library expansion in outline, modelled main Carnegie mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="76000138"; NAME='Carnegie Building of the Fletcher Free Library'; GERS="dad12e76-b829-4775-b6d3-354d421d6e65"
ANG=5; EAVE=7.8; TOTAL=12.3; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.21031815833334, 44.47685567083334)
FOOTPRINTS=[{'gersId': 'dad12e76-b829-4775-b6d3-354d421d6e65', 'version': 1, 'outline': [[-73.210592, 44.4769704], [-73.2107536, 44.4769595], [-73.2107347, 44.4768168], [-73.2106237, 44.4768243], [-73.2106168, 44.4767727], [-73.2103842, 44.4767884], [-73.2103758, 44.4767253], [-73.2102461, 44.4767341], [-73.2102434, 44.4767135], [-73.2101812, 44.4767177], [-73.2101843, 44.4767404], [-73.2099614, 44.4767555], [-73.2099588, 44.4767363], [-73.2099349, 44.4767379], [-73.2099739, 44.4770327], [-73.2100815, 44.4770254], [-73.2100783, 44.4770016], [-73.2102637, 44.476842], [-73.21028, 44.4768409], [-73.210296, 44.4768398], [-73.210316, 44.4769911], [-73.2104792, 44.4769801], [-73.2104816, 44.4769987], [-73.2105947, 44.476991], [-73.210592, 44.4769704]]}]
U0,U1,V0,V1=(-33.46, 29.19, -16.17, 17.11)  # footprint bounds in frame (m)
BANDS=[(1.4, 5.8)]; BAYS_FRONT=9; BAYS_SIDE=5; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000190000002733de567a4d52c07c94b65d0d3d4640eae0aafc7c4d52c01d0247020d3d4640792865ad7c4d52c079173955083d4640cdd0d3db7a4d52c013382394083d46403effe2be7a4d52c0141049e3063d464016a64aef764d52c05b8efc66073d4640ab370fcc764d52c08056aa55053d464024e70eac744d52c0aa317c9f053d4640caccbba0744d52c0e607aef2043d4640fa0ed99b734d52c05176e915053d46407da8d9a8734d52c04a5755d4053d4640089bf001704d52c015580053063d464079e008f76f4d52c074a8f0b1053d46407f72ca926f4d52c0c2a15cbf053d4640de605e36704d52c0b1cf52680f3d4640a8ffacf9714d52c0402e162b0f3d46405b0641ec714d52c0e11170630e3d46404dc2e0f5744d52c0fbad9d28093d46402fc03e3a754d52c09672631f093d4640b29e5a7d754d52c031372916093d4640d6743dd1754d52c0d57d5b0b0e3d46403f1fc07d784d52c0e12b15af0d3d4640391ad187784d52c0055e1c4b0e3d4640804d31627a4d52c040be840a0e3d46402733de567a4d52c07c94b65d0d3d4640",-73.21031815833334,44.47685567083334)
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
    # ---- stage 5 fix: documented Carnegie mass inside the merged outline (was a flat-slab box): hip slate roof with cresting, projecting gabled entrance pavilion with round-arch window and pedimented porch, terra-cotta belt/trim, brick chimneys, rear stack wing.
    a,b,c,d=uc-15,uc+15,vc-8.5,vc+8.5   # Carnegie block inside merged outline
    BLOCK(a,b,c,d,EAVE,11.4,'hip',inset=6.5)
    GRID(a,b,c,d,7,4,[(1.7,5.7)],'arch',w=1.45,door=False)
    s.band(a,b,c,d,6.1,6.55,mat='trim',off=0.1)  # terra-cotta belt
    # projecting gabled entrance pavilion + pedimented porch, front centre
    BLOCK(uc-4.5,uc+4.5,d,d+3.0,8.4,10.9,'gable_v')
    s.win(((uc-4.5,d+3.0),(uc+4.5,d+3.0)),0.5,2.6,3.4,7.6,'arch')  # round-arch window
    s.win(((uc-4.5,d+3.0),(uc+4.5,d+3.0)),0.5,1.8,0.15,3.1,'door')
    PORCH(uc-4.5,uc+4.5,c,d+3.0,5.5,depth=1.8,deck=0.5,roofh=3.3)
    s.box(uc-8.5,uc+8.5,vc-0.12,vc+0.12,11.35,11.75,mat='accent')  # roof cresting
    for u in (a+4,b-4): s.chimney(u,vc,10.0,12.3,w=1.0,mat='wall')  # brick chimneys
    BLOCK(a+5,b-5,c-6.5,c,6.4,8.6,'hip',inset=4.5)  # rear stack wing
    WINS(SEG('S',a+5,b-5,c-6.5,c),[(i+0.5)/7 for i in range(7)],1.1,2.2,5.2,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
