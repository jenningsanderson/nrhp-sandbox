#!/usr/bin/env python3
"""Hubbard, William and Mabel Donahoo, House (91000310), 323 E. 5th St., Grandfield.
Evidence: 1919 two-story frame Craftsman/Prairie house, dark-red clapboard white trim, low cross-gabled wood-shingle roof wide eaves exposed rafters, shed dormer, wrap-around porch brick/wood square columns brick railings, 4-over-1 triplet windows banding second story, offset entry. Photos viewed. Footprint is named Hubbard Mansion 20x46m lot-scale polygon, far larger than house; house modelled as ~17x16m mass in north portion of footprint centred on NRHP point (stage-5), footprint_problem too-big/lot.
MATCH: point-in named footprint score 90 but area 921m2 is lot-scale, identity_held footprint too-big; GERS 7fa90e24-d017-4b4b-b5fd-04da4fa0e5e2 v1 score 90.0 dist 0.0m area 921.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 17.0m at 181.4deg, v depth 16.0m, front at -v (south, stage-5), centre offset (0.0,-13.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="91000310"; NAME='Hubbard, William and Mabel Donahoo, House'; GERS="7fa90e24-d017-4b4b-b5fd-04da4fa0e5e2"
ANG=181.4; EAVE=6.4; TOTAL=9.0; W=17.0; D=16.0; CU=0.0; CV=-13.0
WALL=[0.38, 0.16, 0.13, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="clapboard"
ANCHOR=(-98.67984935,34.22733952)
FOOTPRINTS=[{'gersId': '7fa90e24-d017-4b4b-b5fd-04da4fa0e5e2', 'version': 1, 'outline': [[-98.6797469, 34.2275499], [-98.6799643, 34.2275454], [-98.6799518, 34.2271292], [-98.6797344, 34.2271336], [-98.6797469, 34.2275499]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac4324f980ab58c0a25ae95a201d4140a4bcfb8884ab58c078ad2935201d4140cef68d5484ab58c0bbfbd291121d4140d67db6c480ab58c050e9bbb6121d4140ac4324f980ab58c0a25ae95a201d4140",-98.67984935,34.22733952)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    # Stage 5 fix: house re-placed in the north portion of the lot-scale
    # polygon centred on the NRHP point (was modelled at the far south end,
    # ~28 m from the point; front now faces south), triplet 4/1 window
    # banding, brick porch railings + square columns on wrap porch, exposed
    # rafter brackets, offset entry. Lot-scale footprint flag unchanged.
    s=UVSculptor(PTS,T,_th)
    F1=((W2,-D2),(-W2,-D2)); B1=((-W2,D2),(W2,D2))
    L1=((-W2,-D2),(-W2,D2)); R1=((W2,D2),(W2,-D2))
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=.55)
    s.roof_gable(-4.6,4.6,-D2,D2,EAVE-.25,TOTAL-.5,axis='v',over=.4)  # cross gable
    for c in (.18,.5,.82):                                     # triplet banding, 2nd fl.
        for d in (-.05,0,.05): s.win(F1,c+d,.68,4.0,5.9)
    for t in (.16,.66,.84): s.win(F1,t,1.5,1.0,2.8)
    s.win(F1,.42,1.3,.2,2.9,'door')                           # offset entry
    s.win(F1,.35,.45,1.0,2.9)                                 # sidelight
    for seg in (L1,R1):
        for t in (.25,.5,.75): s.win(seg,t,1.5,1.0,2.8); s.win(seg,t,1.5,4.0,5.9)
    for u in (-3.4,0,3.4):  # back windows as panels (outward-from-centroid
        # would offset win() inside, house being north of footprint centre)
        s.box(u-.72,u+.72,D2-.02,D2+.1,.94,2.86,mat='trim')
        s.box(u-.65,u+.65,D2+.04,D2+.16,1.0,2.8,mat='accent')
        s.box(u-.72,u+.72,D2-.02,D2+.1,3.94,5.96,mat='trim')
        s.box(u-.65,u+.65,D2+.04,D2+.16,4.0,5.9,mat='accent')
    s.band(-W2,W2,-D2,D2,3.65,3.95,mat='trim',off=.09)        # white trim banding
    s.band(-W2,W2,-D2,D2,6.05,6.4,mat='trim',off=.1)
    s.brackets(F1,6.05,n=11); s.brackets(B1,6.05,n=11)        # exposed rafters
    # wrap-around porch (front + east), brick railings, square columns
    s.box(-W2-.2,W2+.2,-D2-2.0,-D2,2.95,3.25,mat='roof')
    s.box(W2,W2+1.8,-D2,D2,2.95,3.25,mat='roof')
    s.box(-W2-.2,W2+.2,-D2-2.0,-D2,0,.4,mat='trim')
    for u in (-W2+.4,-W2/2,0,W2/2,W2-.4):
        s.box(u-.28,u+.28,-D2-2.1,-D2-1.55,0,3.0,mat='accent')
    s.box(-W2+.7,-.6,-D2-2.05,-D2-1.7,.4,1.05,mat='wall')     # brick railings
    s.box(1.8,W2-.7,-D2-2.05,-D2-1.7,.4,1.05,mat='wall')
    for v in (-D2+.6,0,D2-.6):
        s.box(W2+1.25,W2+1.8,v-.28,v+.28,0,3.0,mat='accent')
    s.box(W2+1.45,W2+1.8,-D2+.9,D2-.9,.4,1.05,mat='wall')
    s.dormer(0,-D2+2.2,'S',6.0,w=3.2,h=1.4,depth=2.0)         # shed dormer, front
    s.chimney(W2-2.5,-1,6.2,9.6,.8)
    s.steps(F1,.42,w=2.4,top=.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
