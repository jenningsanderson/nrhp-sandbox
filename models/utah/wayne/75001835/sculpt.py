#!/usr/bin/env python3
"""Nielson, Hans Peter, Gristmill (3 mi. SE of Bicknell, Bicknell).
Evidence: Hans Peter Nielson Gristmill (Bicknell Gristmill), SE of Bicknell. Section 7 + Photo p.1 viewed. Two-story rectangular frame box gabled roof, tall sandstone foundation/crawl space, post-and-beam, wood plank/clapboard siding unpainted, boxed cornice slight return, 6/6 double-hung windows, diagonal-siding doors, wooden loading platform two sides, two shed-roof rear wings, wood shingle roofs, brick chimney, plain corner/window boards.
MATCH: Top candidate score 38.4 (>=34, margin 38.4), name 'Nielson Grist Mill' sim 0.74, 20.1m, 119m2 10.6x13.7m converging mill+rear wings.
Frame u at 6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="75001835"; NAME='Nielson, Hans Peter, Gristmill'; GERS="2f2d5cf1-12da-45e6-8707-4597062ccd15"
ANG=6; EAVE=6.9; TOTAL=9.5
WALL=[0.42, 0.32, 0.22, 1]; ROOF=[0.3, 0.24, 0.19, 1]; ACCENT=[0.2, 0.15, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-111.51104312, 38.30810246)
FOOTPRINTS=[
 {'gersId': '2f2d5cf1-12da-45e6-8707-4597062ccd15', 'version': 2, 'outline': [[-111.5109948, 38.3081452], [-111.5111005, 38.3081537], [-111.5111156, 38.3080384], [-111.5110099, 38.3080298], [-111.5109948, 38.3081452]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000459b8823b4e05bc0ae354a4d71274340081edfdeb5e05bc019d29794712743406d9e341eb6e05bc0c2f462cd6d274340aa1bde62b4e05bc0c2983e856d274340459b8823b4e05bc0ae354a4d71274340",-111.51104312,38.30810246)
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

    # Main mill + TWO shed-roof rear wings, all inside trace.
    a,b=U0+0.5,U1-0.5; c,d=V0+3.4,V1-1.0
    s.box(a-0.15,b+0.15,V0+0.2,d+0.15,0,1.7,mat="trim")
    for i in range(3):
        h=0.35+i*0.45; s.band(a-0.15,b+0.15,V0+0.2,d+0.15,h,h+0.08,mat="accent",off=0.03)
    s.walls(a,b,c,d,1.7,6.9)
    s.roof_gable(a,b,c,d,6.9,9.5,axis="v",over=0.42)
    for wa,wb in ((U0+0.6,CU-0.25),(CU+0.25,U1-0.6)):
        s.walls(wa,wb,V0+0.3,c+0.2,1.7,4.35)
        s.roof_shed_v(wa,wb,V0+0.3,c+0.2,3.85,4.75,over=0.28)
        W((wa,V0+0.3),(wb,V0+0.3),[0.5],0.85,2.3,3.7)
    W((a,d),(b,d),[0.38],1.15,1.7,3.95)
    for i in range(4):
        u=a+(b-a)*0.38-0.42+i*0.28
        s.box(u,u+0.09,d+0.03,d+0.10,1.85+i*0.42,2.55+i*0.42,mat="trim")
    W((a,d),(b,d),[0.14,0.68],0.85,2.5,4.15); W((a,d),(b,d),[0.22,0.58,0.86],0.85,5.0,6.5)
    W((a,d),(b,d),[0.5],0.65,7.55,8.45)
    W((a,c),(a,d),[0.30,0.78],0.85,2.5,4.15); W((a,c),(a,d),[0.55],0.85,5.0,6.5)
    W((b,c),(b,d),[0.45,0.85],0.85,2.5,4.15); W((b,c),(b,d),[0.30,0.70],0.85,5.0,6.5)
    # Plain loading platforms at wall line, inside trace, no rails.
    s.box(a,b,d,V1,1.45,1.70,mat="accent")
    s.box(b,U1,c+0.6,d,1.45,1.70,mat="accent")
    for u in (a+0.4,CU,b-0.4): s.column(u,V1-0.18,0,1.45,0.09,mat="accent")
    s.band(a,b,c,d,6.62,6.9,mat="trim",off=0.08)
    for u in (a,b):
        for v in (c,d): s.box(u-0.09,u+0.09,v-0.09,v+0.09,1.7,6.9,mat="trim")
    s.chimney(CU,CV+2.2,8.4,9.95,0.55,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: both rear shed wings, plain loading platforms inside trace (no rails), eave 6.9/ridge 9.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
