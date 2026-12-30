#!/usr/bin/env python3
"""Buckland Station (97001546), Stagecoach, Nevada.
Evidence: ca.1870 Buckland Station, 2-story rectangular wood clapboard Greek Revival main block side-gable cedar-shingle roof, 1.5-story ell + later ell east to adobe spring house (hip roof) + back porch shed, tall narrow 6/6 windows, ornate panel doors, rubble stone foundation, former full front porch removed 1950s, 2 chimneys. Photo 1: 6-bay front, weathered siding.
Match: cand0 score 62.1, name exact, 2.9 m, 348.5 m2 complex outline 29.9x19.3 m; u=-14deg ESE along front, main block west, ells east (+u) rear north (+v). Complex modelled main+ell only.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -14 deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97001546"; NAME='Buckland Station'; GERS="5e2b543f-ce39-4f48-a018-a90d9b4bcf55"
ANG=-14; EAVE=6.8; TOTAL=9.2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.4, 0.32, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-119.25145303,39.2944066)
FOOTPRINTS=[
 {'gersId': '5e2b543f-ce39-4f48-a018-a90d9b4bcf55', 'version': 1, 'outline': [[-119.2514608, 39.2943416], [-119.2512909, 39.2943712], [-119.2513222, 39.2944791], [-119.2513964, 39.2944662], [-119.2513841, 39.2944239], [-119.2514828, 39.2944068], [-119.2515045, 39.2944814], [-119.2516375, 39.2944582], [-119.2515935, 39.294307], [-119.2514576, 39.2943306], [-119.2514608, 39.2943416]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000770e0aef17d05dc019ed4cfcaca5434013526d2615d05dc030719af4ada543409070b5a915d05dc081edbb7db1a543404215ede016d05dc082638511b1a54340000f56ad16d05dc094d4aeaeafa543406b60504b18d05dc029dc3c1fafa54340ff9254a618d05dc0e1230791b1a543409f3c2cd41ad05dc0ff8469ceb0a54340b7989f1b1ad05dc0f0fd0ddaaba5434029159ee117d05dc0259b06a0aca54340770e0aef17d05dc019ed4cfcaca54340",-119.25145303,39.2944066)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-15,2,-4.5,4.5,0,6.8); s.roof_gable(-15,2,-4.5,4.5,6.8,9.2,axis='u',over=0.4)
    s.walls(2,10,-3.5,3.5,0,4.6); s.roof_gable(2,10,-3.5,3.5,4.6,6.6,axis='u',over=0.35)
    s.walls(10,14.5,-3,3,0,3.8); s.roof_hip(10,14.5,-3,3,3.8,5.6,inset=2,over=0.3)
def openings(s):
    for u in (-13,-10,-7,-4,-1):
     s.win(((-15,-4.5),(2,-4.5)),(u+15)/17,1.05,4.1,6.1); s.win(((-15,-4.5),(2,-4.5)),(u+15)/17,1.05,1.1,3.2)
    s.win(((-15,-4.5),(2,-4.5)),( -5.5+15)/17,1.4,0.1,2.9,'door')
    for u in (4,7): s.win(((2,-3.5),(10,-3.5)),(u-2)/8,1.0,1.2,3.1)
    for v in (-2.5,0,2.5): s.win(((-15,4.5),(-15,-4.5)),(4.5-v)/9,0.95,4.1,6.1)
def refine(s):
    for u in (-11,-2): s.chimney(u,0,8.2,10.0,w=0.65)
    s.band(-15,2,-4.5,4.5,3.55,3.8,mat='trim',off=0.06)
    s.box(10,14.5,-4.6,-3,2.9,3.15,mat='roof')
    for u in (10.6,14.0): s.column(u,-4.4,0,2.9,0.1)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8/ridge 9.2 m: 2-story station, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
