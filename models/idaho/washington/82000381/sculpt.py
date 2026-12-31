#!/usr/bin/env python3
"""Sommercamp, Mary Elizabeth, House (82000381), 411 W. 3rd St., Weiser, Idaho.
Evidence read/viewed: Two-story frame Colonial Revival/Queen Anne house around hip-and-ridge central block, gabled extensions in three directions (deepest south, shallower east front toward Third St, shallowest north), open wraparound porch between south/east extensions on Tuscan columns with sunburst overdoor gable, second porch southwest, shaped shingles/half-round lights in gables, dentil eaves, pedimented gables, plain clapboard two stories, stone retaining wall. Photo view from southeast.
MATCH: Chosen candidate 0 score 29.8 dist 10.2m area 180.8m2: nearest <=25m on W. 3rd St, assumptive flagged, margin 14.1. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 68deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000381"; NAME='Sommercamp, Mary Elizabeth, House'; GERS="b47313e9-27a6-4e73-8b56-9fb2a257e12f"
ANG=68; EAVE=6.4; TOTAL=9.6
WALL=[0.86, 0.84, 0.79, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.974274100,44.246937850)
FOOTPRINTS=[
 {'gersId': 'b47313e9-27a6-4e73-8b56-9fb2a257e12f', 'version': 2, 'outline': [[-116.9742049, 44.2468954], [-116.9741897, 44.2469223], [-116.9741592, 44.2469764], [-116.974349, 44.2470313], [-116.9743947, 44.2469503], [-116.9743354, 44.2469332], [-116.9743452, 44.2469158], [-116.9742147, 44.2468781], [-116.9742049, 44.2468954]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009746825f593e5dc03444ba449a1f46406766c11f593e5dc0999361269b1f46403e46d49f583e5dc0217134ec9c1f4640fb78e8bb5b3e5dc0504bbdb89e1f46405479967b5c3e5dc0631e43119c1f46407295dd825b3e5dc0f825d1819b1f4640ef40f8ab5b3e5dc0ceeedaef9a1f464014f29c88593e5dc0a0cc9ab3991f46409746825f593e5dc03444ba449a1f4640",-116.974274100,44.246937850)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.3,7.3,-4.5,9.4,0,6.4)
    s.roof_hip(-2.3,7.3,-4.5,9.4,6.4,9.6,4.6,over=0.35)
    s.walls(-1.0,5.0,-6.9,-2.5,0,6.4)
    s.roof_gable(-1.0,5.0,-6.9,-2.5,6.4,9.5,axis='v',over=0.35,gable='roof')  # east-front gabled extension, shingle gable
    s.box(-4.4,7.4,-6.9,-4.5,0,0.7,mat='trim')
    s.roof_hip(-4.4,7.4,-6.9,-4.5,3.5,4.35,1.1,over=0.22)
    s.column(-4.10,-6.65,0.7,3.5,0.13)
    s.column(-1.30,-6.65,0.7,3.5,0.13)
    s.column(1.50,-6.65,0.7,3.5,0.13)
    s.column(4.30,-6.65,0.7,3.5,0.13)
    s.column(7.10,-6.65,0.7,3.5,0.13)
    s.walls(-4.4,-1.0,-2.0,4.3,0,6.4)
    s.roof_gable(-4.4,-1.0,-2.0,4.3,6.4,9.0,axis='u',over=0.35,gable='roof')  # south gabled extension
    s.win(((-1.0,-6.9),(5.0,-6.9)),0.500,1.2,0.7,3.0,'door')
    s.win(((-1.0,-6.9),(5.0,-6.9)),0.133,1.4,1.1,3.0,'rect')
    s.win(((-1.0,-6.9),(5.0,-6.9)),0.500,1.1,4.2,6.1,'rect')
    s.win(((-2.3,-4.5),(7.3,-4.5)),0.865,1.1,4.2,6.1,'rect')
    s.win(((7.3,-4.5),(7.3,9.4)),0.324,1.2,1.1,3.0,'rect')
    s.win(((7.3,-4.5),(7.3,9.4)),0.612,1.1,4.2,6.1,'rect')
    s.win(((-4.4,4.3),(-4.4,-2.0)),0.476,1.2,1.1,3.0,'rect')
    s.win(((7.3,9.4),(-2.3,9.4)),0.500,1.1,4.2,6.1,'rect')
    s.band(-2.3,7.3,-4.5,9.4,6.15,6.4)
    s.chimney(4.5,6.0,7.4,10.0,0.85,mat='wall')
    s.steps(((-4.4,-6.9),(7.4,-6.9)),0.542,w=2.4,top=0.7,n=4)
    s.brackets(((-4.4,-6.7),(7.4,-6.7)),3.5,n=9)
    # stage-5 judge fix
    # third (north) gabled extension + wraparound porch between extensions
    s.walls(0.0,5.0,6.8,9.45,0,6.4); s.roof_gable(0.0,5.0,6.8,9.45,6.4,8.9,axis='v',over=0.3,gable='roof')
    s.box(5.0,7.4,-6.9,-2.0,0,0.7,mat='trim'); s.roof_hip(5.0,7.4,-6.9,-2.0,3.5,4.35,1.0,over=0.2)
    for v in (-6.4,-4.4,-2.4): s.column(7.15,v,0.7,3.5,0.13)
    s.win(((-1.0,-6.9),(5.0,-6.9)),0.5,0.95,7.15,8.1,'disc')  # sunburst/half-round gable light
    for u in (0.9,1.55,2.45,3.1): s.box(u-0.06,u+0.06,-7.02,-6.9,6.55,7.9,mat='trim')  # sunburst rays
    s.brackets(((-4.4,-6.75),(7.4,-6.75)),6.25,n=12)  # dentil eaves
    for tt in (0.18,0.5,0.82):
        s.win(((7.3,-4.5),(7.3,9.4)),tt,1.05,1.1,3.0,'rect'); s.win(((7.3,-4.5),(7.3,9.4)),tt,1.0,4.2,6.1,'rect')
        s.win(((-4.4,4.3),(-4.4,-2.0)),tt,1.0,4.2,6.1,'rect')
        s.win(((0.0,9.45),(5.0,9.45)),tt,1.0,1.1,3.0,'rect'); s.win(((0.0,9.45),(5.0,9.45)),tt,0.95,4.2,6.1,'rect')
    s.win(((-1.0,-6.9),(5.0,-6.9)),0.87,1.25,1.1,3.0,'rect'); s.win(((-1.0,-6.9),(5.0,-6.9)),0.87,1.0,4.2,6.1,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
