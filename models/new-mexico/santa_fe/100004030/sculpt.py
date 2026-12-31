#!/usr/bin/env python3
"""John Gaw Meem Architects Office (100004030), 1101 Camino De Cruz Blanca, Santa Fe.
Evidence read/viewed: Single-story Spanish-Pueblo Revival, 6,576sqft hollow-clay pentile, buckskin stucco, flat roof, modified U-plan with base forming west public elevation, masses of different heights, battered/undulating walls, varied wood casement/door types, courtyard east, white-framed glazed sunroom. Text-embedded photos viewed (west facade, tall casements, sunroom); Photos PDF not digitized.
MATCH: Chosen top GERS, score 90.0 point-in-footprint, named 'Meem Art Building', 631m2 matching 6,576sqft (611m2). No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 45.1m at 90deg, v depth 27.6m, centre offset (1.0,2.3) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100004030'; NAME='John Gaw Meem Architects Office'; GERS='2838f4f6-e9fb-4291-95e5-41b8f7dfe45f'
ANG=90; EAVE=3.9; TOTAL=4.4; W=45.1; D=27.6; CU=1.0; CV=2.3
WALL=[0.76, 0.6, 0.46, 1]; ROOF=[0.52, 0.44, 0.38, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE='stucco'
ANCHOR=(-105.92171720540541,35.67036525945946)
FOOTPRINTS=[
 {'gersId': '2838f4f6-e9fb-4291-95e5-41b8f7dfe45f', 'version': 2, 'outline': [[-105.9216001, 35.6705942], [-105.9216711, 35.6705965], [-105.9216686, 35.6705277], [-105.9217012, 35.6705277], [-105.9217004, 35.6705189], [-105.9217439, 35.6705183], [-105.9217439, 35.6704691], [-105.9218098, 35.6704691], [-105.921809, 35.6704508], [-105.9219083, 35.6704527], [-105.9219075, 35.670408], [-105.9218625, 35.670408], [-105.9218641, 35.6702467], [-105.9218245, 35.6702473], [-105.9218253, 35.6702164], [-105.9217795, 35.6702158], [-105.9217803, 35.6701534], [-105.9216795, 35.6701528], [-105.9216795, 35.6701982], [-105.9216516, 35.6701975], [-105.9216516, 35.6701692], [-105.9216035, 35.6701679], [-105.9216035, 35.6702498], [-105.9215763, 35.6702492], [-105.9215779, 35.6702832], [-105.9216461, 35.670282], [-105.9216461, 35.6702914], [-105.9217896, 35.6702933], [-105.9217912, 35.6704111], [-105.9217811, 35.6704111], [-105.9217811, 35.6704042], [-105.9216948, 35.6704031], [-105.9216948, 35.6704494], [-105.9216337, 35.6704474], [-105.9216266, 35.6704472], [-105.921628, 35.6704936], [-105.9216001, 35.6704924], [-105.9216001, 35.6705942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000026000000625ffc7efb7a5ac092f1de07d6d54140c60ac8a8fc7a5ac0f2272a1bd6d5414002b04b9efc7a5ac0f34707dad3d54140c6ab0727fd7a5ac0f34707dad3d5414073adac23fd7a5ac0c96c3590d3d54140667220dafd7a5ac04cef2c8bd3d54140667220dafd7a5ac041bd74eed1d54140780888eefe7a5ac041bd74eed1d54140240a2debfe7a5ac0dcc9f154d1d541404d9aab8b007b5ac0e801e264d1d54140fa9b5088007b5ac0077de9edcfd541402a3a92cbff7a5ac0077de9edcfd54140d03648d2ff7a5ac03f60d4a4cad54140b309302cff7a5ac0bcdddca9cad5414006088b2fff7a5ac0169fa7a6c9d54140e3a7716ffe7a5ac099219fa1c9d5414036a6cc72fe7a5ac0cf262c96c7d54140317903ccfc7a5ac052a92391c7d54140317903ccfc7a5ac0466bfb0dc9d541409713fe56fc7a5ac0342e1c08c9d541409713fe56fc7a5ac0ab64b61ac8d5414044183f8dfb7a5ac01daace0fc8d5414044183f8dfb7a5ac04593d5becad541403251291bfb7a5ac0c815cdb9cad54140d94ddf21fb7a5ac0748703d7cbd541401a7fec3ffc7a5ac07a8cf2cccbd541401a7fec3ffc7a5ac021e5cc1bccd54140bf72ce99fe7a5ac02c1dbd2bccd54140666f84a0fe7a5ac00db0ea07d0d541408aa42776fe7a5ac00db0ea07d0d541408aa42776fe7a5ac0ef0c09cecfd541402bb92f0cfd7a5ac08ad1cec4cfd541402bb92f0cfd7a5ac0b94f3349d1d541400e19ea0bfc7a5ac018586c38d1d54140ea8722eefb7a5ac0eed8be36d1d54140fcc401f4fb7a5ac0b216fabbd2d54140625ffc7efb7a5ac0b81be9b1d2d54140625ffc7efb7a5ac092f1de07d6d54140',-105.92171720540541,35.67036525945946)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Modified U-plan, west base and side wings
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.62,V0+D*1.0,0,3.9); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.62-0.12,V0+D*1.0+0.12,3.62,4.12,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.3,V0+D*0.0,V0+D*0.72,0,3.6); s.box(U0+W*0.0-0.12,U0+W*0.3+0.12,V0+D*0.0-0.12,V0+D*0.72+0.12,3.3200000000000003,3.8200000000000003,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.7,U0+W*1.0,V0+D*0.0,V0+D*0.72,0,3.6); s.box(U0+W*0.7-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.72+0.12,3.3200000000000003,3.8200000000000003,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Tall casements and entry on west facade
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.05,1.0,2.9,'rect')
    for t in (0.071, 0.214, 0.786, 0.929): s.win(Bk,t,1.05,1.0,2.9,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.05,1.0,2.9,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.05,1.0,2.9,'rect')
    s.win(F,0.5,1.4,0.15,3.25,'door')  # principal entry
    # Stage 3: materials/refinement - Glazed sunroom bay, chimney
    s.chimney(U0+W*0.5,V0+D*0.8,3.6999999999999997,4.8,0.72,mat='wall')
    s.box(U0+W*0.62,U0+W*0.94,V1,V1+1.1,0.55,3.0,mat='accent')  # white-framed glazed sunroom bay (photo)
    for i in range(5): s.win(((U0+W*0.62,V1+1.1),(U0+W*0.94,V1+1.1)),0.12+i*0.19,1.15,0.85,2.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single-story varied masses from Section 7; Overture height 3.70m consistent.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
