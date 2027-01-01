#!/usr/bin/env python3
"""Kasson Municipal Building (82002942), 12 W. Main, Kasson.
Evidence: 1917 Purcell & Elmslie Prairie School municipal building: two-story rectangular brick 62x38 ft, basement exposed rear, about 37 ft grade-to-ridge gable roof, end gables above roofline with terra-cotta coping and hexagonal louver centered in each gable, windows in long low dormers, second-story end facades and rear facade, exposed-concrete banding/paneling, geometric woodwork front entry; photo shows south front sign band, large ground-floor windows/doors, dormer window row, chimney, flagpole.
MATCH: GERS f4a0b1d6-ec4d-4ea5-a8d6-92abfb2d54b1 v2 score 38.5 dist 1.5m area 263.1m2 margin 28.6; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002942"; NAME="Kasson Municipal Building"; GERS="f4a0b1d6-ec4d-4ea5-a8d6-92abfb2d54b1"
ANG=0; EAVE=6.2; TOTAL=11.3
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-92.75045085,44.02933058)
FOOTPRINTS=[{'gersId': 'f4a0b1d6-ec4d-4ea5-a8d6-92abfb2d54b1', 'version': 2, 'outline': [[-92.7503367, 44.0293958], [-92.7505675, 44.0293934], [-92.750565, 44.0292654], [-92.7503342, 44.0292677], [-92.7503367, 44.0293958]]}]
PTS_UV=[(9.14, 7.21), (-9.34, 6.94), (-9.14, -7.2), (9.34, -6.95)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000045df3884053057c0e4d1d73dc3034640317c444c093057c0efdbb529c30346406c21c841093057c0c2f3f7f7be0346408084bc79053057c0212a430bbf03464045df3884053057c0e4d1d73dc3034640",-92.75045085,44.02933058)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.3,9.3,-7.1,7.1,0,EAVE); s.roof_gable(-9.3,9.3,-7.1,7.1,EAVE,TOTAL,axis='u',over=.7)
    # Stage 2: openings/features
    F=((-9.3,-7.1),(9.3,-7.1)); B=((9.3,7.1),(-9.3,7.1)); E=((9.3,-7.1),(9.3,7.1)); W=((-9.3,7.1),(-9.3,-7.1))
    s.win(F,.42,1.5,.25,3.1,'door')
    for t in (.14,.28,.62,.8,.92): s.win(F,t,1.7,1.0,3.2)
    for t in (.15,.3,.45,.6,.75,.9): s.win(B,t,1.25,1.1,3.3); s.win(B,t,1.25,4.2,5.9)
    for seg in (E,W):
        for t in (.25,.5,.75): s.win(seg,t,1.05,1.1,3.2); s.win(seg,t,1.05,4.3,5.9)
        s.win(seg,.5,.95,8.2,9.4,'disc')
    # Stage 3: materials/refinement
    s.box(-7.2,7.2,-6.15,-4.1,7.15,8.55,mat='wall')
    s.roof_shed_v(-7.2,7.2,-6.15,-4.1,8.55,9.15,over=.25)
    for u in (-6,-4,-2,0,2,4,6):
        s.win(((u-.7,-6.15),(u+.7,-6.15)),.5,1.05,7.45,8.3)
    s.box(-8.6,8.6,-7.28,-7.05,3.75,4.65,mat='trim')
    s.band(-9.3,9.3,-7.1,7.1,.75,1.05,mat='trim',off=.08)
    s.band(-9.3,9.3,-7.1,7.1,5.85,6.2,mat='trim',off=.09)
    s.chimney(2.5,0,9.8,12.1,.85)
    s.column(-1.5,-8.3,0,8.6,.05,mat='accent')
    s.steps(F,.42,w=2.2,top=.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 11.3m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
