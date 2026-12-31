#!/usr/bin/env python3
"""Old Grafton County Courthouse (82001677), 1 Court St., Plymouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1774 one-story hip-roofed frame courthouse, square 34ft plan, brick/stone foundation, clapboard, wide corner boards, deep soffit/cyma crown, three-bay north front and east, central north doorway with gable porch on diagonal braces, 12/12 windows, square open cupola low hip on four columns, west-wall chimney flanked by windows, 8x12ft rear addition. Photo 1 viewed.
MATCH: REJECTED top 9824b6f6 Plymouth Town Hall 443m2 and 53dddbd4 674m2 - far larger than 34ft square. Reassigned 36f20b7a v1 score26.6 dist13.4m area103.2, 9.7x10.6m exact size convergence. Identity: confident by size: 34x34ft square =103m2 candidate; top candidates rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 175.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="82001677"; NAME='Old Grafton County Courthouse'; GERS="36f20b7a-2baf-4ce3-ad72-ab76fad26d2e"
ANG=175.0; EAVE=3.7; TOTAL=7.4
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.6887115, 43.7582988)
FOOTPRINTS=[
 {'gersId': '36f20b7a-2baf-4ce3-ad72-ab76fad26d2e', 'version': 1, 'outline': [[-71.6886454, 43.7583427], [-71.6887661, 43.7583503], [-71.6887776, 43.7582549], [-71.6886569, 43.7582473], [-71.6886454, 43.7583427]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009de227c412ec51c086d4a35f11e14540fb8568be14ec51c0b5b4649f11e14540e98da4ee14ec51c010c41e7f0ee145408bea63f412ec51c0e1e35d3f0ee145409de227c412ec51c086d4a35f11e14540",-71.6887115,43.7582988)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.85,4.85,-5.3,5.3,0,3.7); s.roof_hip(-4.85,4.85,-5.3,5.3,3.7,5.7,3.2,over=.55)
    s.walls(-1.85,1.85,5.3,7.7,0,2.7); s.roof_shed_v(-1.85,1.85,5.3,7.7,3.1,2.6)
    s.box(-1.15,1.15,-1.15,1.15,5.35,5.75,mat='trim')
    for u in (-.95,.95):
     for v in (-.95,.95): s.column(u,v,5.7,7.0,.13)
    s.pyramid(0,0,1.45,1.45,7.0,7.75)
    s.chimney(-4.4,0,3.4,6.0,.8,mat='accent')

    F=((-4.85,-5.3),(4.85,-5.3))
    for u in (-3.1,3.1): s.win(F,(u+4.85)/9.7,1.15,1.15,2.95)
    s.win(F,.5,1.15,.25,2.75,'door')
    for t in (.22,.5,.78): s.win(((4.85,-5.3),(4.85,5.3)),t,1.1,1.15,2.95)
    for t in (.25,.75): s.win(((-4.85,5.3),(-4.85,-5.3)),t,1.1,1.15,2.95)
    for u in (-.9,.9): s.win(((-1.85,7.7),(1.85,7.7)),(u+1.85)/3.7,.85,1.0,2.3)

    s.band(-4.85,4.85,-5.3,5.3,0,.55,mat='accent',off=.06); s.band(-4.85,4.85,-5.3,5.3,3.35,3.7,mat='trim',off=.14)
    s.roof_gable(-1.25,1.25,-6.7,-5.15,3.05,3.75,axis='v',over=.15)
    for u in (-1.05,1.05): s.column(u,-6.45,.25,3.05,.09)
    for u in (-3.1,3.1): s.box(u-.85,u-.62,-5.42,-5.28,1.1,3.0,mat='accent'); s.box(u+.62,u+.85,-5.42,-5.28,1.1,3.0,mat='accent')
    s.steps(F,.5,w=1.7,top=.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.4m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
