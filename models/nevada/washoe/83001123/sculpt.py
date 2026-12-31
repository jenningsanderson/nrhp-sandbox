#!/usr/bin/env python3
"""Tyson House (242 W. Liberty St., Reno).
Evidence: 1904-06 two-and-half-story wood-frame Queen Anne/Colonial Revival, clapboard+shingles, octagonal 2.5-story corner tower peaked roof, three gables intersecting pyramidal/hipped roof, two 2.5-story slanted gabled bays + smaller square bay, rounded porch simple columns/balustrade (Section 7; photo northwest elevation).
MATCH: ACCEPT top: score 39.6, 0.4 m, 191 m2.
Frame u at 198 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001123"; NAME="Tyson House"; GERS="1a50d7c1-9bd3-4082-9eba-bfd02ff37bcc"
ANG=198; EAVE=6.6; TOTAL=11.0
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-119.81485922307692, 39.52087256153846)
FOOTPRINTS=[
 {'gersId': '1a50d7c1-9bd3-4082-9eba-bfd02ff37bcc', 'version': 3, 'outline': [[-119.8148952, 39.5208221], [-119.8148739, 39.5207671], [-119.8147751, 39.5207898], [-119.8147964, 39.5208448], [-119.8147881, 39.5208468], [-119.8148131, 39.5209113], [-119.8148214, 39.5209094], [-119.8148327, 39.5209385], [-119.8148759, 39.5209285], [-119.81488, 39.5209389], [-119.8149418, 39.5209247], [-119.8149554, 39.5209052], [-119.8149209, 39.5208162], [-119.8148952, 39.5208221]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000b66a323e27f45dc05b446f4caac243404bb7dbe426f45dc098aa0f7fa8c243401706764625f45dc0928b7b3da9c2434082b9cc9f25f45dc05525db0aabc24340e1aafc7c25f45dc0f61ca21babc243408d36d8e525f45dc0f5ceb238adc243402e45a80826f45dc0e996c228adc24340878d0d3826f45dc0185dde1caec243401c333fed26f45dc0f486fbc8adc24340878a71fe26f45dc06b5b3920aec243402dc9a60128f45dc0dd161ba9adc24340b6acb13a28f45dc07e288705adc24340ec94fda927f45dc00e1df11aaac24340b66a323e27f45dc05b446f4caac24340",-119.81485922307692,39.52087256153846)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Slanted gabled bays + square bay, shingle gable panels, third gable lowered, porch columns/balustrade only, tower windows each level.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.box(-4.98,6.85,-7.36,10.62,0,.45,mat='trim')
    s.walls(-4.73,6.6,-7.11,10.37,.45,6.6); s.roof_hip(-4.73,6.6,-7.11,10.37,6.6,9.6,inset=3.4,over=.5)  # pyramidal/hipped
    s.cyl(-4.33,-6.71,2.0,.45,8.8,mat='wall',seg=8); s.cone(-4.33,-6.71,2.35,8.8,11.0,seg=8)  # octagonal corner tower
    W((-6.2,-8.2),(-2.5,-8.2),[.5],.9,1.4,3.2); W((-6.2,-8.2),(-2.5,-8.2),[.5],.9,4.4,6.1); W((-6.2,-8.2),(-2.5,-8.2),[.5],.8,7.2,8.4)
    for u in (-1.2,3.4):  # two 2.5-story slanted gabled bays
        s.prism([(u-1.6,-7.11),(u-1.1,-8.3),(u+1.1,-8.3),(u+1.6,-7.11)],.45,6.6,mat='wall')
        s.roof_gable(u-1.7,u+1.7,-8.4,-5,6.6,8.9,axis='v',over=.3)
        s.walls(u-1.7,u+1.7,-8.45,-8.3,6.6,7.9,sides='S')  # shingle gable panel
        W((u-1.1,-8.3),(u+1.1,-8.3),[.25,.5,.75],.6,1.3,3.1); W((u-1.1,-8.3),(u+1.1,-8.3),[.25,.5,.75],.6,4.3,6.0)
        W((u-1.7,-8.45),(u+1.7,-8.45),[.5],.8,6.9,7.7)
    s.box(5.2,6.9,-8.1,-7.11,.45,5.2,mat='wall'); W((5.2,-8.1),(6.9,-8.1),[.5],.9,1.3,3.1)  # smaller square bay
    s.roof_gable(0,4,-7.11,3,6.5,9.4,axis='v',over=.35)  # third intersecting gable, lowered
    W((-4.73,-7.11),(6.6,-7.11),[.45],1.3,.45,3.1,'door')
    for seg in [((6.6,-7.11),(6.6,10.37)),((-4.73,10.37),(-4.73,-7.11)),((6.6,10.37),(-4.73,10.37))]:
        W(seg[0],seg[1],[.25,.5,.75],1.15,1.3,3.1); W(seg[0],seg[1],[.25,.5,.75],1.15,4.3,6.0)
    # rounded porch: columns + balustrade only, no solid cylinder
    s.box(-3.6,5.5,-9.5,-7.11,0,.45,mat='trim')
    for u in (-3.2,-.5,2.2,5.1): s.column(u,-9.3,.45,3.3,.12)
    s.column(5.6,-8.6,.45,3.3,.12)
    s.roof_shed_v(-3.6,5.5,-9.5,-7.11,3.45,3.85,over=.2); s.rail(((-3.6,-9.4),(5.5,-9.4)),.55,1.4,n=16)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m, total 11.0 m from Section 7 story count/dimensions + photo proportion; Overture height 6.251683712005615 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 3, 3, 3.5],"stage":5}))
if __name__=="__main__":
    main()
