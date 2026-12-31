#!/usr/bin/env python3
"""Porter Screen Company (79000219), Winooski, Chittenden County, VT.
Evidence: Porter Screen Company mill complex, interconnected brick/timber-frame industrial buildings 2-3 stories, main mill c.280x60ft, brick building c.65x80ft, novelty siding largest block, vernacular industrial sash, now senior housing.
Match: Chosen 8e32ceb1 score 0.0, dist 0.0m, area 4311m2; evidence ['reassigned merged apartment-complex footprint at published coordinates 110 E Spring St (NRHP point latitude wrong); modelled main mill mass within 4311m2 merged outline, other blocks not separated']. Rejected neighbours: none in top candidates.
Footprint problem: reassigned merged apartment-complex footprint at published coordinates 110 E Spring St (NRHP point latitude wrong); modelled main mill mass within 4311m2 merged outline, other blocks not separated
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="79000219"; NAME='Porter Screen Company'; GERS="8e32ceb1-a7f4-46e7-9699-ad026b351761"
ANG=4; EAVE=10.5; TOTAL=20.1; FRONT="S"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.1817031875, 44.49303855625)
FOOTPRINTS=[{'gersId': '8e32ceb1-a7f4-46e7-9699-ad026b351761', 'version': 2, 'outline': [[-73.1816044, 44.4934447], [-73.181854, 44.4934362], [-73.1818124, 44.4930166], [-73.1824601, 44.4929827], [-73.1824482, 44.4928301], [-73.1820738, 44.492864], [-73.1820382, 44.4926393], [-73.1814796, 44.492669], [-73.1814915, 44.4927495], [-73.1812419, 44.4927622], [-73.1813132, 44.4933768], [-73.1815153, 44.4933641], [-73.1814974, 44.4932709], [-73.1814499, 44.4932709], [-73.1814321, 44.4929742], [-73.181539, 44.4929657], [-73.1816044, 44.4934447]]}]
U0,U1,V0,V1=(-60.62, 34.41, -42.17, 44.68)  # footprint bounds in frame (m)
BANDS=[(0.9, 3.4), (4.4, 6.9), (7.7, 9.3)]; BAYS_FRONT=14; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000d2b30f689f4b52c038712832293f464065a9f57ea34b52c0cdd4daea283f464077007ad0a24b52c04bb1fe2a1b3f4640cb94206dad4b52c034ff9e0e1a3f4640b30d373bad4b52c001fe840e153f4640571dde18a74b52c018b0e42a163f4640dae78c83a64b52c0b71cf9cd0e3f464009b99c5c9d4b52c063601dc70f3f46402140868e9d4b52c068cf656a123f46408e4aa077994b52c03edaeed4123f46405215aea29a4b52c0754d92f8263f4640504e59f29d4b52c09f42098e263f4640c75345a79d4b52c0c4c83780233f464033970ae09c4b52c0c4c83780233f464074fc61959c4b52c0c96251c7193f4640b5fcc0559e4b52c05ec60380193f4640d2b30f689f4b52c038712832293f4640",-73.1817031875,44.49303855625)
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
    # ---- stage 5 fix: interconnected 2-3 story mill blocks inside the merged outline (was a ~100x93m slab): main mill with 16-bay industrial sash, end brick block, 1-story annex, square mill tower and tall chimney stack.
    # interconnected mill blocks inside merged complex outline (was one slab)
    a,b,c,d=uc-30,uc+22,vc-9,vc+9   # main mill, 3 stories
    BLOCK(a,b,c,d,10.5,12.6,'gable_u')
    GRID(a,b,c,d,16,4,[(0.9,3.4),(4.4,6.9),(7.7,9.9)],'rect',w=1.35)
    BLOCK(b,b+20,c-3,d+3,8.6,10.6,'gable_v')  # brick block at end
    GRID(b,b+20,c-3,d+3,6,6,[(0.9,3.2),(4.2,6.4),(7.0,8.2)],'arch',w=1.2,door=False)
    BLOCK(a-2,a+22,c-15,c,4.2,5.6,'flat')     # 1-story annex
    WINS(SEG('S',a-2,a+22,c-15,c),[(i+0.5)/8 for i in range(8)],1.3,0.9,3.4)
    # square mill tower + tall chimney stack
    tu,tv=b-4.5,d-1.0
    s.walls(tu-3.5,tu+3.5,tv-3.5,tv+3.5,0,16.5)
    s.box(tu-3.8,tu+3.8,tv-3.8,tv+3.8,16.5,17.1,mat='roof')
    for h0,h1 in [(2.0,4.2),(6.0,8.2),(10.0,12.2),(14.0,15.8)]:
        s.win(((tu-3.5,tv+3.5),(tu+3.5,tv+3.5)),0.5,1.3,h0,h1,'arch')
    s.cyl(a+4,vc+5,1.15,0,19.5,mat='accent',seg=12)
    s.cyl(a+4,vc+5,1.45,19.5,20.1,mat='accent',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
