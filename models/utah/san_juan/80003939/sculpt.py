#!/usr/bin/env python3
"""Oljato Trading Post (SW of Blanding, Blanding).
Evidence: Oljato Trading Post (1921, additions 1930s): roughly rectangular single-story adobe structure, flat/gently sloping roof (shingles on attached newer post, original log/branch dirt-sod roof), hogan in front included in nomination but not modelled (Section 7; Photos pp.1-4 viewed, stone/adobe front with small windows).
MATCH: Top ae67de52 score 37.6, 2.4 m, 231 m2; margin only 4.1 over a2d95e44 (104 m2 north, likely addition/hogan-side block) — chosen by size/distance convergence with main post, identity held, anchor unverified.
Frame u at 9 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="80003939"; NAME='Oljato Trading Post'; GERS="ae67de52-b7e6-4bc0-b0b0-dbbd5b775536"
ANG=9; EAVE=3.0; TOTAL=3.5
WALL=[0.7, 0.55, 0.4, 1]; ROOF=[0.5, 0.4, 0.3, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-110.31831622499999, 37.03637655)
FOOTPRINTS=[
 {'gersId': 'ae67de52-b7e6-4bc0-b0b0-dbbd5b775536', 'version': 1, 'outline': [[-110.3181997, 37.036429], [-110.3184364, 37.0364234], [-110.3184328, 37.0363241], [-110.318196, 37.0363297], [-110.3181997, 37.036429]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000354646625d945bc020d099b4a9844240c8f6104361945bc091e79f85a9844240517ef73361945bc040c7a244a6844240f46dc1525d945bc0cfaf9c73a6844240354646625d945bc020d099b4a9844240",-110.31831622499999,37.03637655)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.box(a-0.25,b+0.25,c0-0.25,d0+0.25,EAVE,TOTAL,mat='roof')  # flat roof/parapet stays flat
    # documented small-window rhythm, regular, door bay kept clear
    W(((a,c0),(b,c0)),[0.08,0.2,0.32,0.68,0.8,0.92],0.75,1.35,2.35,'rect')
    W(((a,d0),(b,d0)),[0.12,0.3,0.5,0.7,0.88],0.75,1.35,2.35,'rect')
    W(((b,c0),(b,d0)),[0.3,0.7],0.75,1.35,2.35,'rect')
    W(((a,c0),(a,d0)),[0.3,0.7],0.75,1.35,2.35,'rect')
    # trading-post entry bay: wide double door under flat canopy on posts
    W(((a,c0),(b,c0)),[0.5],1.7,0.4,2.55,'door')
    s.steps(((a,c0),(b,c0)),0.5,w=2.2,top=0.4,n=3)
    s.box(CU-2.4,CU+2.4,c0-1.7,c0,EAVE-0.25,EAVE-0.05,mat='roof')
    for u in (CU-2.2,CU+2.2): s.column(u,c0-1.5,0.4,EAVE-0.25,0.1)
    for i in range(11):  # viga ends under front parapet
        u=a+(b-a)*(0.05+0.09*i); s.box(u-0.09,u+0.09,c0-0.35,c0,2.68,2.86,mat='accent')
    s.band(a,b,c0,d0,EAVE-0.35,EAVE-0.05,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0 m, total 3.5 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
