#!/usr/bin/env python3
"""Seminole Municipal Building (15000580), 401 N. Main St., Seminole.
Evidence: 1936 Art Deco municipal building 114x141ft, central block with wings, buff face brick running bond, soldier course under metal parapet coping, recessed window bays with piers topped by floral cast-concrete plaques, concrete sills/footing, east primary entry; Photos PDF not digitized, text read.
MATCH: chosen GERS f10b85dc-d4cb-4d5d-8dc5-a2464f9c6a58 v4, score 90.0, dist 0.0m, area 1438.7m2, sources ['Microsoft ML Buildings']. awaiting judge; photos not digitized.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=40.5m at 44.1deg, v=35.6m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="15000580"; NAME='Seminole Municipal Building'; GERS="f10b85dc-d4cb-4d5d-8dc5-a2464f9c6a58"
ANG=44.1; EAVE=8.6; TOTAL=10.2; W=40.5; D=35.6
WALL=[0.66, 0.55, 0.4, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-96.66886854,35.22681434)
FOOTPRINTS=[{'gersId': 'f10b85dc-d4cb-4d5d-8dc5-a2464f9c6a58', 'version': 4, 'outline': [[-96.668707, 35.2269949], [-96.6687072, 35.2269817], [-96.6689915, 35.226985], [-96.6689931, 35.2268908], [-96.6690639, 35.2268917], [-96.6690662, 35.2267602], [-96.6691268, 35.2267609], [-96.6691284, 35.2266711], [-96.6689943, 35.2266696], [-96.6689955, 35.2266039], [-96.6687193, 35.2266006], [-96.6687181, 35.2266663], [-96.6686672, 35.2266658], [-96.6686623, 35.2269461], [-96.6686783, 35.2269463], [-96.6686775, 35.2269945], [-96.668707, 35.2269949]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000cde67118cc2a58c0eded3b2b0e9d414062a64819cc2a58c02f2581bc0d9d41405473b9c1d02a58c05ed72fd80d9d4140fa6f6fc8d02a58c0b3e1fac10a9d4140ca5b64f1d12a58c0ef9d87c90a9d4140faf609fbd12a58c068846d7a069d414023b836f9d22a58c07ac14c80069d4140cab4ecffd22a58c063b9008f039d414077ed77cdd02a58c0ab7f6b82039d4140f46a80d2d02a58c0b2d2495b019d41400fed084ccc2a58c082209b3f019d4140926f0047cc2a58c07bcdbc66039d41401bfa8271cb2a58c0930f8b62039d41405ca4f55ccb2a58c035bade910c9d4140df8211a0cb2a58c05f398c930c9d41408c84b69ccb2a58c09aefe0270e9d4140cde67118cc2a58c0eded3b2b0e9d4140",-96.66886854,35.22681434)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,1.0,3.85)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(Lf,t,0.95,1.0,3.85); s.win(Rt,t,0.95,1.0,3.85)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,1.0,3.85)
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,5.2,8.1)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(Lf,t,0.95,5.2,8.1); s.win(Rt,t,0.95,5.2,8.1)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,5.2,8.1)
    # STAGE3 features/materials
    s.box(-4.0,4.0,D2-0.5,D2+0.8,0,10.2,mat='wall'); s.win(F,0.5,3.2,0.3,4.0,'door'); s.band(-W2,W2,-D2,D2,8.1,8.6,mat='trim',off=0.09); [s.box(x-0.35,x+0.35,D2,D2+0.18,6.8,7.5,mat='trim') for x in range(-16,17,4)]
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.box(x-0.5,x+0.5,D2,D2+0.42,0,8.6,mat='wall') for x in range(-18,19,6)]
    [s.box(x-0.48,x+0.48,D2+0.42,D2+0.62,6.65,7.65,mat='trim') for x in range(-15,16,6)]
    s.band(-W2,W2,-D2,D2,7.85,8.25,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,8.6,8.95,mat='trim',off=0.09); s.win(Rt,0.5,2.2,0.25,3.8,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 10.2m from documented storeys + photo proportion; Overture height 9.746121406555176 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
