#!/usr/bin/env python3
"""Austin-Wherritt House (315 E. Center, Heber City).
Evidence: 1903 Austin-Wherritt House: large 2.5-story brick Queen Anne/Classical/Stick, dominating roof planes, rectangular classical porch full width with pediment on double columns, large projecting two-story bay left, second-floor small porch under roof overhang with Eastlake spindle band, stickwork king-post/braces/pendant in front and side gables, small ridge gable with lunette, rough-cut stone lintels/sills, west tripartite stair window with brick corbelling. Photos p.1 viewed (south side facing north). Section 7 read.
MATCH: Top candidate score 25.4 (<34), 239 m2, 14.6 m, margin 25.4 over next; <=25 m rule with large-house size convergence. Identity held (score below bar).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="79002520"; NAME='Austin-Wherritt House'; GERS="d745a87d-2c56-4cab-aecc-889dfebb429e"
ANG=0; EAVE=6.6; TOTAL=10.2
WALL=[0.6, 0.26, 0.2, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-111.407919525, 40.50791855)
FOOTPRINTS=[
 {'gersId': 'd745a87d-2c56-4cab-aecc-889dfebb429e', 'version': 1, 'outline': [[-111.407956, 40.507789], [-111.4078246, 40.5077891], [-111.4078247, 40.5079584], [-111.4079064, 40.5079583], [-111.4079064, 40.5079889], [-111.407991, 40.5079889], [-111.407991, 40.5079379], [-111.4079561, 40.5079379], [-111.407956, 40.507789]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003f8d7bf31bda5bc06022de3aff40444046e059cc19da5bc0f4e1b43bff4044401140c5cc19da5bc03fdde5c70441444010f571231bda5bc0aa1d0fc70441444010f571231bda5bc0921dc0c705414440fd8348861cda5bc0921dc0c705414440fd8348861cda5bc01073ee1b044144400aede6f31bda5bc01073ee1b044144403f8d7bf31bda5bc06022de3aff404440",-111.407919525,40.50791855)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V0+13.0,0,0.7,mat='trim')
    s.walls(U0,U1,V0,V0+13.0,0.7,6.6)
    s.walls(CU-3.2,CU+3.2,V0+13.0,V1,0.7,5.4)
    s.roof_gable(U0,U1,V0,V0+13.0,6.6,10.2,axis='v',over=0.6)
    s.roof_gable(U0,U1,V0+3.1,V0+9.9,6.6,9.6,axis='u',over=0.5)
    s.roof_gable(CU-3.2,CU+3.2,V0+12.6,V1,5.4,7.6,axis='v',over=0.45)
    W((U0,V0),(U1,V0),[0.55],1.25,0.7,3.1,'door')
    W((U0,V0),(U1,V0),[0.18,0.85],1.1,1.2,3.3); W((U0,V0),(U1,V0),[0.18,0.55,0.85],1.0,4.1,6.1)
    W((U0,V0),(U1,V0),[0.5],0.85,7.2,8.4,'disc')
    W((U0,V0),(U0,V0+13.0),[0.25,0.55,0.85],1.05,1.2,3.3); W((U0,V0),(U0,V0+13.0),[0.25,0.85],1.0,4.1,6.1)
    W((U1,V0),(U1,V0+13.0),[0.3,0.7],1.05,1.2,3.3); W((CU-3.2,V1),(CU+3.2,V1),[0.3,0.7],1.0,1.2,3.1)
    s.cyl(U0+1.8,V0+1.2,2.3,0.7,6.6,seg=8)
    s.cone(U0+1.8,V0+1.2,2.75,6.6,7.55,seg=8); s.cone(U0+1.8,V0+1.2,1.95,7.5,8.65,seg=8)
    s.cyl(U0+1.8,V0+1.2,2.42,3.55,3.82,mat='trim',seg=8)
    s.roof_hip(U0+0.4,U1-0.4,V0-2.4,V0,3.55,4.45,1.2,over=0.3)
    for t in (0.06,0.28,0.5,0.72,0.94):
        s.column(U0+0.6+(Wd-1.2)*t-0.22,V0-2.15,0.7,3.6,0.11); s.column(U0+0.6+(Wd-1.2)*t+0.22,V0-2.15,0.7,3.6,0.11)
    s.box(U0,U1,V0-2.4,V0,0.35,0.72,mat='trim')
    s.rail(((U0+0.5,V0-2.15),(U1-0.5,V0-2.15)),0.72,1.6,n=14)
    s.dormer(CU,V0+4.6,'S',7.6,w=1.3,h=1.2,depth=1.2)
    s.chimney(CU+3,V0+9.5,8.0,10.6,0.8,mat='wall')
    s.band(U0,U1,V0,V0+13.0,6.3,6.65,mat='trim',off=0.1)

    # stage-5: upper porch, spindle bands, stickwork, bay glazing
    s.box(U0+0.4,U1-0.4,V0-2.4,V0,3.5,3.72,mat='trim')
    for t in (0.06,0.28,0.5,0.72,0.94):
        u=U0+0.6+(Wd-1.2)*t
        s.column(u,V0-2.15,3.72,6.25,0.1)
        s.box(u-0.17,u+0.17,V0-2.32,V0-1.98,6.08,6.28,mat='trim')
    s.roof_hip(U0+0.4,U1-0.4,V0-2.4,V0,6.28,7.05,1.1,over=0.28)
    s.rail(((U0+0.5,V0-2.15),(U1-0.5,V0-2.15)),3.72,4.55,n=16)
    s.rail(((U0+0.5,V0-2.15),(U1-0.5,V0-2.15)),5.75,6.22,n=16)
    s.rail(((U0+0.5,V0-2.15),(U1-0.5,V0-2.15)),3.08,3.5,n=16)
    for h0,h1 in ((1.15,3.25),(4.05,6.05)):
        W((U0+0.15,V0-1.05),(U0+3.45,V0-1.05),[0.2,0.5,0.8],0.9,h0,h1,'arch')
    s.box(CU-0.14,CU+0.14,V0-0.62,V0-0.4,7.0,9.95,mat='trim')
    for i in range(7):
        t=i/6
        s.box(CU-2.6+2.6*t-0.12,CU-2.6+2.6*t+0.12,V0-0.6,V0-0.42,7.35+1.7*t,7.6+1.7*t,mat='trim')
        s.box(CU+2.6-2.6*t-0.12,CU+2.6-2.6*t+0.12,V0-0.6,V0-0.42,7.35+1.7*t,7.6+1.7*t,mat='trim')
    s.cone(CU,V0-0.51,0.15,10.1,10.8,mat='trim',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6/ridge 10.2 m 2.5-story proportion; no Overture height on trace.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
