#!/usr/bin/env python3
"""Buehler, John H. and Agnes, House (806 N. River Rd., Midway).
Evidence: 1.5-story Tudor Revival/Craftsman bungalow, irregular plan, irregular intersecting curved hipped roof with overlapping wood shingles curving at eaves (thatched look), pot-rock/stucco/weatherboard walls, tufa buttresses on west facade, two porches under roof extensions with tufa pillars, west-facing to River Road. Photos PDF not digitized (placeholder); exterior from Section 7 + sketch plan in Text PDF viewed. Outbuildings NOT modelled.
MATCH: REASSIGNED: top 6450d645 (48.6 m2, 7x8 m, score 34.6) rejected as outbuilding far too small for irregular-plan bungalow in sketch plan; chosen a7a27078 (304.5 m2, 20x16 m, 14.0 m, score 26.0) size/plan-convergent, <=25 m rule. Identity held (reassignment).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="100003529"; NAME='Buehler, John H. and Agnes, House'; GERS="a7a27078-bcb2-4376-835e-8a48ac872379"
ANG=0; EAVE=3.4; TOTAL=6.8
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.38, 0.3, 0.22, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-111.462198125, 40.523134524999996)
FOOTPRINTS=[
 {'gersId': 'a7a27078-bcb2-4376-835e-8a48ac872379', 'version': 5, 'outline': [[-111.4620826, 40.523205], [-111.4623136, 40.523205], [-111.4623136, 40.523064], [-111.4620827, 40.5230641], [-111.4620826, 40.523205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003ec3e5c292dd5bc0450da661f8424440bf1fc88b96dd5bc0450da661f8424440bf1fc88b96dd5bc083dbdac2f3424440082351c392dd5bc0189bb1c3f34244403ec3e5c292dd5bc0450da661f8424440",-111.462198125,40.523134524999996)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # stage-5: house inset in trace; curved thatch eave = flared layered hips
    s.box(CU-7.2,CU+7.2,CV-5.2,CV+5.2,0,0.6,mat='trim')
    s.walls(CU-7.2,CU+7.2,CV-5.2,CV+5.2,0.6,3.4)
    s.walls(CU-7.2,CU-1.0,CV-6.4,CV+5.2,0.6,3.4)
    s.roof_hip(CU-8.1,CU+8.1,CV-6.1,CV+6.1,3.05,4.15,1.1,over=0.35)
    s.roof_hip(CU-7.7,CU+7.7,CV-5.7,CV+5.7,3.75,5.1,1.9,over=0.3)
    s.roof_hip(CU-7.2,CU+7.2,CV-5.2,CV+5.2,4.55,6.9,3.1,over=0.25)
    s.roof_hip(CU-7.2,CU-1.0,CV-6.4,CV+3.4,4.35,6.3,2.0,over=0.25)
    W((CU-7.2,CV-5.2),(CU-7.2,CV+5.2),[0.5],1.2,0.6,2.8,'arch')
    W((CU-7.2,CV-5.2),(CU-7.2,CV+5.2),[0.18,0.82],1.05,1.1,2.8,'arch')
    W((CU-7.2,CV+5.2),(CU+7.2,CV+5.2),[0.2,0.5,0.8],1.0,1.1,2.7)
    W((CU-1.0,CV-6.4),(CU+7.2,CV-5.2),[0.35,0.72],1.0,1.1,2.7)
    W((CU+7.2,CV-5.2),(CU+7.2,CV+5.2),[0.3,0.65],1.0,1.1,2.7)
    s.dormer(CU+2.5,CV+4.1,'N',4.55,w=1.6,h=1.35,depth=1.5)
    s.dormer(CU-4.0,CV-5.3,'S',4.35,w=1.4,h=1.3,depth=1.5)
    for v in (CV-4.2,CV,CV+4.2):
        s.box(CU-8.15,CU-7.15,v-0.55,v+0.55,0,1.5,mat='trim')
        s.box(CU-7.9,CU-7.15,v-0.45,v+0.45,1.5,2.6,mat='trim')
        s.box(CU-7.65,CU-7.15,v-0.35,v+0.35,2.6,3.4,mat='trim')
    s.roof_hip(U0+0.2,CU-7.0,CV-3.6,CV+3.6,3.0,4.0,0.9,over=0.25)
    for v in (CV-3.2,CV,CV+3.2): s.box(U0+0.45,U0+1.25,v-0.4,v+0.4,0,3.0,mat='trim')
    s.box(U0+0.2,CU-7.0,CV-3.6,CV+3.6,0.2,0.62,mat='trim')
    s.roof_hip(CU+1.0,CU+6.6,CV-7.5,CV-5.0,2.95,3.85,0.85,over=0.25)
    for u in (CU+1.5,CU+3.8,CU+6.1): s.box(u-0.38,u+0.38,CV-7.35,CV-6.6,0,2.95,mat='trim')
    s.box(CU+1.0,CU+6.6,CV-7.5,CV-5.0,0.2,0.62,mat='trim')
    s.chimney(CU+3,CV+1.5,5.6,7.5,0.95,mat='trim'); s.chimney(CU-3.5,CV-1.5,5.4,7.3,0.95,mat='trim')
    s.band(CU-7.2,CU+7.2,CV-5.2,CV+5.2,3.12,3.42,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4/ridge 6.8 m, 1.5 story high ceilings; Overture height 5.71 m corroborates roof mass.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
