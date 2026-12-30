#!/usr/bin/env python3
"""Minden Wool Warehouse (1615 Railroad Ave., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1915 Minden Wool Warehouse brick 7x2 bay rectangular, gable ends corbelled raking course panelled corner pilasters above roof, triple rectangular louver ventilators gable ends, belt course soldier/header, multi-light fixed + 1/1 sash brick lug sills, central entry shed porch c.1970 (Photo 1).
MATCH: score 34.5 at 5.5m margin 32.1. Chosen GERS 5e432b0f-a3c3-4e05-a6e4-1319f2428b79 v2, 682.3 m2,
dist 5.5 m, score 34.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.5m'].
Anchor = footprint ring vertex-mean (-119.7654362, 38.955096125), never NRHP point.
Frame u at -26 deg (footprint long axis), front -v. Heights eave 6.4 /
total 8.6 m from text/photos/Overture height 8.182361602783203.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="86002261"; NAME="Minden Wool Warehouse"; GERS="5e432b0f-a3c3-4e05-a6e4-1319f2428b79"
ANG=-26; EAVE=6.4; TOTAL=7.9
WALL=[0.66, 0.36, 0.27, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.88, 0.8, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-119.7654362, 38.955096125)
FOOTPRINTS=[
 {'gersId': '5e432b0f-a3c3-4e05-a6e4-1319f2428b79', 'version': 2, 'outline': [[-119.7656847, 38.9551036], [-119.7652752, 38.9549487], [-119.7651877, 38.9550887], [-119.7655972, 38.9552435], [-119.7656847, 38.9551036]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000b6366fa00f15dc05c25b3d5407a4340271cd544faf05dc0caed4dc23b7a43404bb3d4d5f8f05dc0bba3b558407a434030fa658bfff05dc0b91b446b457a43400b6366fa00f15dc05c25b3d5407a4340",-119.7654362,38.955096125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: lower pitch, gable identity, central porch only.
    s.box(-18.37,18.37,-8.24,8.25,0,0.35,mat='trim')
    s.walls(-18.12,18.12,-7.99,8.00,0.35,6.40)  # 7x2 bay warehouse
    s.roof_gable(-18.12,18.12,-7.99,8.00,6.40,7.90,axis='u',over=0.4)  # lowered pitch
    for cx in [-18.12,18.12]:
        for cy in [-7.99,8.00]:
            s.box(cx-0.42,cx+0.42,cy-0.42,cy+0.42,0.35,8.35,mat='trim')  # panelled corner pilasters above roof
    for t in [0.071,0.214,0.357,0.643,0.786,0.929]:
        s.win(((18.12,-7.99),(-18.12,-7.99)),t,1.55,1.05,3.25,'rect')  # multi-light
        s.win(((18.12,-7.99),(-18.12,-7.99)),t,1.25,4.05,5.85,'rect')  # 1/1 sash
    s.band(-18.12,18.12,-7.99,8.00,3.55,3.85,mat='trim',off=0.09)  # belt course
    s.band(-18.12,18.12,-7.99,8.00,0.95,1.12,mat='trim',off=0.07)  # lug-sill course
    for t in [0.25,0.75]:
        s.win(((-18.12,-7.99),(-18.12,8.00)),t,1.3,1.05,3.25,'rect')
        s.win(((18.12,8.00),(18.12,-7.99)),t,1.3,1.05,3.25,'rect')
    for u in [-18.12,18.12]:  # triple louver ventilators, readable scale
        for dv in [-1.55,0,1.55]: s.win(((u,-2.6),(u,2.6)),0.5+dv/5.2,0.78,6.55,7.55,'rect',mat='accent')
    s.win(((18.12,-7.99),(-18.12,-7.99)),0.5,1.8,0.35,3.10,'door')  # central entry
    s.box(-2.10,2.10,-10.15,-7.99,0.30,0.55,mat='trim')  # central shed porch only
    s.roof_shed_v(-2.10,2.10,-10.15,-7.99,3.35,3.95,over=0.25)
    for u in [-1.85,1.85]: s.column(u,-9.90,0.55,3.35,0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/total 8.6 m from Section 7/photos; Overture height 8.182361602783203. Match: score 34.5 at 5.5m margin 32.1",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
