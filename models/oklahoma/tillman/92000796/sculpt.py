#!/usr/bin/env python3
"""Tillman County Bank of Grandfield (92000796), 123 W. 2nd St., Grandfield.
Evidence: c.1910 two-story red-brick Italian Renaissance bank, 25ft lot ~75ft deep, two bays wide five long, limestone cornice on brackets, brick parapet, segmental-arch upper windows, limestone belt/base bands, entry west bay front + west side entry, marble disc. Photos viewed.
MATCH: named candidate score57.6 dist0.7 margin29; GERS 87e96483-cb6d-46eb-b7a0-93dc9e238f06 v1 score 57.6 dist 0.7m area 195.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 8.4m at 0.4deg, v depth 23.3m, front at +v, centre offset (0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92000796"; NAME='Tillman County Bank of Grandfield'; GERS="87e96483-cb6d-46eb-b7a0-93dc9e238f06"
ANG=0.4; EAVE=8.3; TOTAL=9.1; W=8.4; D=23.3; CU=0.0; CV=0.0
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-98.68454392,34.23055945)
FOOTPRINTS=[{'gersId': '87e96483-cb6d-46eb-b7a0-93dc9e238f06', 'version': 1, 'outline': [[-98.6844994, 34.2306652], [-98.6845903, 34.2306647], [-98.6845884, 34.2304537], [-98.6844976, 34.2304542], [-98.6844994, 34.2306652]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006d4892d6ceab58c0a329f16f861d41402a6ad553d0ab58c0bb6bbf6b861d4140244edd4bd0ab58c0005fc0817f1d4140318c05cfceab58c0e81cf2857f1d41406d4892d6ceab58c0a329f16f861d4140",-98.68454392,34.23055945)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    # Stage 5 fix: both long sides given five segmental-arch bays (east side
    # was a blank slab), two-bay front strengthened with pilasters, arch
    # trim, larger marble disc, bracketed limestone cornice + brick parapet
    # above, thicker belt/base bands, entry surround + steps.
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-.15,W2+.15,-D2-.15,D2+.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall',off=.06)       # brick parapet
    for t in (.28,.72):
        s.win(F,t,1.5,4.4,7.3,'arch')                         # segmental-arch uppers
        u=-W2+W*t; s.box(u-.95,u+.95,D2,D2+.18,7.3,7.62,mat='trim')
    s.win(F,.28,1.4,.2,3.2,'door'); s.win(F,.72,1.9,.7,3.2)
    s.box(-W2+.55,-W2+2.85,D2,D2+.22,3.2,3.55,mat='trim')     # entry surround head
    for seg in (Lf,Rt):                                       # five bays, both sides
        for t in (.12,.31,.5,.69,.88):
            s.win(seg,t,1.3,4.4,7.3,'arch'); s.win(seg,t,1.2,.8,3.1)
    s.win(Lf,.12,1.3,.2,3.2,'door')                           # west side entry
    for t in (.12,.31,.5,.69,.88): s.win(Bk,t,1.1,4.4,7.3,'arch')
    for u in (-W2+.25,0,W2-.25):                              # front pilasters
        s.box(u-.3,u+.3,D2-.05,D2+.3,0,7.85,mat='wall')
        s.box(u-.38,u+.38,D2-.05,D2+.38,7.5,7.85,mat='trim')
    for u,v in [(-W2,-D2),(-W2,D2),(W2,-D2),(W2,D2)]:         # limestone quoins
        for h in (.8,2.6,4.4,6.2): s.box(u-.3,u+.3,v-.3,v+.3,h,h+.7,mat='trim')
    s.band(-W2,W2,-D2,D2,7.8,8.3,mat='trim',off=.18)          # limestone cornice
    s.brackets(F,7.8,n=7); s.brackets(Lf,7.8,n=16); s.brackets(Rt,7.8,n=16)
    s.band(-W2,W2,-D2,D2,3.7,4.1,mat='trim',off=.13)          # belt band
    s.band(-W2,W2,-D2,D2,0,.8,mat='trim',off=.13)             # base band
    s.win(F,.5,.95,3.25,4.2,'disc')                           # marble disc
    s.steps(F,.28,w=2.2,top=.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.3m/total 9.1m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
