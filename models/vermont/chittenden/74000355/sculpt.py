#!/usr/bin/env python3
"""Round Church (74000355), Richmond, Chittenden County, VT.
Evidence: Round Church Richmond, 16-sided polygonal plan c.50ft diameter, 2 stories clapboard, shallow 16-sided cone wood-shingle roof, 2-tier octagonal cupola open belfry arcade/metal dome/weathervane, west main entrance, 12/12 sash 2 per side per floor.
Match: Chosen e2a04e31 score 68.4, dist 23.0m, area 213m2, named 'Old Round Church'; evidence ['dist 23.0m', 'polygon-overlap 1.00', "name-sim 0.86 'Old Round Church'"]. Rejected neighbours: 2a770ba5 (11, 29m), c6a88d8e (5, 35m).
Footprint problem: named 'Old Round Church' 23m, polygon overlap; 16-gon approximated as round drum/cone in frame bounds
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 21 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="74000355"; NAME='Round Church'; GERS="e2a04e31-0c1a-4b22-ba69-b96422d4f01e"
ANG=21; EAVE=7.0; TOTAL=14.7; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.99882617894737, 44.399225273684216)
FOOTPRINTS=[{'gersId': 'e2a04e31-0c1a-4b22-ba69-b96422d4f01e', 'version': 1, 'outline': [[-72.9987312, 44.3991977], [-72.9987233, 44.3992208], [-72.998726, 44.3992444], [-72.9987389, 44.3992663], [-72.9987627, 44.3992853], [-72.998794, 44.3992974], [-72.9988292, 44.3993013], [-72.9988642, 44.3992965], [-72.9988949, 44.3992836], [-72.9989177, 44.3992641], [-72.99893, 44.3992402], [-72.9989304, 44.3992147], [-72.9989188, 44.3991907], [-72.9988983, 44.399172], [-72.9988706, 44.3991588], [-72.9988386, 44.3991526], [-72.9988054, 44.3991538], [-72.9987744, 44.3991624], [-72.9987488, 44.3991776], [-72.9987312, 44.3991977]]}]
U0,U1,V0,V1=(-8.25, 8.2, -7.97, 8.43)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9), (4.1, 6.0)]; BAYS_FRONT=16; BAYS_SIDE=16; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000014000000ab5f4436eb3f52c0b81105e91833464034d02115eb3f52c005f1cbaa193346408eea7420eb3f52c03a8ec4701a3346408e2f9056eb3f52c08d727a281b334640bd3d63baeb3f52c004a3dcc71b3346403a5cab3dec3f52c05d305d2d1c3346408d124fd1ec3f52c00960144e1c3346404b091c64ed3f52c02174d0251c33464009e9dfe4ed3f52c021ea99b91b33464051398144ee3f52c0c3fb05161b334640923f1878ee3f52c0cf1f894d1a334640bcbec579ee3f52c08e4aa0771933464003571e49ee3f52c005af4cae18334640eba122f3ed3f52c04dbd6e1118334640e6fbf37eed3f52c08ff4b3a217334640e03ebcf8ec3f52c0838eb16e173346405d047c6dec3f52c07d89c27817334640400576ebeb3f52c07de5e6c017334640d53a1680eb3f52c0dca5684018334640ab5f4436eb3f52c0b81105e918334640",-72.99882617894737,44.399225273684216)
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
    # ---- stage 5 fix: square lattice frame and flat disc roof removed: true 16-sided drum, shallow 16-sided cone, sash on every facet both floors, 2-tier octagonal cupola with open belfry columns, dome and weathervane.
    # 16-sided drum c.50ft diameter; NO square frame/bands
    r=7.6
    s.cyl(uc,vc,r,0,EAVE,mat='wall',seg=16)
    s.cone(uc,vc,r+0.35,EAVE,9.6,seg=16)  # shallow 16-sided cone roof
    for k in range(16):  # 12/12 sash, one per facet per floor (2/side read)
        ang=k*math.pi/8+math.pi/16
        p=(uc+(r+0.02)*math.cos(ang-0.11),vc+(r+0.02)*math.sin(ang-0.11))
        q=(uc+(r+0.02)*math.cos(ang+0.11),vc+(r+0.02)*math.sin(ang+0.11))
        for h0,h1 in [(1.0,2.9),(4.1,6.0)]: s.win((p,q),0.5,0.95,h0,h1)
    s.win(((uc-0.7,vc-r-0.02),(uc+0.7,vc-r-0.02)),0.5,1.3,0.15,2.6,'door')  # entrance
    # 2-tier octagonal cupola: lower tier, open belfry arcade, dome, weathervane
    s.cyl(uc,vc,1.65,9.4,11.0,mat='trim',seg=8)
    s.cyl(uc,vc,0.75,11.0,12.6,mat='wall',seg=8)
    for k in range(8):
        ang=k*math.pi/4
        s.column(uc+1.35*math.cos(ang),vc+1.35*math.sin(ang),11.0,12.6,r=0.11)
    s.cyl(uc,vc,1.6,12.6,12.85,mat='trim',seg=8)
    s.cone(uc,vc,1.75,12.85,13.95,seg=8)
    s.box(uc-0.05,uc+0.05,vc-0.05,vc+0.05,13.95,14.7,mat='accent')  # weathervane
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
