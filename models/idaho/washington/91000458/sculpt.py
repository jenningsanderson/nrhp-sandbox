#!/usr/bin/env python3
"""Watlington, Benjamin, House (91000458), 206 W. Court St., Weiser, Idaho.
Evidence read/viewed: Two-story Queen Anne wood-frame house NW corner West Court/Second, faces south, rock foundation, clapboard first story/shingles second/fishscale gables, upper wall flares, cross-gabled boxed cornices, one-story porch SE corner, oriel window east elevation with gable roof/wineglass base, enclosed porch NW corner, south main entrance oak door oval beveled glass/sidelights/transom, porch square posts (originally turned columns), one-over-one sash double-banked south both stories, triple-banked west, square attic lights, dentil belt course. Photos from south and east oriel.
MATCH: Chosen candidate 0 score 32.5 dist 7.5m area 135.1m2: nearest <=25m on W. Court St, assumptive flagged, margin 10.5. Candidate 3 is Sommer house GERS, not claimed here. No duplicate chosen GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000458"; NAME='Watlington, Benjamin, House'; GERS="e62ab3d5-5130-469e-b980-b598b5642fca"
ANG=0; EAVE=6.2; TOTAL=9.6
WALL=[0.86, 0.84, 0.79, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.972048667,44.248205183)
FOOTPRINTS=[
 {'gersId': 'e62ab3d5-5130-469e-b980-b598b5642fca', 'version': 1, 'outline': [[-116.9719669, 44.2481997], [-116.9720001, 44.2482094], [-116.9719807, 44.2482435], [-116.9720541, 44.2482649], [-116.9720564, 44.248261], [-116.9721072, 44.2482758], [-116.9721244, 44.2482455], [-116.9720735, 44.2482307], [-116.9721276, 44.2481355], [-116.9720541, 44.2481141], [-116.9720361, 44.2481459], [-116.9720029, 44.2481362], [-116.9719669, 44.2481997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d912a8b4343e5dc04230fd01c51f46405c4de83f353e5dc0a7c75b53c51f4640f7b589ee343e5dc0e8f86871c61f4640555c6622363e5dc0531fed24c71f464085f70b2c363e5dc0a6ef3504c71f4640310d1e01373e5dc0b2b15c80c71f464031694249373e5dc089f02f82c61f4640baf3c473363e5dc07d2e0906c61f46407e62ae56373e5dc001bd70e7c21f4640555c6622363e5dc09796ec33c21f46400202e7d6353e5dc07891ae3ec31f464080c7a64b353e5dc013fa4fedc21f4640d912a8b4343e5dc04230fd01c51f4640",-116.972048667,44.248205183)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.3,3.6,-7.7,7.8,0,3.45,mat='wall'); s.walls(-6.3,3.6,-7.7,7.8,3.45,6.2,mat='roof')  # clapboard/shingle
    s.roof_gable(-6.3,3.6,-7.7,7.8,6.2,9.6,axis='v',over=0.35,gable='roof')  # fishscale gable
    s.walls(-6.3,6.5,-2.0,4.5,0,3.45,mat='wall'); s.walls(-6.3,6.5,-2.0,4.5,3.45,6.2,mat='roof')
    s.roof_gable(-6.3,6.5,-2.0,4.5,6.2,8.8,axis='u',over=0.35,gable='roof')
    s.box(1.0,6.5,-10.1,-6.6,0,0.7,mat='trim')
    s.roof_hip(1.0,6.5,-10.1,-6.6,3.4,4.25,1.1,over=0.22)
    s.column(1.30,-9.85,0.7,3.4,0.13)
    s.column(3.75,-9.85,0.7,3.4,0.13)
    s.column(6.20,-9.85,0.7,3.4,0.13)
    s.box(5.2,7.3,-1.7,1.7,2.7,5.5,mat='roof')  # enlarged east oriel
    s.roof_gable(5.2,7.3,-1.7,1.7,5.5,6.9,axis='u',over=0.3,gable='roof')
    s.cone(6.25,0,1.05,1.55,2.75,mat='trim',seg=12)  # wineglass oriel base
    s.win(((-6.3,-7.7),(3.6,-7.7)),0.859,1.2,0.7,3.0,'door')
    s.win(((-6.3,-7.7),(3.6,-7.7)),0.253,2.2,1.1,3.0,'rect')
    s.win(((-6.3,-7.7),(3.6,-7.7)),0.253,2.2,4.1,6.0,'rect')
    s.win(((-6.3,-7.7),(3.6,-7.7)),0.788,1.1,4.1,6.0,'rect')
    s.win(((-6.3,-7.7),(3.6,-7.7)),0.505,0.8,7.2,8.2,'rect')
    s.win(((3.6,-7.7),(3.6,7.8)),0.206,1.1,1.1,3.0,'rect')
    s.win(((7.3,-1.7),(7.3,1.7)),0.500,1.9,3.05,5.25,'rect')
    s.win(((-6.3,7.8),(-6.3,-7.7)),0.368,2.4,1.1,3.0,'rect')
    s.win(((-6.3,7.8),(-6.3,-7.7)),0.368,2.4,4.1,6.0,'rect')
    s.win(((3.6,7.8),(-6.3,7.8)),0.535,1.6,4.1,5.6,'rect')
    s.band(-6.3,3.6,-7.7,7.8,3.45,3.7)
    s.chimney(-3.5,4.5,7.0,10.0,0.8,mat='wall')
    s.steps(((1.0,-10.1),(6.5,-10.1)),0.509,w=2.2,top=0.7,n=4)
    s.brackets(((1.0,-9.9),(6.5,-9.9)),3.4,n=5)
    # stage-5 judge fix
    s.band(-6.3,3.6,-7.7,7.8,3.45,3.95,mat='roof',off=0.22)  # upper-wall flare
    s.brackets(((-6.3,-7.85),(3.6,-7.85)),3.7,n=14); s.brackets(((3.75,-7.7),(3.75,7.8)),3.7,n=16)  # dentil belt
    s.win(((-6.3,-7.7),(3.6,-7.7)),0.505,0.85,7.15,8.15,'disc')  # diamond attic light (disc approximation)
    s.win(((5.2,-1.7),(7.3,-1.7)),0.5,1.0,3.05,5.25,'rect'); s.win(((7.3,1.7),(5.2,1.7)),0.5,1.0,3.05,5.25,'rect')
    s.walls(-6.3,-3.4,5.2,7.8,0,3.2,mat='trim'); s.roof_hip(-6.3,-3.4,5.2,7.8,3.2,4.0,0.9,over=0.2)  # enclosed NW porch
    for tt in (0.18,0.5,0.82):
        s.win(((3.6,-7.7),(3.6,7.8)),tt,1.05,4.1,6.0,'rect'); s.win(((-6.3,7.8),(3.6,7.8)),tt,1.05,1.1,3.0,'rect')
        s.win(((-6.3,7.8),(-6.3,-7.7)),tt,1.05,4.1,6.0,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
