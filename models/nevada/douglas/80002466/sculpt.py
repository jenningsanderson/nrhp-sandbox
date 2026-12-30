#!/usr/bin/env python3
"""Home Ranch (W of Minden, Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Home/Dangberg Ranch main house 1.5-story wood frame shiplap white, gable ends E/W, 1-story wings N/S (S brick masonry living room 1915-16), colonnaded screen porch E 12 Doric columns flat roof balustrade, 7-bay facade 1/1 sash, medium gable wood-shingle roof boxed cornice, 4 tall chimneys. Outbuildings not modelled.
MATCH: score 39.0 polygon-overlap 1.00 dist 31.0m margin 9.0. Chosen GERS cd31818b-67bf-4045-8fde-6a771a623c97 v2, 489.9 m2,
dist 31.0 m, score 39.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint'].
Anchor = footprint ring vertex-mean (-119.78967585000001, 38.9486928), never NRHP point.
Frame u at 179 deg (footprint long axis), front -v. Heights eave 5.6 /
total 8.0 m from text/photos/Overture height 5.042134761810303.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="80002466"; NAME="Home Ranch"; GERS="cd31818b-67bf-4045-8fde-6a771a623c97"
ANG=179; EAVE=5.6; TOTAL=8.0
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.6, 0.34, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-119.78967585000001, 38.9486928)
FOOTPRINTS=[
 {'gersId': 'cd31818b-67bf-4045-8fde-6a771a623c97', 'version': 2, 'outline': [[-119.7895421, 38.9487876], [-119.7898042, 38.948792], [-119.7898096, 38.948598], [-119.7895475, 38.9485936], [-119.7895421, 38.9487876]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002c9496db87f25dc0d86c40df71794340954fea268cf25dc06c5a2904727943404784903d8cf25dc08786c5a86b794340dec83cf287f25dc0f398dc836b7943402c9496db87f25dc0d86c40df71794340",-119.78967585000001,38.9486928)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: colonnaded east screen porch (front -v) as facade identity.
    s.box(-9.75,9.75,-5.75,5.75,0,0.35,mat='trim')
    s.walls(-9.50,9.50,-5.50,5.50,0.35,5.60)  # 1.5-story main block, gable ends E/W
    s.roof_gable(-9.50,9.50,-5.50,5.50,5.60,8.00,axis='u',over=0.45)
    s.band(-9.50,9.50,-5.50,5.50,5.15,5.60,mat='trim',off=0.10)  # boxed cornice
    s.walls(-8.55,-0.95,5.50,10.60,0.35,3.25)  # N wing 1-story, separated
    s.roof_gable(-8.55,-0.95,5.50,10.60,3.25,4.55,axis='u',over=0.4)
    s.walls(0.95,8.55,-10.60,-5.50,0.35,3.25,mat='accent')  # S brick masonry wing (offset so porch reads)
    s.roof_gable(0.95,8.55,-10.60,-5.50,3.25,4.55,axis='u',over=0.4)
    for t in [0.071,0.214,0.357,0.5,0.643,0.786,0.929]: s.win(((9.50,-5.50),(-9.50,-5.50)),t,1.1,0.95,2.95,'rect')  # 7-bay 1/1
    for t in [0.25,0.5,0.75]: s.dormer(-9.50+19.0*t,-4.85,'S',5.75,w=1.05,h=1.15,depth=1.25)  # 1.5-story dormers
    for t in [0.3,0.7]:
        s.win(((-9.50,5.50),(9.50,5.50)),t,1.1,1.0,2.85,'rect')
        s.win(((-8.55,10.60),(-0.95,10.60)),t,1.1,0.95,2.60,'rect')
    s.win(((9.50,-5.50),(-9.50,-5.50)),0.5,1.5,0.35,2.85,'door')
    # east colonnaded screen porch: 12 Doric columns, flat roof, balustrade
    s.box(-9.50,0.60,-8.10,-5.50,0.30,0.55,mat='trim')
    s.box(-9.70,0.80,-8.30,-5.50,3.55,3.85,mat='trim')  # flat roof
    for i in range(12):
        u=-9.25+9.60*i/11; s.column(u,-7.90,0.55,3.55,0.16); s.box(u-0.24,u+0.24,-8.14,-7.66,3.30,3.58,mat='trim')
    s.seg((-9.50,-7.90),(0.60,-7.90),0.55,1.45,'accent',off=0.02)  # screen kneewall
    s.rail(((-9.50,-8.15),(0.60,-8.15)),3.85,4.70,n=20)  # roof balustrade
    for u,v in [(-7.7,0.0),(7.7,0.0),(-3.4,0.0),(3.9,0.0)]: s.chimney(u,v,5.60,9.00,0.8,mat='accent')  # 4 tall chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/total 8.0 m from Section 7/photos; Overture height 5.042134761810303. Match: score 39.0 polygon-overlap 1.00 dist 31.0m margin 9.0",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
