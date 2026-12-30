#!/usr/bin/env python3
"""Nortonia Boarding House (150 Ridge St., Reno).
Evidence: Two-and-half-story wood-frame Queen Anne/Colonial Revival boarding house, stone foundation, intersecting gables composition shingles, fish-scale gable ends, two-story rounded bays, L-shaped porch rounded corner turned columns/balustrade, porch roof balcony, dormers E/W/N (Section 7; photo north elevation).
MATCH: ACCEPT top: score 35.5, 4.5 m, 222 m2.
Frame u at 137 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001121"; NAME="Nortonia Boarding House"; GERS="1d7b0fd9-632e-43f2-a06f-65abd7760cc5"
ANG=137; EAVE=6.4; TOTAL=10.2
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.45, 0.42, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-119.81396813333333, 39.52200168888889)
FOOTPRINTS=[
 {'gersId': '1d7b0fd9-632e-43f2-a06f-65abd7760cc5', 'version': 3, 'outline': [[-119.8139653, 39.5219439], [-119.8139435, 39.5218787], [-119.813848, 39.5218978], [-119.8138523, 39.5219105], [-119.8138358, 39.5219138], [-119.8138498, 39.5219555], [-119.813837, 39.521958], [-119.8138531, 39.522006], [-119.8138888, 39.5219989], [-119.8139113, 39.5220661], [-119.8139784, 39.5220527], [-119.813975, 39.5220427], [-119.814001, 39.5220375], [-119.8140068, 39.5220547], [-119.8140144, 39.5220575], [-119.814023, 39.5220586], [-119.8140321, 39.5220569], [-119.8140405, 39.5220524], [-119.8140452, 39.5220473], [-119.8140477, 39.5220414], [-119.8140473, 39.5220345], [-119.8140449, 39.5220284], [-119.8140399, 39.522023], [-119.814033, 39.5220205], [-119.8140208, 39.5219841], [-119.8140104, 39.5219861], [-119.8139943, 39.5219381], [-119.8139653, 39.5219439]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c0000000ce5e90118f45dc0606cc60ecfc24340ac527aa617f45dc0507dd6ebccc243408ffaeb1516f45dc05b6d0f8ccdc243408f11f52716f45dc0317898f6cdc243401954c0e215f45dc0612a4712cec24340cbb6781d16f45dc0d13b1570cfc2434096d1c8e715f45dc05af10d85cfc24340e30f502b16f45dc06b28b517d1c243402aa50cc116f45dc0240626dcd0c2434012d66b1f17f45dc0d6ecdc0fd3c24340a0e9db3818f45dc0eea4749fd2c24340be30992a18f45dc0cace914bd2c24340537aa69718f45dc08fe4f21fd2c243402f2efaaf18f45dc08e9c3bb0d2c24340479edacf18f45dc0d690b8c7d2c2434047ccecf318f45dc03bccf2d0d2c243403bd9171a19f45dc05913b0c2d2c24340a647533d19f45dc02f66f09cd2c24340cfdd095119f45dc0883b2872d2c243409438865b19f45dc03b14aa40d2c243406ab9d85919f45dc01d71c806d2c2434070bec74f19f45dc0a7ca9cd3d1c24340e708cf3a19f45dc0416150a6d1c243405837de1d19f45dc0b9ab5791d1c24340e190b2ea18f45dc01844ff5fd0c24340a6a613bf18f45dc0b93bc670d0c2434059688c7b18f45dc0a8041fdecec243400ce5e90118f45dc0606cc60ecfc24340",-119.81396813333333,39.52200168888889)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Shrunk 15x14m, intersecting gables + fish-scale panel, two rounded bays, L porch rounded corner columns/balustrade (solid cylinder removed), dormers E/W/N.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # shrunk to ~15x14 in 222m2 fp (was 22.3x16); intersecting gables
    s.box(-7.8,7.8,-7.3,7.3,0,.6,mat='accent')  # stone foundation
    s.walls(-7.5,7.5,-7,7,.6,6.4); s.roof_gable(-7.5,7.5,-7,7,6.4,9.8,axis='u',over=.45)
    s.walls(-4.5,1,-7,2,.6,6.4); s.roof_gable(-4.5,1,-7,2,6.4,9.6,axis='v',over=.4)  # intersecting front gable
    s.walls(-4.5,1,-7.15,-7,6.4,8.2,sides='S')  # fish-scale gable end panel
    for du in (-3.5,-1.75,0): s.box(du-.07,du+.07,-7.22,-7.08,6.4,8.2,mat='trim')
    W((-4.5,-7.15),(1,-7.15),[.5],.9,6.8,8.0)
    for u in (4.6,-6.2):  # two-story rounded bays
        s.cyl(u,-7,1.7,.6,6.1,mat='wall',seg=14); s.cone(u,-7,1.95,6.1,7.4,seg=14)
        W((u-1.2,-8.55),(u+1.2,-8.55),[.25,.5,.75],.7,1.4,3.2); W((u-1.2,-8.55),(u+1.2,-8.55),[.25,.5,.75],.7,4.4,5.9)
    # L porch, rounded corner, turned columns + balustrade (no solid cylinder)
    s.box(-7.5,3,-9.2,-7,0,.6,mat='trim'); s.box(-9.2,-7.5,-9.2,-2,0,.6,mat='trim')
    for u in (-7,-4.5,-2,.5,2.8): s.column(u,-9,.6,3.4,.11)
    for v in (-8.5,-6,-3.5): s.column(-9,v,.6,3.4,.11)
    s.column(-8.6,-8.6,.6,3.4,.11)  # rounded-corner post
    s.roof_shed_v(-7.5,3,-9.2,-7,3.55,3.95,over=.2); s.roof_shed_u(-9.2,-7.5,-9.2,-2,3.55,3.95,over=.2)
    s.rail(((-7.5,-9.1),(3,-9.1)),.7,1.55,n=20); s.rail(((-9.1,-2),(-9.1,-9.1)),.7,1.55,n=14)
    s.box(-4.5,1,-9.2,-7,3.95,4.15,mat='trim'); s.rail(((-4.5,-9.1),(1,-9.1)),4.15,4.95,n=12)  # porch-roof balcony
    W((-7.5,-7),(7.5,-7),[.5],1.5,.6,3.3,'door')
    for seg in [((7.5,-7),(7.5,7)),((-7.5,7),(-7.5,-7)),((7.5,7),(-7.5,7))]:
        W(seg[0],seg[1],[.25,.5,.75],1.15,1.4,3.3); W(seg[0],seg[1],[.25,.5,.75],1.15,4.4,5.9)
    s.dormer(5.5,-6.3,'S',6.0,w=1.1,h=1.3); s.dormer(-7.5,0,'W',6.0,w=1.1,h=1.3); s.dormer(0,6.3,'N',6.0,w=1.1,h=1.3)  # dormers E/W/N

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m, total 10.2 m from Section 7 story count/dimensions + photo proportion; Overture height 6.7531633377075195 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[2.5, 3, 3, 3, 2],"stage":5}))
if __name__=="__main__":
    main()
