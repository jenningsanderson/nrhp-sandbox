#!/usr/bin/env python3
"""Apache Motel (166 S. 400 East, Moab).
Evidence: Apache Motel (1954-55, c.1958 south extension), 166 S 400 East, Moab. Section 7 read; Photos PDF not digitized (1.9KB placeholder). Two-story 33-unit frame motel sheathed multi-color brick, orig. ~50x121ft rectangle long side to 400 East (east), low gable roof (orig. flat built-up) ridge parallel street, exposed rafter eaves, east facade 9 room doors/level paired + office, picture windows flanked casements with 5-light transom, turquoise/brown doors, south 2-story clapboard addition beige/turquoise. Pool house/pool/sign contributing, NOT modelled (matched building only).
MATCH: Top candidate point-in-footprint, score 115.0, name 'Apache Motel' exact, 780m2 19x42m N-S rectangle converging 50x121ft+15ft extension. Margin over next (16.1) decisive.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000062"; NAME='Apache Motel'; GERS="c2d48c0f-21e1-4cdd-8f33-b75fecf79614"
ANG=0; EAVE=6.4; TOTAL=7.5
WALL=[0.55, 0.36, 0.28, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.13, 0.42, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-109.54328638, 38.570770120000006)
FOOTPRINTS=[
 {'gersId': 'c2d48c0f-21e1-4cdd-8f33-b75fecf79614', 'version': 2, 'outline': [[-109.5431984, 38.5709194], [-109.543413, 38.5709194], [-109.543421, 38.5705504], [-109.5432011, 38.570542], [-109.5431984, 38.5709194]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000054cf38c3c3625bc073d30be31349434029ce5147c7625bc073d30be3134943406abddf68c7625bc0205ca6cb07494340aee98bcec3625bc04a7f2f850749434054cf38c3c3625bc073d30be313494340",-109.54328638,38.570770120000006)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat=mat)
    def tri(a,b,c,mat="trim"):
        def P(p):
            x,y=s.T(p[0],p[1]); return [x,p[2],-y]
        s.B.g.triangle(mat,P(a),P(b),P(c))
    def head_s(u,v,w,h):
        tri((u-w/2,v-0.07,h),(u+w/2,v-0.07,h),(u,v-0.07,h+0.30))
        s.box(u-0.09,u+0.09,v-0.10,v-0.04,h+0.02,h+0.20,mat="accent")
    def head_n(u,v,w,h):
        tri((u+w/2,v+0.07,h),(u-w/2,v+0.07,h),(u,v+0.07,h+0.30))
    def head_e(u,v,w,h):
        tri((u+0.07,v-w/2,h),(u+0.07,v+w/2,h),(u+0.07,v,h+0.30))
    def head_w(u,v,w,h):
        tri((u-0.07,v+w/2,h),(u-0.07,v-w/2,h),(u-0.07,v,h+0.30))

    s.box(U0,U1,V0,V1,0,0.30,mat="trim")
    s.walls(U0,U1,V0+6,V1,0.30,6.4)
    s.walls(U0-0.4,U1,V0,V0+6,0.30,6.4,mat="trim")
    for i in range(10):
        h=0.75+i*0.58
        s.seg((U1,V0),(U1,V0+6),h,h+0.05,mat="roof",off=0.03)
        s.seg((U0-0.4,V0),(U1,V0),h,h+0.05,mat="roof",off=0.03)
    s.roof_gable(U0,U1,V0,V1,6.4,7.5,axis="v",over=0.65,mat="roof",gable="trim")
    main0,main1=V0+6,V1; pitch=(main1-main0)/10
    def unit(vc,h0,office=False):
        if office:
            W((U1,vc-1.5),(U1,vc+1.5),[0.5],2.2,h0,h0+2.3)
            s.box(U1+0.02,U1+0.12,vc-1.5,vc+1.5,h0+2.42,h0+2.72,mat="trim")
            return
        # Turquoise door; dark picture/casements/transom (roof mat).
        W((U1,vc-1.55),(U1,vc-0.55),[0.5],0.92,h0,h0+2.15)
        W((U1,vc-0.25),(U1,vc+1.55),[0.5],1.15,h0+0.65,h0+2.05,mat="roof")
        W((U1,vc-0.25),(U1,vc+1.55),[0.05,0.95],0.34,h0+0.65,h0+2.05,mat="roof")
        W((U1,vc-0.25),(U1,vc+1.55),[0.5],1.75,h0+2.12,h0+2.42,mat="roof")
        s.box(U1+0.02,U1+0.10,vc+0.35,vc+0.95,h0+0.28,h0+0.52,mat="trim")
    for i in range(10): unit(main0+pitch*(i+0.5),0.30,office=(i==0))
    for i in range(9): unit(main0+pitch*(i+1.5),3.55)
    for i in range(9):
        vc=main0+pitch*(i+1.0)
        W((U0,vc-0.8),(U0,vc+0.8),[0.5],1.4,1.0,2.55,mat="roof")
        W((U0,vc-0.8),(U0,vc+0.8),[0.5],1.4,4.25,5.8,mat="roof")
    W((U1,V0),(U1,V0+6),[0.30],0.95,0.30,2.45)
    W((U1,V0),(U1,V0+6),[0.72],1.5,1.0,2.6,kind="disc",mat="roof")
    W((U1,V0),(U1,V0+6),[0.45],1.6,4.2,5.85,mat="roof")
    W((U0-0.4,V0),(U1,V0),[0.30,0.55,0.80],1.15,4.2,5.85,mat="roof")
    W((U0-0.4,V0),(U1,V0),[0.55],1.5,1.0,2.6,kind="disc",mat="roof")
    W((U0-0.4,V0),(U1,V0),[0.18],0.95,0.30,2.45)
    s.band(U0,U1,V0,V1,3.28,3.52,mat="trim",off=0.08)
    for i in range(24):
        v=V0+0.8+i*(Dp-1.6)/23
        s.box(U1+0.15,U1+0.72,v-0.07,v+0.07,6.12,6.32,mat="accent")
        s.box(U0-0.72,U0-0.15,v-0.07,v+0.07,6.12,6.32,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: re-spaced bays door+picture+casements+transom, office bay, clapboard south addition, no balcony.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
