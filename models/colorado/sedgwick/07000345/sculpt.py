#!/usr/bin/env python3
"""Sedgwick County Courthouse (07000345), 315 Cedar St., Julesburg.
Evidence (text+photos): Rectangular buff brick/terra-cotta courthouse 3-story central block 2-story wings raised basement, flat roof shallow parapet dentil/basketweave cornice, terra-cotta sill/lintel bands, tall north chimney. Photo1 viewed.
MATCH: candidate#0 score108.4 dist0.0m area518m2 name=Sedgwick County Offices evidence=['point-in-footprint', 'dist 0.0m', "name-sim 0.73 'Sedgwick County Offices'"]; problem: none; 2002 annex/garage not modelled. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 26.8m at 131.8deg, v depth 22.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07000345'; NAME='Sedgwick County Courthouse'; GERS='79744be6-feb3-44f3-a776-173f6bb00c60'
ANG=131.8; EAVE=11.8; TOTAL=12.8; W=26.8; D=22.1
WALL=[0.78, 0.62, 0.44, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/terra-cotta'
ANCHOR=(-102.2647899, 40.988385442857144)
FOOTPRINTS=[{"gersId":'79744be6-feb3-44f3-a776-173f6bb00c60',"version":2,"outline":[[-102.2649831, 40.9884152], [-102.2647989, 40.9882343], [-102.2646602, 40.988315], [-102.2646063, 40.9883462], [-102.2647072, 40.9884452], [-102.2647905, 40.988527], [-102.2649831, 40.9884152]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000881fad7bf59059c0456fa763847e444013e11577f29059c08aa427767e7e444061e35531f09059c0b8921d1b817e44403234434fef9059c01d10d720827e444002c177f6f09059c0b0f14f5f857e4440a872da53f29059c0431b800d887e4440881fad7bf59059c0456fa763847e4440',-102.2647899,40.988385442857144)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.21,'rect')
        s.win(Bk,t,1.05,0.9,3.21,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.21,'rect'); s.win(Rt,t,1.0,0.9,3.21,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.63,6.94,'rect')
        s.win(Bk,t,1.05,4.63,6.94,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,4.63,6.94,'rect'); s.win(Rt,t,1.0,4.63,6.94,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 2==0): s.win(F,t,1.15,8.37,10.68,'rect')
        s.win(Bk,t,1.05,8.37,10.68,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,8.37,10.68,'rect'); s.win(Rt,t,1.0,8.37,10.68,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.73,3.95,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(7.5,0,EAVE-0.4,TOTAL+0.9,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.8m/total 12.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
