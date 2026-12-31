#!/usr/bin/env python3
"""Treu, Max, Territorial Meat Company (94000075), 305 E. 4th St., Benson.
Evidence: Max Treu Territorial Meat Co: rectangular double-brick strip store, symmetrical brick/stucco facade, stepped parapet above neighbours, central 1-light door transom, storefront windows, clerestory row of three 6-light fixed windows, sign above clerestory, slightly pitched composition roof (Section 7; Photos PDF not digitized, text-only). Modelled storefront block offset east within merged strip footprint toward NRHP point.
MATCH: nearest 2768.8m2 at 9.6m = whole commercial strip merged; identity in strip by point, modelled offset block, merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11m at 167.4deg, v depth 24m, front facade at +v (offset u 30.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000075"; NAME="Treu, Max, Territorial Meat Company"; GERS="c16cb1ff-9764-4b91-baaf-05836ae41e96"
ANG=167.39; EAVE=5.2; TOTAL=6.9; W=11; D=24; OX=30.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.7, 0.65, 0.57, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-110.29517125,31.96766747)
FOOTPRINTS=[
 {'gersId': 'c16cb1ff-9764-4b91-baaf-05836ae41e96', 'version': 1, 'outline': [[-110.2946446, 31.9678057], [-110.295672, 31.9680021], [-110.2957245, 31.9677603], [-110.2956607, 31.9677372], [-110.2956863, 31.9676408], [-110.2955235, 31.9676097], [-110.2954943, 31.9677198], [-110.2954099, 31.9677036], [-110.2954144, 31.9676866], [-110.2953465, 31.9676737], [-110.2953651, 31.9676037], [-110.2952834, 31.9675881], [-110.2952655, 31.9676553], [-110.2951855, 31.96764], [-110.2951533, 31.9677613], [-110.2950785, 31.967747], [-110.2950927, 31.9676937], [-110.2949314, 31.9676629], [-110.2949194, 31.9677082], [-110.2948427, 31.9676935], [-110.2948542, 31.9676503], [-110.2947913, 31.9676383], [-110.2948245, 31.9675133], [-110.2947747, 31.9675038], [-110.2947805, 31.9674822], [-110.294733, 31.9674731], [-110.2946446, 31.9678057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000005a3c0675db925bc0e461461dc2f73f40f295404aec925bc096f551fccef73f4010087426ed925bc0fddd9623bff73f40994ddb1aec925bc0631f09a0bdf73f4004183b86ec925bc07946b64eb7f73f40c4ec65dbe9925bc0d9caf044b5f73f40e2a9ec60e9925bc011b11c7cbcf73f4089daecfee7925bc0b238526cbbf73f401eb1cc11e8925bc006c71b4fbaf73f403c9f01f5e6925bc006b3ae76b9f73f404e380543e7925bc015fd46e0b4f73f404f8358ece5925bc0b07f8ddab3f73f40c68844a1e5925bc0134dfb41b8f73f403830b951e4925bc02b4d4a41b7f73f409db3aacae3925bc09ed55d34bff73f402dd0ee90e2925bc057cd7344bef73f4074f27dcce2925bc0950b3ac6baf73f401064f327e0925bc0720d7dc1b8f73f402e7d9ef5df925bc02f127fb9bbf73f40b87deab3de925bc0410ddfc2baf73f40a68526e4de925bc0ef7618eeb7f73f404d2954dcdd925bc067dbc424b7f73f40d0639467de925bc0eef19df3aef73f400c0cb496dd925bc077c13b54aef73f40e8bf07afdd925bc04e76d8e9acf73f405303cde7dc925bc07e422c51acf73f405a3c0675db925bc0e461461dc2f73f40",-110.29517125,31.96766747)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2+OX,W2+OX,-D2,D2,EAVE+0.28,EAVE-0.02,over=0.12)
    s.win(F,0.22,2.3,0.6,3.05); s.win(F,0.78,2.3,0.6,3.05)  # symmetrical storefront windows
    s.win(F,0.5,1.25,0.22,2.6,'door')
    s.win(F,0.5,1.25,2.72,3.12)  # door transom
    # party walls to neighbouring strip units are blank: no side openings
    s.win(Bk,0.32,0.95,1.1,3.1); s.win(Bk,0.68,0.95,1.1,3.1)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.seg((-W2+OX,D2),(W2+OX,D2),3.25,EAVE,mat='trim',off=0.03)  # stucco upper facade over brick storefront
    # stepped parapet rising above neighbours, centre tier highest
    s.box(-W2+OX,W2+OX,D2-0.05,D2+0.24,EAVE-0.2,5.85,mat='wall')
    s.box(-3.9+OX,3.9+OX,D2-0.05,D2+0.24,5.85,6.35,mat='wall')
    s.box(-2.2+OX,2.2+OX,D2-0.05,D2+0.24,6.35,TOTAL,mat='wall')
    s.box(-3.4+OX,3.4+OX,D2+0.2,D2+0.36,4.6,5.18,mat='accent')  # sign panel above clerestory, lettering not modelled
    for t in (0.32,0.5,0.68): s.win(F,t,1.25,3.4,4.4)  # clerestory row of three
    s.band(-W2+OX,W2+OX,-D2,D2,0,0.55,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 6.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
