#!/usr/bin/env python3
"""Dustin Agricultural Building (88001385), Rutherford and Fourth Sts., Dustin.
Evidence: 1936 WPA single-story rectangular native-sandstone agricultural building (nomination 64x77ft), flat roof parapets, vehicle-size entries, south flat-arch main entry, side entries flat porches on braces, wood-filled windows cut-stone sills/lintels. Photos viewed. Footprint 36m long vs nomination 23.5m: merged/too-long, identity_held.
MATCH: score39.5 dist0.5 but footprint too-long vs nomination dims; GERS 90e7915a-a9d2-46e2-b632-82c9e7a0b4e8 v4 score 39.5 dist 0.5m area 684.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 36.4m at 270.0deg, v depth 18.8m, front at +v, centre offset (0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001385"; NAME='Dustin Agricultural Building'; GERS="90e7915a-a9d2-46e2-b632-82c9e7a0b4e8"
ANG=270.0; EAVE=4.8; TOTAL=5.4; W=36.4; D=18.8; CU=0.0; CV=-0.0
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.27, 0.23, 1]; TEXTURE="stone"
ANCHOR=(-96.02942750,35.26955350)
FOOTPRINTS=[{'gersId': '90e7915a-a9d2-46e2-b632-82c9e7a0b4e8', 'version': 4, 'outline': [[-96.029531, 35.269718], [-96.029531, 35.269389], [-96.029324, 35.269389], [-96.029324, 35.269718], [-96.029531, 35.269718]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f7cdfdd5e30158c03e92921e86a24140f7cdfdd5e30158c07973b8567ba241403a3fc571e00158c07973b8567ba241403a3fc571e00158c03e92921e86a24140f7cdfdd5e30158c03e92921e86a24140",-96.02942750,35.26955350)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-.15,W2+.15,-D2-.15,D2+.15,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,3.6,.1,4.05,'arch',mat='roof')  # south flat-arch main entry
    for t in (.14,.3,.7,.86): s.win(F,t,1.2,1.5,3.4)
    for seg in (Lf,Rt): s.win(seg,.5,3.2,.1,3.7,'door')
    for t in (.18,.38,.62,.82): s.win(Bk,t,1.2,1.5,3.4)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,4.55,5.05,mat='wall',off=.12)
    s.box(-2.2,2.2,D2,D2+.25,3.95,4.25,mat='trim')

    # Stage 5 fix (judge: 36 m merged slab vs documented 64x77 ft): the
    # documented 23.5 m core is articulated inside the too-long footprint
    # (raised parapet, corner pilasters, transverse joints, lower end roof
    # caps) without claiming the merged ends away; flat-arch main entry,
    # vehicle entries with lintels, side porches on columns, cut-stone
    # sills/lintels. Footprint problem held unchanged.
    for u in (-11.75,11.75):
        s.box(u-.2,u+.2,-D2-.18,D2+.18,0,5.6,mat='trim')
        s.box(u-.42,u+.42,D2-.1,D2+.3,0,5.85,mat='trim'); s.box(u-.42,u+.42,-D2-.3,-D2+.1,0,5.85,mat='trim')
    s.box(-11.75,11.75,D2-.28,D2+.22,EAVE,5.8,mat='wall'); s.box(-11.75,11.75,-D2-.22,-D2+.28,EAVE,5.8,mat='wall')
    s.box(-W2,-11.75,-D2,D2,4.85,5.12,mat='roof'); s.box(11.75,W2,-D2,D2,4.85,5.12,mat='roof')
    for t in (.14,.3,.7,.86):
        u=-W2+t*W
        s.box(u-.78,u+.78,D2-.04,D2+.2,3.44,3.66,mat='trim'); s.box(u-.78,u+.78,D2-.04,D2+.2,1.28,1.48,mat='trim')
    for t in (.18,.38,.62,.82):
        u=-W2+t*W; s.box(u-.78,u+.78,-D2-.2,-D2+.04,3.44,3.66,mat='trim')
    s.box(-2.1,2.1,D2-.04,D2+.26,4.08,4.38,mat='trim')
    for su in (-1,1):
        s.box(su*W2-.14,su*W2+su*1.7,-2.0,2.0,3.72,3.98,mat='roof')
        s.box(su*W2-.12,su*W2+.12,-1.95,1.95,3.72,4.02,mat='trim')
        for v in (-1.7,1.7): s.column(su*(W2+1.42),v,0,3.74,.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.4m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
