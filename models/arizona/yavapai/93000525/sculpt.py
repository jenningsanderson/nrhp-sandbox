#!/usr/bin/env python3
"""Copper Creek Guard Station (93000525), NE of Black Canyon City, Tonto NF, Black Canyon City.
Evidence: 1935 Copper Creek Guard Station cabin: 2-room angular-stone walls, centrally located front door flanked by two windows, rear two windows, sides one window each, raftered side-gabled wood-shingle roof, decorative gable trusses, small gabled dormer over front door. Photo p.1 viewed: stone cabin, entry dormer, gable-end chimney.
MATCH: sole candidate 22.3m, 52m2 (8.9x5.9m), size fits 2-room stone cabin; assumptive nearest, no competing footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 69deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000525"; NAME='Copper Creek Guard Station'; GERS="0d4fe726-b889-46b0-880c-e755b6a0af85"
ANG=69; EAVE=2.9; TOTAL=4.7
WALL=[0.5, 0.44, 0.38, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-111.978556475,34.2138157)
FOOTPRINTS=[{'gersId': '0d4fe726-b889-46b0-880c-e755b6a0af85', 'version': 1, 'outline': [[-111.9785096, 34.213844], [-111.9785695, 34.2138625], [-111.9786034, 34.2137874], [-111.9785434, 34.2137689], [-111.9785096, 34.213844]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009cb4bae69ffe5bc011397d3d5f1b41403dd7f7e1a0fe5bc09fabadd85f1b414048b02770a1fe5bc000a6b1625d1b4140de2d7f74a0fe5bc0713381c75c1b41409cb4bae69ffe5bc011397d3d5f1b4140",-111.978556475,34.2138157)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.4,4.4,-2.9,2.9,0,EAVE); s.roof_gable(-4.4,4.4,-2.9,2.9,EAVE,TOTAL,axis='u',over=0.5)
    F=((-4.4,2.9),(4.4,2.9)); Bk=((4.4,-2.9),(-4.4,-2.9)); L=((-4.4,2.9),(-4.4,-2.9)); R=((4.4,-2.9),(4.4,2.9))
    s.win(F,0.5,1.0,0.1,2.35,'door')
    for t in (0.18,0.82): s.win(F,t,0.85,0.95,2.35)
    for t in (0.3,0.7): s.win(Bk,t,0.85,0.95,2.35)
    s.win(L,0.5,0.8,0.95,2.3); s.win(R,0.5,0.8,0.95,2.3)
    s.dormer(0,2.9,'N',3.05,w=1.25,h=1.05,depth=1.35)
    s.chimney(-4.15,0,4.2,5.9,0.7)
    for u in (-4.45,4.45): s.box(u-0.09,u+0.09,-1.7,1.7,3.55,3.75,mat='trim')
    s.band(-4.4,4.4,-2.9,2.9,2.65,2.9,mat='trim',off=0.3)
    s.steps(F,0.5,w=1.5,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.7m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
