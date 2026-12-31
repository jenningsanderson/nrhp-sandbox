#!/usr/bin/env python3
"""Saddle Store (00001366), AR 289, Saddle.
Evidence: 1916 two-story plain-traditional general store, rectangular plan raised continuous concrete foundation/partial basement, flush horizontal board siding, moderately pitched metal gable roof, interior metal flue near SE corner. Front south: pair 1/1 windows flank double-door entry, 6 concrete stairs in cast concrete porch, second story two matching window pairs; west no 1st-floor windows, 2nd two pairs + basement entrance; east no 1st windows, 2nd three singles + 2nd-story door SE (stair removed). Signage GULF / Saddle Store / Pepsi / Gold Crown (pale blank board modelled, lettering not; stage-5 fix removed undocumented red accent from windows/doors/signage and undocumented rear door; paint colours unstated, neutral palette). Outbuilding/privy contributing, not modelled. Text PDF; Photos PDF not digitized, photos in Text PDF.
MATCH: nearest score 30.9 dist 9.1m area 152.8m2, next candidate 278.6m away; isolated building on AR 289 east side. Assumptive nearest, identity_held but strong isolation. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 13.0m at 88deg, v depth 11.8m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001366"; NAME='Saddle Store'; GERS="771876ec-e711-4c03-b674-66eaeeaf21cd"
ANG=88; EAVE=6.8; TOTAL=9.2; W=13.0; D=11.8
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.25, 0.24, 0.23, 1]; TEXTURE="wood"
ANCHOR=(-91.63742245,36.35876665)
FOOTPRINTS=[
 {'gersId': '771876ec-e711-4c03-b674-66eaeeaf21cd', 'version': 4, 'outline': [[-91.6373543, 36.3587098], [-91.6373593, 36.3588271], [-91.6374906, 36.3588235], [-91.6374856, 36.3587062], [-91.6373543, 36.3587098]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c29db069cae856c09ae0e533ea2d42404b53a97ecae856c092b5e10bee2d42407aa05fa5cce856c0a4c4aeeded2d4240f1ea6690cce856c0acefb215ea2d4240c29db069cae856c09ae0e533ea2d4240",-91.63742245,36.35876665)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.box(-W2,W2,-D2,D2,-0.0,0.9,mat='trim')  # raised concrete foundation band
    # Stage 2: openings/features
    F=((-W2,-D2),(-W2,D2)); Bk=((W2,D2),(W2,-D2)); Lf=((-W2,D2),(W2,D2)); Rt=((W2,-D2),(-W2,-D2))
    s.win(F,0.5,1.8,0.9,3.4,'door')
    for t in (0.18,0.82): s.win(F,t,1.0,1.5,3.4)
    for t in (0.14,0.26,0.74,0.86): s.win(F,t,0.95,4.3,6.1)
    for t in (0.30,0.42,0.68,0.80): s.win(Lf,t,0.95,4.3,6.1)
    for t in (0.25,0.5,0.75): s.win(Rt,t,0.95,4.3,6.1)
    s.win(Rt,0.10,1.0,3.6,5.9,'door')  # SE second-story door
    s.win(Lf,0.12,1.1,0.1,1.9,'door')  # basement entrance west
    for t in (0.3,0.7): s.win(Bk,t,1.0,4.3,6.1)  # rear upper windows only; rear door undocumented, removed stage 5
    # Stage 3: materials/refinement
    s.box(-W2-1.5,-W2,-3.2,3.2,0,0.9,mat='trim')  # cast concrete porch
    s.steps(F,0.5,w=2.6,top=0.9,n=4)
    s.box(-W2-0.14,-W2-0.02,-4.2,4.2,6.3,6.8,mat='trim')  # pale blank signage board, lettering not modelled
    s.column(-W2+1.0,-D2+1.0,7.6,9.6,0.14,mat='roof')  # metal flue SE, neutral
    s.band(-W2,W2,-D2,D2,3.75,3.95,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 9.2m two storeys on raised foundation + moderate gable; ML height 4.2m disregarded.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
