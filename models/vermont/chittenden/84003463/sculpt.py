#!/usr/bin/env python3
"""Huntington Lower Village Church (84003463), Huntington, Chittenden County, VT.
Evidence: Huntington Lower Village Church, white Greek Revival gable-front wood church 40x70ft 1-story c.50ft to peak, slate/asphalt gable roof, pilasters/entablature, central double door, tall narrow windows 4/side, pediment diamond/star/1870, 3-stage steeple octagonal dome.
Match: Chosen fff1be87 score 13.4, dist 44.6m, area 422m2, named 'Huntington Public Library'; evidence ["name-sim 0.54 'Huntington Public Library'"]. Rejected neighbours: 26b97ac2 (0, 297m), 028c7f6f (0, 267m).
Footprint problem: assumptive named 'Huntington Public Library' 45m; footprint 422m2 merged/larger than 40x70ft church, modelled church mass+tower within outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 21 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="84003463"; NAME='Huntington Lower Village Church'; GERS="fff1be87-6c99-4235-96d1-851016258801"
ANG=21; EAVE=6.4; TOTAL=17.2; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.18, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.9879869375, 44.3265217)
FOOTPRINTS=[{'gersId': 'fff1be87-6c99-4235-96d1-851016258801', 'version': 2, 'outline': [[-72.9878149, 44.3266484], [-72.9880731, 44.3265785], [-72.988061, 44.3265557], [-72.9881247, 44.3265384], [-72.9880732, 44.326441], [-72.9880076, 44.3264587], [-72.9879987, 44.3264418], [-72.9877423, 44.3265111], [-72.9878149, 44.3266484]]}]
U0,U1,V0,V1=(-9.61, 17.81, -8.08, 8.32)  # footprint bounds in frame (m)
BANDS=[(1.4, 5.6)]; BAYS_FRONT=3; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000001980fc5b383f52c037a5619dcf294640aba3f4963c3f52c0d2890453cd294640ff5c34643c3f52c044e9c193cc294640abb7616f3d3f52c0af71a202cc294640760360973c3f52c06a8995d1c8294640c48c3a843b3f52c052ff0f66c9294640653fe65e3b3f52c010864bd8c82946400dd87a2b373f52c0f723a01dcb2946401980fc5b383f52c037a5619dcf294640",-72.9879869375,44.3265217)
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
    # ---- stage 5 fix: documented 40x70ft church inside merged outline: 3-stage steeple with octagonal dome (was roof spike), front pilasters/entablature, pediment disc, tall narrow dark windows 4/side.
    a,b,c,d=uc-10.5,uc+10.5,vc-6.1,vc+6.1   # 40x70ft church in merged outline
    BLOCK(a,b,c,d,EAVE,11.0,'gable_u')
    GRID(a,b,c,d,3,4,[(1.4,5.6)],'rect',w=0.9)  # tall narrow 4/side
    for v in (c+0.5,vc-2.2,vc+2.2,d-0.5):  # front pilasters
        s.box(b-0.02,b+0.22,v-0.28,v+0.28,0.4,EAVE,mat='trim')
    s.win(SEG(FRONT,a,b,c,d),0.5,1.5,7.6,9.1,'disc')  # pediment diamond/star read
    # 3-stage steeple: square stages + octagonal dome
    tu,tv=b-2.0,vc
    s.walls(tu-2.0,tu+2.0,tv-2.0,tv+2.0,0,10.6)
    s.band(tu-2.0,tu+2.0,tv-2.0,tv+2.0,10.15,10.6,mat='trim',off=0.1)
    s.win(((tu+2.0,tv-2.0),(tu+2.0,tv+2.0)),0.5,1.15,7.8,10.0,'arch')
    s.walls(tu-1.5,tu+1.5,tv-1.5,tv+1.5,10.6,13.0)
    s.win(((tu+1.5,tv-1.5),(tu+1.5,tv+1.5)),0.5,1.0,11.0,12.7,'arch')
    s.cyl(tu,tv,1.35,13.0,14.6,mat='trim',seg=8)
    s.cone(tu,tv,1.6,14.6,16.6,seg=8)
    s.box(tu-0.06,tu+0.06,tv-0.06,tv+0.06,16.6,17.2,mat='accent')
    s.steps(SEG(FRONT,a,b,c,d),0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
