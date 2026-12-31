#!/usr/bin/env python3
"""UVX Smelter Operations Complex (86002164), 361 S. Willard, Cottonwood.
Evidence: 1920 UVX Smelter Operations Offices (form A of 4-building complex): 2-story Panel Brick Commercial, flat roof, parapet with corbelled cornice and engaged columns, 1/1 wood double-hung windows, central double wood doors with plate glass, open verandah porch partially enclosed. Photo p.1 viewed: wraparound ground-floor colonnade/verandah with setback upper brick block.
MATCH: nearest 33.8, 6.2m, 309m2, margin 2.4 over small 56m2 neighbour; size/height (6.3m) fit 2-story office A among the four forms; assumptive complex match. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002164"; NAME='UVX Smelter Operations Complex'; GERS="e4b9ffd5-d9a6-4178-b5e6-89c97152f668"
ANG=0; EAVE=6.8; TOTAL=7.4
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-112.026558425,34.73248195)
FOOTPRINTS=[{'gersId': 'e4b9ffd5-d9a6-4178-b5e6-89c97152f668', 'version': 3, 'outline': [[-112.0264372, 34.7325456], [-112.0266813, 34.7325434], [-112.0266796, 34.7324183], [-112.0264356, 34.7324205], [-112.0264372, 34.7325456]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007659a725b1015cc0136ae10dc45d41408cba7b25b5015cc048f36cfbc35d41401a5e5a1eb5015cc0f7be02e2bf5d4140cf5cf11eb1015cc0c23577f4bf5d41407659a725b1015cc0136ae10dc45d4140",-112.026558425,34.73248195)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.2,8.2,-5.6,5.6,0,3.3)
    s.walls(-9.2,7.2,-5.0,5.0,3.3,EAVE)
    s.box(-9.2,7.2,-5.0,5.0,EAVE,EAVE+0.18,mat='roof')
    E=((8.2,-5.6),(8.2,5.6)); N=((-10.2,5.6),(8.2,5.6)); Sth=((8.2,-5.6),(-10.2,-5.6))
    EU=((7.2,-5.0),(7.2,5.0)); NU=((-9.2,5.0),(7.2,5.0)); SU=((7.2,-5.0),(-9.2,-5.0))
    s.win(E,0.5,1.7,0.15,2.7,'door')
    for t in (0.18,0.82): s.win(E,t,1.1,0.9,2.7)
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(N,t,1.0,0.9,2.7); s.win(Sth,t,1.0,0.9,2.7)
    for t in (0.2,0.5,0.8): s.win(EU,t,1.0,4.1,6.1)
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(NU,t,1.0,4.1,6.1); s.win(SU,t,1.0,4.1,6.1)
    # wraparound verandah: columns at footprint edge, flat porch roof, closed railing east
    s.box(8.2,11.2,-6.9,6.9,3.05,3.3,mat='roof'); s.box(-11.2,11.2,5.6,6.9,3.05,3.3,mat='roof'); s.box(-11.2,11.2,-6.9,-5.6,3.05,3.3,mat='roof')
    for v in (-6.6,-3.3,0,3.3,6.6): s.column(11.0,v,0,3.05,0.14,mat='wall')
    for u in (-10,-6,-2,2,6,10): s.column(u,6.7,0,3.05,0.14,mat='wall'); s.column(u,-6.7,0,3.05,0.14,mat='wall')
    s.rail(((11.05,-6.6),(11.05,6.6)),0.15,0.95,n=14)
    s.walls(-9.2,7.2,-5.0,5.0,EAVE,TOTAL,mat='wall')
    s.band(-9.2,7.2,-5.0,5.0,6.45,6.8,mat='trim',off=0.12)
    for u in (-9.2,-4,1,7.2): s.box(u-0.22,u+0.22,5.0,5.28,3.3,EAVE,mat='wall'); s.box(u-0.22,u+0.22,-5.28,-5.0,3.3,EAVE,mat='wall')
    s.steps(((11.2,-6.9),(11.2,6.9)),0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.4m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
