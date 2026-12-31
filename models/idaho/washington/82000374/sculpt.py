#!/usr/bin/env python3
"""Butterfield Livestock Company House (82000374), N of Weiser on Jenkins Creek Rd., Weiser, Idaho.
Evidence read/viewed: 1918 two-story brick-and-half-timber house, west side of Jenkins Creek Rd; lower red brick, inset open cross-facade porch on doubled square posts over low brick walls, upper stucco with fictive half-timber strips over double frieze boards, low-pitched hip-and-ridge main roof with large hip dormers front/rear (three square windows), exposed rafters, plan 31x55 ft with small one-story ell at left rear (kitchen/rear porch/bath), centered parapeted porch steps, entrance left of center, brick chimney on north wall, triple living-room window. Photo view from east.
MATCH: Chosen candidate 0 score 29.9 dist 10.1m area 248.1m2: nearest <=25m, Jenkins Creek Rd address, assumptive flagged; margin 17.5 over next. Footprint larger than 31x55ft plan (porch/ell included), modelled main+porch+rear ell within it, not overscaled. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000374"; NAME='Butterfield Livestock Company House'; GERS="81bb0cc0-ade4-45f3-ac8e-c449c7e9920c"
ANG=90; EAVE=6.2; TOTAL=8.6
WALL=[0.55, 0.25, 0.18, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.994035238,44.258068575)
FOOTPRINTS=[
 {'gersId': '81bb0cc0-ade4-45f3-ac8e-c449c7e9920c', 'version': 2, 'outline': [[-116.9940319, 44.2580174], [-116.9940319, 44.2580184], [-116.9938879, 44.2580174], [-116.9938863, 44.258134], [-116.9940759, 44.2581354], [-116.9940764, 44.2581043], [-116.9941458, 44.2581043], [-116.9941458, 44.2580174], [-116.9940319, 44.2580174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000916bf9379e3f5dc04466d3b606214640916bf9379e3f5dc014e236bf06214640f898fedb9b3f5dc04466d3b606214640519c48d59b3f5dc02afeef880a214640790f86f09e3f5dc04e78ae940a2146406dee9ef29e3f5dc07ebacb8f092146402b9db415a03f5dc07ebacb8f092146402b9db415a03f5dc04466d3b606214640916bf9379e3f5dc04466d3b606214640",-116.994035238,44.258068575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.7,7.4,-9.0,3.2,0,3.3,mat='wall')  # lower red brick
    s.walls(-5.7,7.4,-9.0,3.2,3.3,6.2,mat='trim')  # upper stucco, distinct material
    s.roof_hip(-5.7,7.4,-9.0,3.2,6.2,8.6,3.2,over=0.35)
    s.box(-5.7,7.4,-11.9,-9.0,0,0.5,mat='wall')  # low brick porch wall
    s.roof_hip(-5.7,7.4,-11.9,-9.0,3.4,4.25,1.1,over=0.22)
    s.column(-5.40,-11.65,0.5,3.4,0.13)
    s.column(-2.90,-11.65,0.5,3.4,0.13)
    s.column(-0.40,-11.65,0.5,3.4,0.13)
    s.column(2.10,-11.65,0.5,3.4,0.13)
    s.column(4.60,-11.65,0.5,3.4,0.13)
    s.column(7.10,-11.65,0.5,3.4,0.13)
    s.walls(-5.7,3.9,3.2,8.8,0,3.0)
    s.roof_gable(-5.7,3.9,3.2,8.8,3.0,4.2,axis='u',over=0.35)
    s.win(((-5.7,-9.0),(7.4,-9.0)),0.244,1.1,0.5,2.7,'door')
    s.win(((-5.7,-9.0),(7.4,-9.0)),0.679,2.6,1.0,2.7,'rect')
    s.win(((-5.7,-9.0),(7.4,-9.0)),0.115,1.0,3.9,5.6,'rect')
    s.win(((-5.7,-9.0),(7.4,-9.0)),0.496,1.0,3.9,5.6,'rect')
    s.win(((-5.7,-9.0),(7.4,-9.0)),0.802,1.0,3.9,5.6,'rect')
    s.win(((7.4,-9.0),(7.4,3.2)),0.492,1.1,1.0,2.7,'rect')
    s.win(((7.4,-9.0),(7.4,3.2)),0.779,1.1,3.9,5.6,'rect')
    s.win(((-5.7,3.2),(-5.7,-9.0)),0.492,1.1,1.0,2.7,'rect')
    s.win(((-5.7,3.2),(-5.7,-9.0)),0.779,1.1,3.9,5.6,'rect')
    s.band(-5.7,7.4,-9.0,3.2,3.25,3.55)
    # large hip dormers front/rear with three square windows (not small gabled)
    s.walls(-1.6,3.2,-8.8,-6.8,5.7,7.55,mat='trim'); s.roof_hip(-1.6,3.2,-8.8,-6.8,7.55,8.35,1.0,over=0.18)
    s.walls(-1.6,3.2,1.2,3.25,5.7,7.55,mat='trim'); s.roof_hip(-1.6,3.2,1.2,3.25,7.55,8.35,1.0,over=0.18)
    for tt in (0.22,0.5,0.78):
        s.win(((-1.6,-8.8),(3.2,-8.8)),tt,0.85,6.0,7.25,'rect')
        s.win(((-1.6,3.25),(3.2,3.25)),tt,0.85,6.0,7.25,'rect')
    s.chimney(7.0,0.5,5.0,9.2,0.8,mat='wall')
    s.steps(((-5.7,-11.9),(7.4,-11.9)),0.496,w=2.2,top=0.5,n=4)
    s.brackets(((-5.7,-11.7),(7.4,-11.7)),3.4,n=8)
    # stage-5 judge fix
    for u in (-5.2,-2.4,0.85,4.1,6.9): s.box(u-0.09,u+0.09,-9.14,-9.0,3.55,6.1,mat='roof')  # half-timber strips
    s.box(-5.7,7.4,-9.14,-9.0,5.95,6.15,mat='roof'); s.box(-5.7,7.4,-9.14,-9.0,3.45,3.65,mat='roof')
    for tt in (0.25,0.55,0.85):
        s.win(((7.4,-9.0),(7.4,3.2)),tt,1.0,3.9,5.6,'rect'); s.win(((-5.7,3.2),(-5.7,-9.0)),tt,1.0,1.0,2.7,'rect')
    s.win(((-5.7,3.2),(7.4,3.2)),0.3,1.1,1.0,2.7,'rect'); s.win(((-5.7,3.2),(7.4,3.2)),0.7,1.1,3.9,5.6,'rect')
    s.win(((-5.7,8.8),(3.9,8.8)),0.35,1.0,1.0,2.4,'rect'); s.win(((-5.7,8.8),(3.9,8.8)),0.75,1.0,1.0,2.4,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
