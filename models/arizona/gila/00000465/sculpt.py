#!/usr/bin/env python3
"""Soderman Building (00000465), 55 Chisholm, Miami.
Evidence: 1917-21 two-story reinforced-concrete two-part commercial block, 25x75 ft, plaster facade, storefront display windows flanking entry plus stair entry, two pairs 1/1 windows above, concrete copings at parapet and between stories, flat roof behind parapet. Photos viewed.
MATCH: Rejected nearest 551m2 square (merged/other); chosen 178.9m2 outline is 8.6x21.4m, matching documented 25x75ft (7.6x22.9m), dist 16.8m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.6m at 36.4deg, v depth 21.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000465"; NAME="Soderman Building"; GERS="270cffdc-1dc1-4d4e-b0a9-5afca985e6bd"
ANG=36.4; EAVE=6.8; TOTAL=7.4; W=8.6; D=21.0
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.25, 0.3, 0.32, 1]; TEXTURE="concrete"
ANCHOR=(-110.87213977,33.39886215)
FOOTPRINTS=[{'gersId':'270cffdc-1dc1-4d4e-b0a9-5afca985e6bd','version':2,'outline':[[-110.8721694, 33.398961], [-110.8722438, 33.3989155], [-110.8721102, 33.3987633], [-110.8720357, 33.3988088], [-110.8721694, 33.398961]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009b649a9fd1b75bc092b06f2711b34040e2c8a8d7d2b75bc00a2fc1a90fb3404083e04ca7d0b75bc02a2c02ad0ab34040721cd36ecfb75bc0b2adb02a0cb340409b649a9fd1b75bc092b06f2711b34040",-110.87213977,33.39886215)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing/roof (flat)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.15,EAVE+0.25,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bays (2 floor(s), 4 front bays, 6 side bays, rect)
    s.win(F,0.125,1.1,0.90,3.20,'rect')
    s.win(F,0.375,1.4,0.15,2.6,'door')
    s.win(F,0.625,1.4,0.15,2.6,'door')
    s.win(F,0.875,1.1,0.90,3.20,'rect')
    s.win(Lf,0.083,1.0,0.90,3.20,'rect'); s.win(Rt,0.083,1.0,0.90,3.20,'rect')
    s.win(Lf,0.250,1.0,0.90,3.20,'rect'); s.win(Rt,0.250,1.0,0.90,3.20,'rect')
    s.win(Lf,0.417,1.0,0.90,3.20,'rect'); s.win(Rt,0.417,1.0,0.90,3.20,'rect')
    s.win(Lf,0.583,1.0,0.90,3.20,'rect'); s.win(Rt,0.583,1.0,0.90,3.20,'rect')
    s.win(Lf,0.750,1.0,0.90,3.20,'rect'); s.win(Rt,0.750,1.0,0.90,3.20,'rect')
    s.win(Lf,0.917,1.0,0.90,3.20,'rect'); s.win(Rt,0.917,1.0,0.90,3.20,'rect')
    s.win(F,0.125,1.1,4.30,6.30,'rect')
    s.win(F,0.375,1.1,4.30,6.30,'rect')
    s.win(F,0.625,1.1,4.30,6.30,'rect')
    s.win(F,0.875,1.1,4.30,6.30,'rect')
    s.win(Lf,0.083,1.0,4.30,6.30,'rect'); s.win(Rt,0.083,1.0,4.30,6.30,'rect')
    s.win(Lf,0.250,1.0,4.30,6.30,'rect'); s.win(Rt,0.250,1.0,4.30,6.30,'rect')
    s.win(Lf,0.417,1.0,4.30,6.30,'rect'); s.win(Rt,0.417,1.0,4.30,6.30,'rect')
    s.win(Lf,0.583,1.0,4.30,6.30,'rect'); s.win(Rt,0.583,1.0,4.30,6.30,'rect')
    s.win(Lf,0.750,1.0,4.30,6.30,'rect'); s.win(Rt,0.750,1.0,4.30,6.30,'rect')
    s.win(Lf,0.917,1.0,4.30,6.30,'rect'); s.win(Rt,0.917,1.0,4.30,6.30,'rect')
    s.win(Bk,0.5,1.1,0.15,2.4,'door')
    # Stage 3: documented features/materials refinement
    s.box(-W2+0.3,W2-0.3,D2,D2+1.1,2.9,3.05,mat='accent')
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.25,mat='trim',off=0.07)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
