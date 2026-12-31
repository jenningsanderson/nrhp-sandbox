#!/usr/bin/env python3
"""Weiser Post Office (82000383), Main and W. 1st Sts., Weiser, Idaho.
Evidence read/viewed: Georgian Revival post office, two-story rectangular main section with one-story ell rear center, red brick with smoothly dressed stone trim/quoins, flat roof parapet perforated with enclosed balustrade ranges (five balusters aligned with central windows), round-arched centered entrance, seven-bay front with middle five slightly outset, two-bay sides, ashlar foundation band, stone band under second-story windows, stone frieze/denticulated cornice, stone coping, coffered first-floor lintels, flat-arched second-floor heads with keystones, 12/12 sash below 8/8 above. Photos from southwest and entrance detail.
MATCH: Chosen candidate 0 score 53.1 (>=34) dist 1.4m area 550m2 name 'US Post Office Weiser Idaho', margin 37. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -22deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000383"; NAME='Weiser Post Office'; GERS="65ed74f8-c8c0-4597-96b1-7b839e1a2e79"
ANG=-22; EAVE=8.2; TOTAL=9.4
WALL=[0.58, 0.27, 0.2, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.971420633,44.247042867)
FOOTPRINTS=[
 {'gersId': '65ed74f8-c8c0-4597-96b1-7b839e1a2e79', 'version': 1, 'outline': [[-116.9714577, 44.2470907], [-116.971518, 44.2471075], [-116.9715329, 44.2470796], [-116.9715913, 44.247096], [-116.9716621, 44.2469669], [-116.971335, 44.246875], [-116.9712813, 44.2469731], [-116.9713097, 44.2469811], [-116.9712791, 44.2470375], [-116.9713405, 44.2470545], [-116.9713106, 44.2471097], [-116.9714294, 44.2471428], [-116.9714577, 44.2470907]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a2bcea5c2c3e5dc0a8d205aba01f46406c5ed5592d3e5dc0548cf337a11f46403c1f54982d3e5dc01fc1e84da01f464000a5468d2e3e5dc0787c7bd7a01f4640d0903bb62f3e5dc0e558839c9c1f4640739d465a2a3e5dc09a999999991f4640d9ad0a79293e5dc0f1be85d09c1f464068f228f0293e5dc0749da1139d1f46407472d06f293e5dc05bb1bfec9e1f4640f03158712a3e5dc031ea5a7b9f1f46408550eff3293e5dc01f03684aa11f4640ded737e62b3e5dc08fb81160a21f4640a2bcea5c2c3e5dc0a8d205aba01f4640",-116.971420633,44.247042867)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14.8,13.3,-15.0,-3.0,0,9.4)
    s.box(-14.950000000000001,13.450000000000001,-15.15,-2.85,8.2,8.379999999999999,mat='roof')
    s.band(-14.8,13.3,-15.0,-3.0,9.05,9.4)
    s.walls(-9.9,10.7,-3.0,3.7,0,8.6)
    s.box(-10.05,10.85,-3.15,3.85,7.6,7.779999999999999,mat='roof')
    s.band(-9.9,10.7,-3.0,3.7,8.25,8.6)
    s.walls(-4.8,5.4,3.7,10.1,0,5.0)
    s.box(-4.95,5.550000000000001,3.5500000000000003,10.25,4.2,4.38,mat='roof')
    s.band(-4.8,5.4,3.7,10.1,4.65,5.0)
    s.box(-8.5,8.5,-15.5,-14.8,0,8.2,mat='wall')
    s.win(((-14.8,-15.5),(13.3,-15.5)),0.500,1.8,0.4,3.6,'arch')
    s.win(((-14.8,-15.0),(13.3,-15.0)),0.117,1.2,1.2,3.6,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.260,1.35,1.15,3.65,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.391,1.35,1.15,3.65,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.609,1.35,1.15,3.65,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.740,1.35,1.15,3.65,'rect')
    s.win(((-14.8,-15.0),(13.3,-15.0)),0.883,1.2,1.2,3.6,'rect')
    s.win(((-14.8,-15.0),(13.3,-15.0)),0.117,1.1,5.2,7.4,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.260,1.25,5.15,7.45,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.391,1.25,5.15,7.45,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.500,1.25,5.15,7.45,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.609,1.25,5.15,7.45,'rect')
    s.win(((-14.8,-15.52),(13.3,-15.52)),0.740,1.25,5.15,7.45,'rect')
    s.win(((-14.8,-15.0),(13.3,-15.0)),0.883,1.1,5.2,7.4,'rect')
    s.win(((13.3,-15.0),(13.3,-3.0)),0.333,1.2,1.2,3.6,'rect')
    s.win(((13.3,-15.0),(13.3,-3.0)),0.667,1.1,5.2,7.4,'rect')
    s.win(((-14.8,-3.0),(-14.8,-15.0)),0.333,1.2,1.2,3.6,'rect')
    s.win(((-14.8,-3.0),(-14.8,-15.0)),0.667,1.1,5.2,7.4,'rect')
    s.band(-14.8,13.3,-15.0,-3.0,4.55,4.85)
    s.band(-14.8,13.3,-15.0,-3.0,7.75,8.15)
    s.box(-15.08,-14.520000000000001,-15.28,-14.72,0,8.2,mat='trim')
    s.box(13.020000000000001,13.58,-15.28,-14.72,0,8.2,mat='trim')
    s.box(-15.08,-14.520000000000001,-3.2800000000000002,-2.7199999999999998,0,8.2,mat='trim')
    s.box(13.020000000000001,13.58,-3.2800000000000002,-2.7199999999999998,0,8.2,mat='trim')
    s.steps(((-14.8,-15.5),(13.3,-15.5)),0.500,w=3.4,top=0.5,n=4)
    s.rail(((-8.5,-15.2),(8.5,-15.2)),8.55,9.25,n=11)
    # stage-5 judge fix
    # perforated parapet balustrade all round + coping, quoins, dentils
    s.rail(((-14.6,-15.05),(13.1,-15.05)),8.5,9.32,n=31); s.rail(((13.15,-15.0),(13.15,-3.1)),8.5,9.32,n=15)
    s.rail(((-14.65,-3.1),(-14.65,-15.0)),8.5,9.32,n=15); s.band(-14.8,13.3,-15.0,-3.0,9.32,9.45,mat='trim',off=0.1)
    s.brackets(((-14.6,-15.15),(13.1,-15.15)),8.15,n=24)  # denticulated cornice
    for cu,cv in ((-14.8,-15.0),(13.3,-15.0),(-14.8,-3.0),(13.3,-3.0)):
        for i in range(7): s.box(cu-0.34,cu+0.34,cv-0.34,cv+0.34,0.35+i*1.12,0.85+i*1.12,mat='trim')  # quoins
    s.band(-14.8,13.3,-15.0,-3.0,0.0,0.75,mat='trim',off=0.12)  # ashlar foundation
    for tt in (0.18,0.5,0.82):
        s.win(((13.3,-15.0),(13.3,-3.0)),tt,1.2,1.2,3.6,'rect'); s.win(((13.3,-15.0),(13.3,-3.0)),tt,1.1,5.2,7.4,'rect')
        s.win(((-14.8,-3.0),(-14.8,-15.0)),tt,1.2,1.2,3.6,'rect'); s.win(((-14.8,-3.0),(-14.8,-15.0)),tt,1.1,5.2,7.4,'rect')
        s.win(((-4.8,10.1),(5.4,10.1)),tt,1.05,1.1,3.2,'rect')
    s.win(((5.4,3.7),(5.4,10.1)),0.5,1.05,1.1,3.2,'rect'); s.win(((-4.8,10.1),(-4.8,3.7)),0.5,1.05,1.1,3.2,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
