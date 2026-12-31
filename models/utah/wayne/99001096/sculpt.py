#!/usr/bin/env python3
"""Morrell, Lesley, Line Cabin and Corral (Confluence of Middle Desert Wash and Cathedral Valley, Torrey).
Evidence: Lesley Morrell Line Cabin and Corral (1935, reassembled), Cathedral Valley, Capitol Reef. Section 7 + Photos pp.1,3 viewed. One-room one-story rectangular ~10x14ft squared logs half-lapped corners, rubble stone foundation, mortar chinking/battens, gabled roof + gable ends wood shingles, entry centered north, small 6-pane window east of entry, small square south window; corral 25ft away NOT modelled.
MATCH: Identity-held: only candidate, named 'Morrell Cabin' sim 0.53, 17.7m2 4.1x4.3m size-convergent 10x14ft, but 90.9m from NRHP point (remote point offset). Name+size+isolation convergence. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="99001096"; NAME='Morrell, Lesley, Line Cabin and Corral'; GERS="2c0b97b0-4196-40e7-8e60-5b6f571e28d2"
ANG=0; EAVE=2.5; TOTAL=3.85
WALL=[0.38, 0.28, 0.19, 1]; ROOF=[0.36, 0.29, 0.22, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-111.36506526000001, 38.48376206)
FOOTPRINTS=[
 {'gersId': '2c0b97b0-4196-40e7-8e60-5b6f571e28d2', 'version': 2, 'outline': [[-111.3650465, 38.4837777], [-111.3650934, 38.4837777], [-111.3650934, 38.4837386], [-111.3650465, 38.4837386], [-111.3650465, 38.4837777]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003cc1feeb5cd75bc05d047c6dec3d4340123fb5b05dd75bc05d047c6dec3d4340123fb5b05dd75bc00b687d25eb3d43403cc1feeb5cd75bc00b687d25eb3d43403cc1feeb5cd75bc05d047c6dec3d4340",-111.36506526000001,38.48376206)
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

    # Documented ~10x14 ft (3.05x4.27 m) inset in 4.1x4.3 m trace.
    a,b=CU-2.13,CU+2.13; c,d=CV-1.52,CV+1.52
    s.box(a-0.10,b+0.10,c-0.10,d+0.10,0,0.32,mat="accent")
    s.walls(a,b,c,d,0.32,2.5)
    s.roof_gable(a,b,c,d,2.5,3.85,axis="u",over=0.40,mat="roof",gable="accent")
    W((a,d),(b,d),[0.42],0.90,0.32,2.20)
    W((a,d),(b,d),[0.74],0.62,1.20,2.0)
    W((a,c),(b,c),[0.5],0.62,1.20,1.95)
    for i in range(6):
        h=0.58+i*0.32; s.band(a,b,c,d,h,h+0.07,mat="trim",off=0.035)
    for u in (a,b):
        for v in (c,d): s.box(u-0.11,u+0.11,v-0.11,v+0.11,0.32,2.5,mat="accent")
        for i in range(5):
            v=c+0.35+i*(d-c-0.7)/4
            gh=2.5+1.35*(1-abs(v-CV)/((d-c)/2))
            s.box(u-0.06,u+0.06,v-0.05,v+0.05,2.5,gh-0.05,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: documented 10x14ft plan inset in trace, shingled gables, no invented steps.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
