#!/usr/bin/env python3
"""Currier Gallery of Art (79000199), 192 Orange St., Manchester.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). 1927-29 Renaissance Revival limestone museum on granite base, barrel-tile roof, south entrance loggia screened by Tuscan columns/antae with flat denticulated entablature continuing as band above first-story casements, high blank attic wall, shallow rustication, eaves cornice; photo1 south facade viewed. Footprint includes later north wings, modelled lower than original south block.
MATCH: confident: score108.6 dist0 area3108 point-in-footprint, whole-block museum; identity_held=false (later wings in footprint noted). GERS 0a99beeb-d362-4c7b-9116-66ec6df74d4a v2 score108.6 dist0.0m area3108.2m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at 7.0deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 9.0m total 11.0m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="79000199"; NAME='Currier Gallery of Art'; GERS="0a99beeb-d362-4c7b-9116-66ec6df74d4a"
ANG=7.0; EAVE=9.0; TOTAL=11.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.55, 0.32, 0.22, 1]; ACCENT=[0.45, 0.4, 0.33, 1]; TEXTURE="ashlar"
ANCHOR=(-71.45562910000001, 42.99774459117647)
FOOTPRINTS=[{'gersId': '0a99beeb-d362-4c7b-9116-66ec6df74d4a', 'version': 2, 'outline': [[-71.4554509, 42.9978588], [-71.4554556, 42.9978844], [-71.4553448, 42.9978952], [-71.4553776, 42.998075], [-71.4555429, 42.9980589], [-71.455534, 42.99801], [-71.4555453, 42.9980089], [-71.4555468, 42.9980174], [-71.4558247, 42.9979903], [-71.455823, 42.9979811], [-71.4558397, 42.9979795], [-71.455848, 42.9980247], [-71.456006, 42.9980093], [-71.4559739, 42.9978335], [-71.4559666, 42.9978342], [-71.4559501, 42.997744], [-71.4558952, 42.9977494], [-71.4558689, 42.9976058], [-71.4559312, 42.9975998], [-71.4558963, 42.9974091], [-71.4557436, 42.997424], [-71.4557456, 42.9974353], [-71.4557228, 42.9974375], [-71.4557198, 42.9974211], [-71.4554462, 42.9974478], [-71.4554494, 42.9974652], [-71.4554242, 42.9974677], [-71.4554223, 42.9974569], [-71.4552705, 42.9974717], [-71.4553056, 42.9976636], [-71.4553196, 42.9976622], [-71.4553394, 42.9977709], [-71.4554206, 42.9977629], [-71.4554383, 42.99786], [-71.4554509, 42.9978588]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000023000000c31b881b26dd51c04e0350d6b97f4540ecb13e2f26dd51c023980fadba7f4540d619845e24dd51c0ee6aa807bb7f45402fd516e824dd51c044faedebc07f4540335b689d27dd51c0a97ddf64c07f4540d40d147827dd51c05d8aabcabe7f45402d5679a727dd51c0f84e71c1be7f454009f3c3ad27dd51c063ebbe08bf7f454060cd5c3b2cdd51c0d41c6a25be7f4540ef703b342cdd51c057433dd8bd7f4540fbed467a2cdd51c00a4ad1cabd7f45409cfc169d2cdd51c0d48cfb45bf7f4540e831ca332fdd51c04b4dccc4be7f4540181527ad2edd51c036ad1402b97f45405fc4888e2edd51c048eaf307b97f4540e80654492edd51c0dee34c13b67f4540d1990f632ddd51c0434d9940b67f4540dd30c0f42cdd51c064a6fe8bb17f4540774e0efa2ddd51c082bfa959b17f454084b7ac672ddd51c0cc9df419ab7f4540205734e72add51c06d1ff296ab7f4540f0d297ef2add51c01fb0bcf5ab7f4540a982f68f2add51c0e9263108ac7f4540f04861832add51c0906b9e7eab7f45409985d10726dd51c0cc3b985eac7f4540e77e3d1526dd51c0f5728ef0ac7f4540a5338bab25dd51c07e288705ad7f45409f1793a325dd51c0b455eeaaac7f45405915e12623dd51c0bf171527ad7f4540e26b19ba23dd51c06f34db70b37f454094ced1f423dd51c04bba1c65b37f454023e5dd4724dd51c04333f4f4b67f45402ebb719c25dd51c0c054d8b1b67f454022f6aee625dd51c048fe60e0b97f4540c31b881b26dd51c04e0350d6b97f4540",-71.45562910000001,42.99774459117647)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-25,25,-33,-2,0,9.0,sides='NEW')  # 1927-29 south limestone block; south wall below with loggia recess
    s.seg((-25,-33),(-7,-33),0,9.0); s.seg((7,-33),(25,-33),0,9.0); s.seg((-7,-33),(7,-33),6.3,9.0)
    s.seg((7,-30.5),(-7,-30.5),0,6.3); s.seg((-7,-33),(-7,-30.5),0,6.3); s.seg((7,-30.5),(7,-33),0,6.3)  # recessed loggia (stage5)
    for i in range(8):  # low barrel-tile roof, crown 11.0 over south block only
     _v0=-33.4+i*31.8/8; _v1=-33.4+(i+1)*31.8/8; _h=lambda v: 9.0+2.0*(1-((v+17.5)/15.9)**2)
     s.B.roof_quad('roof',(s.T(-25.4,_v0),_h(_v0)),(s.T(25.4,_v0),_h(_v0)),(s.T(25.4,_v1),_h(_v1)),(s.T(-25.4,_v1),_h(_v1)))
    s.walls(11,25,-2,33,0,6.5); s.box(10.8,25.2,-2.2,33.2,6.5,6.85,mat='roof')  # later north wings: flat, lower, plain (stage5)
    s.walls(-26,-13,3,32,0,6.5); s.box(-26.2,-12.8,2.8,32.2,6.5,6.85,mat='roof')
    s.walls(-13,11,3,28,0,7.0); s.box(-13.2,11.2,2.8,28.2,7.0,7.35,mat='roof')

    F=((-25,-33),(25,-33))
    for u in (-20,-15,-10,10,15,20): s.win(F,(u+25)/50,1.6,1.2,4.6)
    LB=((7,-30.5),(-7,-30.5))
    for u in (-4,-1.5,1,3.5): s.win(LB,(7-u)/14,1.4,0.6,4.8,'arch')  # loggia doors on recessed back wall
    for v in (-26,-18,-10): s.win(((-25,-33),(-25,-2)),(v+33)/31,1.6,1.2,4.6); s.win(((25,-33),(25,-2)),(v+33)/31,1.6,1.2,4.6)
    for u in (-18,-6,6,18): s.win(((-25,-2),(25,-2)),(u+25)/50,1.5,1.2,4.4)

    for u in (-5.5,-2.8,0,2.8,5.5): s.column(u,-33.1,0,5.6,0.32)  # Tuscan columns screening recess
    s.box(-7.4,-6.6,-33.4,-32.6,0,5.6,mat='wall'); s.box(6.6,7.4,-33.4,-32.6,0,5.6,mat='wall')  # antae
    s.box(-7,7,-33.5,-32.7,5.6,6.3,mat='trim')  # flat denticulated entablature
    for u in (-18,-6,6,18): s.win(((-13,28),(11,28)),(u+13)/24,1.2,1.5,4.0)  # sparse plain north-wing windows
    s.band(-25,25,-33,-2,6.1,6.6,mat='trim',off=0.12)
    s.band(-25,25,-33,-2,8.55,9.0,mat='trim',off=0.15)
    s.band(-25,25,-33,-2,0,0.8,mat='accent',off=0.1)
    s.steps(F,0.5,w=8,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 11.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
