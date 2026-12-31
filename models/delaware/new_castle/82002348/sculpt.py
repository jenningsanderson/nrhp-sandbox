#!/usr/bin/env python3
"""Old Newark Comprehensive School (83 E. Main St., Newark).
Evidence: Text Sec.7: 'two story, rectangular public building has five bays at the original north front facade', American common bond brick, corbelled belt course between stories, 6/6 segmental sash with shutters both levels, central three-panel double door with molded stone lintel/keystone, corbelled brickwork supporting cornice outlining flat roof; west addition later (not modelled). Photo p.1 viewed: five bays, shutters, flat roof, setback lawn.
MATCH: REASSIGNED / MERGED: top candidate 3b2dc8e6 is named 'Bank of Newark Building' (102 E. Main, separate NRHP 83001345, north side) and is rejected. The school (83 E. Main, south side) was incorporated into the UD Bookstore complex (2011); no separate Overture footprint exists, so the merged 'UD Bookstore' footprint 6c790247 v2 is used and ONLY the historic five-bay school block is modelled, placed in the footprint's north protrusion fronting E. Main. Exact school extent inside merged footprint is uncertain - footprint problem: merged. Identity of complex confident, sub-footprint provisional.
Frame u at 5.5 deg from east (stage 5: aligns north front/protrusion edges, north edge v~38.8, east lobe edge u~9.1); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002348"; NAME="Old Newark Comprehensive School"; GERS="6c790247-509b-41e3-b57c-d33092727e17"
ANG=5.5; EAVE=8.2; TOTAL=8.8
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.7499404846154, 39.682704099999995)
FOOTPRINTS=[
 {'gersId': '6c790247-509b-41e3-b57c-d33092727e17', 'version': 2, 'outline': [[-75.7499737, 39.6830541], [-75.7501348, 39.6830428], [-75.7501346, 39.6828836], [-75.7501179, 39.6828807], [-75.7501209, 39.6827618], [-75.7501339, 39.6827616], [-75.7501468, 39.6825034], [-75.7502942, 39.6825094], [-75.7502993, 39.6824165], [-75.7501775, 39.6824166], [-75.7501497, 39.6824036], [-75.749886, 39.6823904], [-75.7498216, 39.6823872], [-75.7498129, 39.6825166], [-75.7495465, 39.6824987], [-75.7495298, 39.6827221], [-75.7496632, 39.6827258], [-75.7496607, 39.6827705], [-75.7497434, 39.6827753], [-75.7497491, 39.6827316], [-75.7499247, 39.6827429], [-75.7499133, 39.6827951], [-75.749889, 39.6827977], [-75.7498952, 39.6828783], [-75.7498551, 39.6828788], [-75.7498788, 39.6830615], [-75.7499737, 39.6830541]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001b0000000c97b091ffef52c0097316516ed74340db65643502f052c057e24bf26dd7434046a68d3402f052c0c47cd4ba68d743403b2982ee01f052c0e8c880a268d74340f36217fb01f052c0a3fa18bd64d74340bd079e3102f052c0797b6bbb64d74340bd4cb96702f052c054347b455cd7434039d8f6d104f052c0361bd0775cd743408ced5ae704f052c01ae0826c59d743407c2c7de802f052c0af9f596d59d74340ab26e37302f052c01a564c0059d743409c6ed921feef52c05c8d919158d743406775bc13fdef52c0c19ab97658d743409ce73eeffcef52c012fd35b45cd743403315e291f8ef52c000080e1e5cd743402898d64bf8ef52c0d3e0117063d74340f1c05b7bfaef52c056911b8f63d743402d66df70faef52c03716140665d7434014d9bdcbfbef52c02002582e65d74340262da6e3fbef52c00ef9c2bf63d743409b3d2bc4feef52c0c1898d1e64d7434078955a94feef52c03d2f70d465d7434054a86e2efeef52c05ba43fea65d743405adb6f48feef52c0f4d25e8e68d7434049cf3ea0fdef52c0dc90909268d74340ae7da603feef52c00fd4298f6ed743400c97b091ffef52c0097316516ed74340",-75.7499404846154,39.682704099999995)
T,_th=uv_transform(ANG)

def massing(s):
    # historic school block only, widened/deepened stage 5 to fill north protrusion
    # of merged UD Bookstore footprint (lobe u~-13..9.1, v~19..38.8 in this frame;
    # exact historic extent inside merged footprint remains provisional)
    s.walls(-12.6,8.8,20.0,38.5,0,8.2)
    s.box(-12.8,9.0,19.8,38.7,8.2,8.55,mat='roof')
def openings(s):
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(((-12.6,38.5),(8.8,38.5)),t,1.15,4.9,7.3,"arch")
        if t!=0.5: s.win(((-12.6,38.5),(8.8,38.5)),t,1.15,1.2,3.8,"arch")
    s.win(((-12.6,38.5),(8.8,38.5)),0.5,1.9,0.1,3.4,"door")
    for v in (24,29.5,35):
        s.win(((-12.6,v-0.5),(-12.6,v+0.5)),0.5,1.1,4.9,7.3,"arch"); s.win(((8.8,v+0.5),(8.8,v-0.5)),0.5,1.1,4.9,7.3,"arch")
def refine(s):
    s.band(-12.6,8.8,20.0,38.5,4.15,4.45,mat='wall',off=0.09)  # corbelled brick belt course
    s.band(-12.6,8.8,20.0,38.5,7.75,8.2,mat='wall',off=0.12)  # corbelled brick cornice
    for t in (0.1,0.3,0.5,0.7,0.9):  # dark louvered shutters, front (text+photo), regular pairs
        cu=-12.6+21.4*t
        for h0,h1 in ((4.9,7.3),(1.2,3.8)):
            if t==0.5 and h0<4: continue
            for du in (-0.85,0.85): s.box(cu+du-0.22,cu+du+0.22,38.5,38.62,h0,h1,mat='roof')
    s.steps(((-12.6,38.5),(8.8,38.5)),0.5,w=2.4,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories + photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
