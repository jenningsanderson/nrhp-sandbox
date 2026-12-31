#!/usr/bin/env python3
"""Lee, Charles W. and Leah, House (277 W. 100 North, Torrey).
Evidence: Charles W. and Leah Lee House (c.1895, renovated 1995), 277 W 100 North, Torrey. Section 7 + Photos pp.1,3,5 viewed. One-story hall-parlor log house ~21ft9x17ft, centered front door flanking windows, sandstone foundation, half-dovetail logs lime chinking, 4/4 front windows / 4-light casements elsewhere, hipped wood-shingle roof box cornice, sleeping loft; compound bunkhouse/outhouse/octagonal cabin/chicken coop/cistern NOT modelled. Photo shows porch addition beside log block.
MATCH: Identity-held: nearest candidate 20.6m score 19.4, 168m2 18.1x9.7m E-W trace west of NRHP point, interpreted merged compound trace (house+porch/additions); log house modelled as east portion + porch west within trace. Smaller 328f62f0 38m2 size-perfect but 64m west rejected (likely bunkhouse/outbuilding, no address convergence). Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="96001325"; NAME='Lee, Charles W. and Leah, House'; GERS="fb37eb02-7efa-45aa-95e0-1910b1300bde"
ANG=0; EAVE=3.0; TOTAL=5.0
WALL=[0.34, 0.24, 0.16, 1]; ROOF=[0.34, 0.28, 0.23, 1]; ACCENT=[0.18, 0.13, 0.09, 1]; TEXTURE="stucco"
ANCHOR=(-111.42693376, 38.300512219999995)
FOOTPRINTS=[
 {'gersId': 'fb37eb02-7efa-45aa-95e0-1910b1300bde', 'version': 2, 'outline': [[-111.4270154, 38.3004773], [-111.4268096, 38.3004799], [-111.4268113, 38.3005646], [-111.4270171, 38.300562], [-111.4270154, 38.3004773]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000db78663854db5bc05e58480a762643409b6736d950db5bc07ccd1720762643400cc457e050db5bc0ecaa9be6782643404cd5873f54db5bc0ce35ccd078264340db78663854db5bc05e58480a76264340",-111.42693376,38.300512219999995)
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

    # Documented 21ft9x17ft (6.63x5.18 m) log house, east of merged trace;
    # west is a low open porch only.
    b=U1-0.6; a=b-6.63; c=CV-2.59; d=CV+2.59
    s.box(a-0.12,b+0.12,c-0.12,d+0.12,0,0.45,mat="trim")
    s.walls(a,b,c,d,0.45,3.0)
    s.roof_hip(a,b,c,d,3.0,5.0,2.45,over=0.45)
    W((a,c),(b,c),[0.5],1.0,0.45,2.55)
    W((a,c),(b,c),[0.18,0.82],0.85,1.05,2.45)
    W((a,d),(b,d),[0.30,0.70],0.75,1.05,2.35)
    W((b,c),(b,d),[0.5],0.75,1.05,2.35)
    W((a,c),(a,d),[0.5],0.75,1.05,2.35)
    for i in range(7):
        h=0.72+i*0.33; s.band(a,b,c,d,h,h+0.07,mat="trim",off=0.035)
    for u in (a,b):
        for v in (c,d):
            for i in range(7):
                h=0.58+i*0.33; s.box(u-0.12,u+0.12,v-0.12,v+0.12,h,h+0.15,mat="accent")
    pa=a-3.4
    s.box(pa,a,c+0.3,d-0.3,0,0.30,mat="trim")
    s.roof_shed_u(pa,a,c+0.3,d-0.3,2.25,2.75,over=0.25)
    for v in (c+0.55,CV,d-0.55): s.column(pa+0.25,v,0.30,2.28,0.09,mat="accent")
    s.steps(((a,c),(b,c)),0.5,w=1.3,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: documented 21ft9x17ft log house only + low porch; merged slab/second volume removed.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
