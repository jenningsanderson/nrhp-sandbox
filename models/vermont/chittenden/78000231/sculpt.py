#!/usr/bin/env python3
"""First Methodist Church of Burlington (78000231), Burlington, Chittenden County, VT.
Evidence: First Methodist Church Burlington, Romanesque Revival redstone + Isle La Motte grey trim, steep slate gable, square NW tower 147ft with clock/spire/gilded cross, 6 bays/side buttresses, rose window west front, luthern dormers, office/parsonage additions.
Match: Chosen 2350b60a score 46.9, dist 288.0m, area 1478m2, named 'First United Methodist Church'; evidence ['polygon-overlap 1.00', "name-sim 0.68 'First United Methodist Church'"]. Rejected neighbours: 91288779 (30, 476m), 97043d0e (30, 453m).
Footprint problem: named footprint 288m from wrong NRHP point, polygon overlap; church 64x106ft merged with office/parsonage in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 14 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="78000231"; NAME='First Methodist Church of Burlington'; GERS="2350b60a-d464-4d8d-b206-116300eaa2f9"
ANG=14; EAVE=10.5; TOTAL=45.6; FRONT="E"
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-73.21033663225806, 44.478770922580644)
FOOTPRINTS=[{'gersId': '2350b60a-d464-4d8d-b206-116300eaa2f9', 'version': 1, 'outline': [[-73.2107801, 44.4787614], [-73.2108755, 44.4787575], [-73.2108721, 44.4787145], [-73.2108297, 44.4787163], [-73.2108178, 44.4785689], [-73.2104436, 44.4785842], [-73.2104413, 44.4785549], [-73.2103133, 44.4785601], [-73.2103162, 44.4785957], [-73.2100614, 44.4786062], [-73.2100717, 44.4787338], [-73.2100537, 44.4787345], [-73.2100576, 44.4787826], [-73.2101391, 44.4787792], [-73.210144, 44.4788399], [-73.2101055, 44.4788415], [-73.2101104, 44.4789026], [-73.2100951, 44.4789148], [-73.2101292, 44.4789366], [-73.2101521, 44.4789257], [-73.2101537, 44.4789513], [-73.2102813, 44.4789472], [-73.2103122, 44.4789233], [-73.2103054, 44.4788376], [-73.210237, 44.4788403], [-73.2102312, 44.4787663], [-73.2102916, 44.4787639], [-73.2102926, 44.4787757], [-73.2103715, 44.4787725], [-73.2103707, 44.4787631], [-73.210779, 44.4787465], [-73.2107801, 44.4787614]]}]
U0,U1,V0,V1=(-42.78, 22.46, -23.06, 17.84)  # footprint bounds in frame (m)
BANDS=[(1.4, 6.8), (8.0, 10.0)]; BAYS_FRONT=3; BAYS_SIDE=6; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000200000007209d16b7d4d52c029cbb50d483d4640c501f4fb7e4d52c07c9bfeec473d4640e348b1ed7e4d52c07dcf4884463d4640a2a1da3b7e4d52c0f4476293463d46408a1af1097e4d52c0fc30e7be413d4640c3e96ee8774d52c0f0b03f3f423d4640934ec9de774d52c0976b7649413d46407c5aeac5754d52c0d3551575413d46406a3414d2754d52c0ccc0b79f423d4640bac95ea5714d52c0d854ccf7423d46402b5492d0714d52c0b23e2f26473d4640d8f91285714d52c0c47b0e2c473d4640ae916e95714d52c06a728cbf483d4640198744eb724d52c0a50007a3483d4640d7dcd1ff724d52c08c4237a04a3d46406ccd565e724d52c0da3ba3ad4a3d46402b23e472724d52c0147c2eae4c3d464031e3b732724d52c002c985144d3d4640d17bbec1724d52c0c0ed64cb4d3d4640e32bcb21734d52c0615bf56f4d3d46408a288128734d52c037f0b4464e3d4640779db23f754d52c0614150244e3d4640ca3c4dc1754d52c06d65d35b4d3d464005cbc7a4754d52c02d0cec8c4a3d464030dae385744d52c0e04092a34a3d46405326906d744d52c0a576d036483d4640e827e66a754d52c0b180ae22483d4640d0e5176f754d52c04ccfaa85483d4640ab2006ba764d52c0b1dcd26a483d46405822abb6764d52c00b84f81b483d4640c0eb33677d4d52c08849b890473d46407209d16b7d4d52c029cbb50d483d4640",-73.21033663225806,44.478770922580644)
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
    # ---- stage 5 fix: documented church mass inside merged outline with square 147ft clock tower (was needle spire on merged slab): clock disc, belfry arches, corner buttresses, rose window, 6 buttressed arch bays/side, luthern dormers.
    a,b,c,d=uc-15,uc+15,vc-9.5,vc+9.5   # church 64x106ft in merged outline
    BLOCK(a,b,c,d,EAVE,17.0,'gable_u')
    GRID(a,b,c,d,3,6,[(1.7,7.6)],'arch',w=1.35)
    s.win(SEG(FRONT,a,b,c,d),0.5,4.6,8.6,13.4,'disc')  # rose window, front gable
    for sd in ('N','S'):  # buttresses between side bays
        for i in range(7):
            u=a+(b-a)*i/6; vv=d if sd=='N' else c; sgn=1 if sd=='N' else -1
            s.box(u-0.42,u+0.42,min(vv,vv+sgn*0.85),max(vv,vv+sgn*0.85),0,8.6,mat='wall')
        for i in range(6):  # luthern dormers on both slopes
            s.dormer(a+(b-a)*(i+0.5)/6, (d-0.7) if sd=='N' else (c+0.7), sd, EAVE+0.4,w=1.0,h=1.5)
    # square clock tower at front corner, 147ft to spire tip
    tu,tv=b-3.0,d-3.0
    s.walls(tu-3.0,tu+3.0,tv-3.0,tv+3.0,0,29.0)
    for du in (-3.0,3.0):
        for dv in (-3.0,3.0):
            s.box(tu+du-0.5,tu+du+0.5,tv+dv-0.5,tv+dv+0.5,0,24.0,mat='wall')  # corner buttresses
    s.band(tu-3.0,tu+3.0,tv-3.0,tv+3.0,28.4,29.0,mat='trim',off=0.12)
    s.win(((tu+3.0,tv-3.0),(tu+3.0,tv+3.0)),0.5,2.3,24.6,27.6,'disc')   # clock
    s.win(((tu+3.0,tv-3.0),(tu+3.0,tv+3.0)),0.5,1.6,19.5,23.5,'arch')   # belfry
    s.win(((tu-3.0,tv+3.0),(tu+3.0,tv+3.0)),0.5,1.6,19.5,23.5,'arch')
    s.win(((tu+3.0,tv-3.0),(tu+3.0,tv+3.0)),0.5,1.9,0.15,4.2,'door')
    s.pyramid(tu,tv,3.45,3.45,29.0,44.8,mat='trim')  # light spire
    s.box(tu-0.08,tu+0.08,tv-0.08,tv+0.08,44.8,45.6,mat='trim')  # cross finial stem
    s.chimney(a+3.5,vc,15.2,18.0,w=0.95,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
