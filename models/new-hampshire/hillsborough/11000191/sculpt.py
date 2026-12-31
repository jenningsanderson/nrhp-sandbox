#!/usr/bin/env python3
"""Pelham Library and Memorial Building (11000191), 5 Main St, Pelham.
Evidence: NPS Text (photos embedded, viewed): 1896 Classical Revival 1.5-story brick/granite, slate steeply-pitched hipped roof, footprint approx 35x53ft, 3x2 bays, symmetrical, pedimented gable dormer center facade + dormer each side, recessed arched entry leaded sidelights elliptical fanlight, dentillated cornice, brick quoins, rusticated granite raised foundation, white trim, brick chimney at west dormer ridge, east side entrance with bracketed hood.
MATCH: confident point-in-footprint: score90 dist0 area206 (18x11.8m vs 53x35ft), next 20.8m neighbour rejected. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -21deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000191"; NAME='Pelham Library and Memorial Building'; GERS="0964f8e2-dab1-4664-b3dc-233e35b2658a"
ANG=-21; EAVE=5.5; TOTAL=9.0
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-71.32193434999999, 42.733869150000004)
FOOTPRINTS=[{'gersId': '0964f8e2-dab1-4664-b3dc-233e35b2658a', 'version': 2, 'outline': [[-71.3220624, 42.7338483], [-71.3218571, 42.7337913], [-71.3218063, 42.73389], [-71.3220116, 42.733947], [-71.3220624, 42.7338483]]}]
UVPTS=[(-8.95, -5.9), (8.98, -5.77), (8.95, 5.9), (-8.98, 5.77)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005cd19cab9cd451c0d35cb8bdee5d4540119f854e99d451c06fcb91dfec5d45406589737998d451c0446e861bf05d4540b0bb8ad69bd451c0a8ffacf9f15d45405cd19cab9cd451c0d35cb8bdee5d4540",-71.32193434999999,42.733869150000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-9,9,-5.9,5.9,0,5.5); s.roof_hip(-9,9,-5.9,5.9,5.5,9.0,4.2,over=0.4)


    for seg in [((-9,-5.9),(9,-5.9)),((9,5.9),(-9,5.9))]:
        for t in (0.18,0.82): s.win(seg,t,1.15,1.5,4.6)
    s.win(((-9,-5.9),(9,-5.9)),0.5,1.7,0.9,3.9,'arch')
    s.win(((9,5.9),(-9,5.9)),0.5,1.15,1.5,4.6)
    for seg in [((9,-5.9),(9,5.9)),((-9,5.9),(-9,-5.9))]:
        for t in (0.28,0.72): s.win(seg,t,1.1,1.5,4.6)
    s.win(((9,-5.9),(9,5.9)),0.5,1.15,0.4,2.9,'door')


    s.dormer(0,-4.6,'S',5.9,w=2.6,h=2.0,depth=2.2); s.dormer(0,4.6,'N',5.9,w=2.6,h=2.0,depth=2.2)
    s.dormer(7.4,0,'E',5.9,w=2.2,h=1.8,depth=2.0); s.dormer(-7.4,0,'W',5.9,w=2.2,h=1.8,depth=2.0)
    s.band(-9,9,-5.9,5.9,0,1.1,mat='accent',off=0.09); s.band(-9,9,-5.9,5.9,5.1,5.5,mat='trim',off=0.12)
    s.chimney(-7.4,0,7.6,9.6,w=0.9,mat='wall')
    s.steps(((-9,-5.9),(9,-5.9)),0.5,w=3.0,top=0.9,n=5)
    s.box(9,9.9,-1.4,1.4,3.1,3.35,mat='trim'); s.brackets(((9.9,-1.4),(9.9,1.4)),3.1,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 9.0m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
