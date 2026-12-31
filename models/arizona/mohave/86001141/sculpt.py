#!/usr/bin/env python3
"""Gruninger, W. A., Building (86001141), 424 Beale St., Kingman.
Evidence: 1921 two-story 20th-century commercial cast-in-place concrete front/brick rear painted, flat built-up roof flat parapet sides + front gable cornice, prism glass over doors/windows, glass display windows original wood, 2nd-floor bay windows (4 vertical lites), offset single door 1-lite wood frame + second-story entry door, 1-bay storefront flanked by 2 large fixed display windows, side 1/1 double-hung, rear addition. Form+photo read/viewed.
MATCH: Named 'W. A. Gruninger Building' point-in score110.5 area409m2; footprint long/merged-looking vs form dims, flagged in held reason. Armour neighbour bd20 rejected here. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38.4m at 84.1deg, v depth 11.7m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001141"; NAME="Gruninger, W. A., Building"; GERS="b31730e5-7401-447f-a825-13ea0e1217f9"
ANG=84.1; EAVE=7.4; TOTAL=8.4; W=38.4; D=11.7
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.36, 0.31, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.05191082,35.18924695)
FOOTPRINTS=[
 {'gersId': 'b31730e5-7401-447f-a825-13ea0e1217f9', 'version': 1, 'outline': [[-114.0518525, 35.1892112], [-114.0518293, 35.1893959], [-114.0518578, 35.1893983], [-114.0519484, 35.1894038], [-114.0519794, 35.189227], [-114.051963, 35.1892248], [-114.0519836, 35.189064], [-114.0518726, 35.1890506], [-114.0518525, 35.1892112]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d0ed258d51835cc0ba049612389841405f1ed72b51835cc08d3ff61f3e984140b8c260a351835cc0813518343e98414017c5611f53835cc07b5e3b623e98414034c467a153835cc0964220973898414088669e5c53835cc0cbcbab84389841406a7b05b353835cc0ec6cc83f33984140be2374e151835cc0042560cf32984140d0ed258d51835cc0ba04961238984140",-114.05191082,35.18924695)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.18,EAVE,mat='roof'); s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat='wall',off=0.06)  # flat roof + parapet
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.2,1.1,4.4,6.5,'rect')
    s.win(F,0.8,1.1,4.4,6.5,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.17,1.1,4.4,6.5,'rect')
    s.win(Lf,0.33,1.1,4.4,6.5,'rect')
    s.win(Lf,0.5,1.1,4.4,6.5,'rect')
    s.win(Lf,0.67,1.1,4.4,6.5,'rect')
    s.win(Lf,0.83,1.1,4.4,6.5,'rect')
    s.win(Rt,0.17,1.1,4.4,6.5,'rect')
    s.win(Rt,0.33,1.1,4.4,6.5,'rect')
    s.win(Rt,0.5,1.1,4.4,6.5,'rect')
    s.win(Rt,0.67,1.1,4.4,6.5,'rect')
    s.win(Rt,0.83,1.1,4.4,6.5,'rect')
    s.win(Bk,0.25,1.1,4.4,6.5,'rect')
    s.win(Bk,0.5,1.1,4.4,6.5,'rect')
    s.win(Bk,0.75,1.1,4.4,6.5,'rect')
    # Stage 3: materials/refinement + documented features
    s.band(-W2,W2,-D2,D2,7.4,8.05,mat='trim',off=0.1)
    s.roof_gable(-4.2,4.2,D2-0.3,D2+0.55,8.05,9.0,axis='v',over=0.1,gable='trim')  # front gable cornice
    for u in (-3.4,3.4):  # 2nd-story bay windows
        s.box(u-1.25,u+1.25,D2,D2+0.75,3.95,6.85,mat='wall'); s.win(F,0.5+u/W,2.0,4.4,6.5)
    for t in (0.3,0.7): s.win(F,t,3.0,0.6,3.3)  # large display windows
    s.box(-W2,W2,D2,D2+0.12,3.45,3.95,mat='accent')  # prism-glass band
    # Stage 5 fix: one-bay storefront block vs long rear/merged addition
    for sx in (-1,1):
        s.box(min(sx*6.5,sx*W2),max(sx*6.5,sx*W2),-D2,D2,5.35,5.65,mat='roof')  # addition roof, lowered ends
        s.box(sx*6.5-0.25,sx*6.5+0.25,-D2,D2,0,7.6,mat='trim')  # seam piers
    s.box(-6.5,6.5,D2,D2+0.3,7.35,8.1,mat='trim')  # storefront parapet emphasis
    for u in (-3.4,3.4):
        s.box(u-1.35,u+1.35,D2,D2+0.85,3.9,6.95,mat='wall'); s.win(F,0.5+u/W,2.15,4.35,6.6)  # bay windows
    s.win(F,0.5,1.35,0.25,3.35,'door')  # offset entry between display windows
    for t in (0.5-3.4/W,0.5+3.4/W): s.win(F,t,2.9,0.55,3.35)  # large display windows
    s.box(-6.5,6.5,D2,D2+0.16,3.4,3.95,mat='accent')  # prism glass over storefront only
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.0,4.3,6.3)  # side 1/1 rhythm
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.4m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
