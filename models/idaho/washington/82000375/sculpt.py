#!/usr/bin/env python3
"""Haas, Herman, House (82000375), 253 W. Idaho St., Weiser, Idaho.
Evidence read/viewed: Two-story Queen Anne-classical house, brick below/shingle above, hip-roofed core with short front-to-back ridge and metal hip knobs, beveled east bay with tent roof, curved west bay and front-left gabled outset, broad hip porch curving across front, entrance right of center under small gable, second-story gazebo porch with conical turret roof/finial above-right of entrance, Doric columns/modillions, stone window trim, Palladian dimple window in front gable. Largest/most imposing Tourtellotte house in Weiser. Photo view from northeast.
MATCH: REJECTED nearest candidate 0 (score 34.6, 5.4m, 65.7m2 8.1x8.1m): far too small for documented largest two-story house with wraparound porch/turret, an outbuilding-scale block. Chosen candidate 1 score 31.2 dist 8.8m area 330.6m2 18.0x18.5m, nearest defensible <=25m on W. Idaho St, assumptive flagged. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 158deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000375"; NAME='Haas, Herman, House'; GERS="8681e001-dba4-43e1-be43-0b412fc9f272"
ANG=158; EAVE=6.4; TOTAL=9.6
WALL=[0.5, 0.28, 0.2, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.974008450,44.246341800)
FOOTPRINTS=[
 {'gersId': '8681e001-dba4-43e1-be43-0b412fc9f272', 'version': 1, 'outline': [[-116.9739478, 44.2462343], [-116.9738603, 44.2463884], [-116.9740691, 44.2464493], [-116.9741566, 44.2462952], [-116.9739478, 44.2462343]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b7402729553e5dc0a4d3049b841f4640dbd726ba533e5dc0900eb4a7891f4640d322ec25573e5dc0a1cf91a68b1f4640af8bec94583e5dc0b594e299861f4640b7402729553e5dc0a4d3049b841f4640",-116.974008450,44.246341800)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,7.5,-6.0,9.2,0,3.5,mat='wall')  # brick below
    s.walls(-7.5,7.5,-6.0,9.2,3.5,6.4,mat='roof')  # shingle above, distinct
    s.roof_hip(-7.5,7.5,-6.0,9.2,6.4,9.6,4.5,over=0.35)
    s.box(-9.0,9.0,-9.2,-6.0,0,0.6,mat='trim')
    s.roof_hip(-9.0,9.0,-9.2,-6.0,3.5,4.35,1.1,over=0.22)
    s.column(-8.70,-8.95,0.6,3.5,0.13)
    s.column(-5.80,-8.95,0.6,3.5,0.13)
    s.column(-2.90,-8.95,0.6,3.5,0.13)
    s.column(0.00,-8.95,0.6,3.5,0.13)
    s.column(2.90,-8.95,0.6,3.5,0.13)
    s.column(5.80,-8.95,0.6,3.5,0.13)
    s.column(8.70,-8.95,0.6,3.5,0.13)
    s.walls(-9.0,-4.5,-6.0,2.0,0,3.5,mat='wall'); s.walls(-9.0,-4.5,-6.0,2.0,3.5,6.4,mat='roof')
    s.roof_gable(-9.0,-4.5,-6.0,2.0,6.4,8.8,axis='v',over=0.35,gable='roof')
    s.cyl(6.2,-6.8,2.25,3.5,6.7,mat='trim',seg=16)  # enlarged second-storey gazebo turret
    s.cone(6.2,-6.8,2.65,6.7,9.4,mat='roof',seg=16)
    s.win(((-7.5,-6.0),(7.5,-6.0)),0.647,1.2,0.6,2.9,'door')
    s.win(((-7.5,-6.0),(7.5,-6.0)),0.367,1.4,1.1,2.9,'rect')
    s.win(((-7.5,-6.0),(7.5,-6.0)),0.847,1.2,1.1,2.9,'rect')
    s.win(((-7.5,-6.0),(7.5,-6.0)),0.267,1.1,4.0,5.9,'rect')
    s.win(((-7.5,-6.0),(7.5,-6.0)),0.533,1.1,4.0,5.9,'rect')
    s.win(((7.5,-6.0),(7.5,9.2)),0.395,1.2,1.1,2.9,'rect')
    s.win(((7.5,-6.0),(7.5,9.2)),0.625,1.1,4.0,5.9,'rect')
    s.win(((-9.0,2.0),(-9.0,-6.0)),0.500,1.2,1.1,2.9,'rect')
    s.win(((-9.0,2.0),(-9.0,-6.0)),0.500,1.0,4.0,5.9,'rect')
    s.band(-7.5,7.5,-6.0,9.2,3.45,3.7)
    s.band(-7.5,7.5,-6.0,9.2,6.05,6.35)
    s.chimney(-4.5,4.5,7.0,10.4,0.85,mat='wall')
    s.steps(((-9.0,-9.2),(9.0,-9.2)),0.622,w=2.4,top=0.6,n=4)
    s.brackets(((-9.0,-9.0),(9.0,-9.0)),3.5,n=10)
    s.box(6.05,6.35,-6.95,-6.65,9.2,9.9,mat='trim')
    # stage-5 judge fix
    # curved porch corners + curved west bay + beveled east bay
    for cu in (-8.3,8.3):
        s.cyl(cu,-7.7,1.7,0,0.6,mat='trim',seg=14); s.cyl(cu,-7.7,1.85,3.5,4.0,mat='roof',seg=14)
    s.cyl(-7.6,4.5,1.9,0,3.5,mat='wall',seg=16); s.cyl(-7.6,4.5,1.9,3.5,6.1,mat='roof',seg=16); s.cone(-7.6,4.5,2.2,6.1,7.8,mat='roof',seg=16)
    s.prism([(7.5,-2.2),(8.7,-1.1),(8.7,1.4),(7.5,2.5)],0,3.5,mat='wall'); s.prism([(7.5,-2.2),(8.7,-1.1),(8.7,1.4),(7.5,2.5)],3.5,6.0,mat='roof',cap='roof')
    s.win(((8.7,-1.1),(8.7,1.4)),0.5,1.3,1.1,2.9,'rect'); s.win(((8.7,-1.1),(8.7,1.4)),0.5,1.1,4.0,5.7,'rect')
    for tt in (0.18,0.5,0.82): s.win(((4.1,-9.02),(8.3,-9.02)),tt,0.85,4.15,6.2,'rect')  # gazebo openings
    s.rail(((4.3,-8.7),(8.1,-8.7)),3.5,4.35,n=9)
    s.win(((-9.0,-6.0),(-4.5,-6.0)),0.5,1.2,4.1,6.1,'arch')  # Palladian gable light
    for tt in (0.15,0.38,0.62,0.85):
        s.win(((-7.5,9.2),(7.5,9.2)),tt,1.05,1.1,2.9,'rect'); s.win(((-7.5,9.2),(7.5,9.2)),tt,1.0,4.0,5.9,'rect')
    for tt in (0.2,0.8):
        s.win(((7.5,-6.0),(7.5,9.2)),tt,1.05,4.0,5.9,'rect'); s.win(((-7.5,-6.0),(7.5,-6.0)),tt,1.0,4.0,5.9,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
