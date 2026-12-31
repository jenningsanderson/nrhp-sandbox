#!/usr/bin/env python3
"""Torrey Log Church--Schoolhouse (Approximately 49 E. Main St., Torrey).
Evidence: Torrey Log Church--Schoolhouse (c.1898, moved 1991), ~49 E Main, Torrey. Section 7 + Photos pp.1-2 viewed. Sawn-log 37x21ft single room, half-dovetail corners, entrance centered narrow south elevation (pair doors historic), 3 evenly spaced 6/6 windows east+west with hybrid lintel/pediment heads, no north openings, tall steep hip roof flared eaves wood shingles, square plank bell tower above south entry bell visible, truncated hip tower cap flared eaves.
MATCH: Top candidate score 53.6 (>=34, margin 53.6), name exact sim 1.00, 11.4m, 96m2 7.7x12.6m N-S rectangle converging 37x21ft rotated plan.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="93000411"; NAME='Torrey Log Church--Schoolhouse'; GERS="95b1bcc2-d7bb-4bf8-ad0d-9583896fb825"
ANG=0; EAVE=3.2; TOTAL=8.3
WALL=[0.33, 0.23, 0.15, 1]; ROOF=[0.3, 0.24, 0.19, 1]; ACCENT=[0.18, 0.13, 0.09, 1]; TEXTURE="stucco"
ANCHOR=(-111.42008572, 38.299301879999994)
FOOTPRINTS=[
 {'gersId': '95b1bcc2-d7bb-4bf8-ad0d-9583896fb825', 'version': 3, 'outline': [[-111.4201209, 38.2993472], [-111.4201201, 38.2992335], [-111.4200329, 38.2992339], [-111.4200338, 38.2993476], [-111.4201209, 38.2993472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006e77c542e3da5bc018135102512643401b796a3fe3da5bc00e2f88484d2643409e2facd1e1da5bc0612de34b4d264340bc8d72d5e1da5bc06b11ac05512643406e77c542e3da5bc01813510251264340",-111.42008572,38.299301879999994)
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

    s.box(U0-0.08,U1+0.08,V0-0.08,V1+0.08,0,0.35,mat="trim")
    s.walls(U0,U1,V0,V1,0.35,3.2)
    s.roof_hip(U0,U1,V0,V1,3.2,5.95,3.3,over=0.50)
    W((U0,V0),(U1,V0),[0.5],1.45,0.35,2.60); head_s(CU,V0,1.8,2.68)
    for sd in (U0,U1):
        W((sd,V0),(sd,V1),[0.22,0.50,0.78],0.90,1.05,2.60)
        for t in (0.22,0.50,0.78):
            (head_w if sd==U0 else head_e)(sd,V0+Dp*t,1.25,2.68)
    for i in range(8):
        h=0.62+i*0.32; s.band(U0,U1,V0,V1,h,h+0.07,mat="trim",off=0.035)
    for u in (U0,U1):
        for v in (V0,V1):
            for i in range(8):
                h=0.48+i*0.32; s.box(u-0.13,u+0.13,v-0.13,v+0.13,h,h+0.16,mat="accent")
    # Narrow plank bell tower over south entry, open stage, visible bell.
    tw=1.15; tc_u,tc_v=CU,V0+1.15
    s.box(tc_u-tw/2,tc_u+tw/2,tc_v-tw/2,tc_v+tw/2,3.6,6.45,mat="accent")
    for i in range(6):
        h=4.85+i*0.28; s.band(tc_u-tw/2,tc_u+tw/2,tc_v-tw/2,tc_v+tw/2,h,h+0.04,mat="wall",off=0.02)
    s.box(tc_u-tw/2-0.08,tc_u+tw/2+0.08,tc_v-tw/2-0.08,tc_v+tw/2+0.08,6.45,6.60,mat="trim")
    for du in (-tw/2+0.08,tw/2-0.08):
        for dv in (-tw/2+0.08,tw/2-0.08):
            s.box(tc_u+du-0.08,tc_u+du+0.08,tc_v+dv-0.08,tc_v+dv+0.08,6.60,7.45,mat="accent")
    s.cyl(tc_u,tc_v,0.24,6.78,7.22,mat="accent",seg=10)
    s.cone(tc_u,tc_v,0.30,7.22,7.42,mat="accent",seg=10)
    s.box(tc_u-tw/2-0.10,tc_u+tw/2+0.10,tc_v-tw/2-0.10,tc_v+tw/2+0.10,7.45,7.58,mat="trim")
    s.pyramid(tc_u,tc_v,0.88,0.88,7.58,8.30,mat="roof")
    s.steps(((U0,V0),(U1,V0)),0.5,w=1.7,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: narrow plank bell tower, open bell stage + bell, hybrid window heads, dark logs.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
