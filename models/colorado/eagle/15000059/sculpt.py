#!/usr/bin/env python3
"""Notch Mountain Shelter (15000059), Notch Mtn. Summit, White River NF, Minturn.
Evidence (text-only (Photos PDF not digitized)): 1933 one-story WPA Rustic stone shelter, rectangular 26x20ft at stone foundation, random ashlar local granite walls ~18in, single-pitch shed roof log frame/membrane (orig metal), parapet squared turrets NW/SW corners, only windows west side three fixed sashes 28x61in, entry door north side, awnings north+west log/cedar shingle, massive stone fireplace/chimney centered east wall tapering above roofline. Photos PDF not digitized (placeholder page viewed).
MATCH: score62.7 name-sim1.00 dist2.3m sole candidate; footprint 7.1x7.0m vs text 7.9x6.1m close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=7.1m at 90deg, v=7.0m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000059"; NAME='Notch Mountain Shelter'; GERS="43f4ad87-68e6-4fdb-80d2-4f5364e01fc7"
ANG=90; EAVE=3.0; TOTAL=3.9; W=7.1; D=7.0
WALL=[0.45, 0.42, 0.38, 1]; ROOF=[0.25, 0.22, 0.2, 1]; ACCENT=[0.35, 0.25, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-106.4592605,39.469507)
FOOTPRINTS=[
 {'gersId': '43f4ad87-68e6-4fdb-80d2-4f5364e01fc7', 'version': 1, 'outline': [[-106.45922, 39.469539], [-106.459301, 39.469539], [-106.459301, 39.469475], [-106.45922, 39.469475], [-106.45922, 39.469539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d36a48dc639d5ac028999cda19bc434049810530659d5ac028999cda19bc434049810530659d5ac012a5bdc117bc4340d36a48dc639d5ac012a5bdc117bc4340d36a48dc639d5ac028999cda19bc4340",-106.4592605,39.469507)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2,W2,-D2,D2,3.9,3.0,over=0.35)
    #STAGE2
    for t in (0.32,0.5,0.68): s.win(F,t,0.7,0.9,2.45)
    s.win(Rt,0.5,1.0,0.1,2.2,'door')
    #STAGE3
    for u in (-W2+0.45,W2-0.45): s.box(u-0.45,u+0.45,D2-0.45,D2+0.05,0,3.55,mat='wall')
    s.chimney(0,-D2+0.4,2.5,4.7,1.3,mat='wall')
    s.box(-W2,W2,D2,D2+1.0,2.65,2.8,mat='roof')
    s.box(W2,W2+0.9,-0.9,0.9,2.45,2.6,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0/total 3.9m inferred one-story shed section from text proportions; no Overture height.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
