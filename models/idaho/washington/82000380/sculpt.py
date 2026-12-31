#!/usr/bin/env python3
"""Sommer, Morris, House (82000380), 548 W. 2nd St., Weiser, Idaho.
Evidence read/viewed: Frame L-plan Queen Anne house, two primary two-story gabled wings facing streets at corner lot, inset entry/stair-hall between approached through porch with long flared roof flowing from truncated hip, shallow one-story ell rear of wraparound porch, east wing outset upper story over curved bay, screened porch south rear, subsidiary rear gables, triangular gable lights, return eaves, shaped-shingle upper bands, shiplap first story, grouped double-hung sash (three in side ell, four in front bay, sidelights at door), blocky Doric porch posts. Photo view from northeast.
MATCH: Chosen candidate 0 score 35.4 (>=34) dist 4.6m area 174.7m2 L-shaped 13-vertex outline matching L-plan, margin 2.7 over smaller candidate 1 flagged close. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 158deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000380"; NAME='Sommer, Morris, House'; GERS="9e116b4d-139f-461c-bfdd-68c351380d66"
ANG=158; EAVE=6.2; TOTAL=9.4
WALL=[0.85, 0.82, 0.76, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.972251315,44.247777869)
FOOTPRINTS=[
 {'gersId': '9e116b4d-139f-461c-bfdd-68c351380d66', 'version': 2, 'outline': [[-116.97215, 44.2477716], [-116.9721681, 44.2477769], [-116.9721457, 44.2478159], [-116.972259, 44.2478492], [-116.9722707, 44.2478287], [-116.972331, 44.2478465], [-116.9723672, 44.2477832], [-116.9723149, 44.2477678], [-116.9723071, 44.2477655], [-116.9723253, 44.2477337], [-116.9722354, 44.2477073], [-116.9722172, 44.2477391], [-116.9721755, 44.2477269], [-116.97215, 44.2477716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000009c33a2b4373e5dc05570d3fab61f4640baed8c00383e5dc0251a4927b71f46409c1c99a2373e5dc0e3f6706eb81f4640770fd07d393e5dc07d2bc885b91f4640fad6e2ae393e5dc04ec1d0d9b81f4640c478cdab3a3e5dc0cbf6216fb91f4640ffeca2433b3e5dc0c63f225cb71f4640773a46683a3e5dc03d00f3dab61f4640ca0a8f473a3e5dc0dec9a7c7b61f4640b224e5933a3e5dc0fccee5bcb51f4640ddc0d31a393e5dc0803d70dfb41f4640f5a67dce383e5dc0613832eab51f46403d9e961f383e5dc074ebda83b51f46409c33a2b4373e5dc05570d3fab61f4640",-116.972251315,44.247777869)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.8,-1.0,-7.1,3.0,0,3.5,mat='wall'); s.walls(-7.8,-1.0,-7.1,3.0,3.5,6.2,mat='roof')  # shiplap/shingle
    s.roof_gable(-7.8,-1.0,-7.1,3.0,6.2,9.4,axis='v',over=0.35)
    s.walls(1.0,8.8,-4.7,6.8,0,3.5,mat='wall'); s.walls(1.0,8.8,-4.7,6.8,3.5,6.2,mat='roof')
    s.roof_gable(1.0,8.8,-4.7,6.8,6.2,9.2,axis='u',over=0.35)
    s.walls(-2.5,3.5,-5.0,3.0,0,3.5,mat='wall'); s.walls(-2.5,3.5,-5.0,3.0,3.5,6.2,mat='roof')
    s.roof_hip(-2.5,3.5,-5.0,3.0,6.2,8.2,2.2,over=0.35)
    s.box(-3.5,4.5,-7.1,-4.8,0,0.6,mat='trim')
    s.roof_hip(-3.5,4.5,-7.1,-4.8,3.4,4.25,1.1,over=0.22)
    s.column(-3.20,-6.85,0.6,3.4,0.13)
    s.column(-0.73,-6.85,0.6,3.4,0.13)
    s.column(1.73,-6.85,0.6,3.4,0.13)
    s.column(4.20,-6.85,0.6,3.4,0.13)
    s.win(((-7.8,-7.1),(-1.0,-7.1)),0.500,1.4,1.1,3.0,'rect')
    s.win(((-7.8,-7.1),(-1.0,-7.1)),0.500,1.1,4.2,6.0,'rect')
    s.win(((-2.5,-5.0),(3.5,-5.0)),0.500,1.2,0.6,3.0,'door')
    s.win(((8.8,-4.7),(8.8,6.8)),0.322,2.2,1.1,3.0,'rect')
    s.win(((8.8,-4.7),(8.8,6.8)),0.322,1.1,4.2,6.0,'rect')
    s.win(((8.8,-4.7),(8.8,6.8)),0.713,1.1,4.2,6.0,'rect')
    s.win(((-7.8,3.0),(-7.8,-7.1)),0.505,1.2,1.1,3.0,'rect')
    s.win(((-7.8,3.0),(-7.8,-7.1)),0.505,1.0,4.2,6.0,'rect')
    s.win(((8.8,6.8),(1.0,6.8)),0.449,1.1,4.2,6.0,'rect')
    s.band(-7.8,-1.0,-7.1,3.0,3.5,3.8,mat='roof',off=0.14)  # per-wing bands, no floating L band
    s.band(1.0,8.8,-4.7,6.8,3.5,3.8,mat='roof',off=0.14)
    s.band(-2.5,3.5,-5.0,3.0,3.5,3.8,mat='roof',off=0.14)
    s.chimney(0.5,4.5,7.0,9.8,0.8,mat='wall')
    s.steps(((-3.5,-7.1),(4.5,-7.1)),0.500,w=2.2,top=0.6,n=4)
    s.brackets(((-3.5,-6.9),(4.5,-6.9)),3.4,n=6)
    # stage-5 judge fix
    # curved bay under outset upper storey, east wing front; grouped sash
    s.cyl(4.9,-4.7,2.05,0,3.5,mat='wall',seg=16); s.cyl(4.9,-4.7,2.15,3.5,6.2,mat='roof',seg=16)
    for tt in (0.2,0.42,0.58,0.8): s.win(((2.9,-6.72),(6.9,-6.72)),tt,0.72,1.1,3.0,'rect')
    s.roof_shed_v(-3.9,4.9,-7.5,-4.6,3.15,4.35,over=0.2)  # long flared porch roof flowing to entry
    for u in (-3.2,0.5,4.2): s.box(u-0.17,u+0.17,-7.05,-6.7,0.6,3.3,mat='trim')  # blocky Doric posts
    for tt in (0.25,0.5,0.75): s.win(((8.8,-4.7),(8.8,6.8)),tt,0.85,1.1,3.0,'rect')  # grouped side sash
    for tt in (0.2,0.5,0.8):
        s.win(((-7.8,3.0),(-1.0,3.0)),tt,1.0,1.1,3.0,'rect'); s.win(((-7.8,3.0),(-1.0,3.0)),tt,0.95,4.2,6.0,'rect')
        s.win(((1.0,6.8),(8.8,6.8)),tt,1.0,1.1,3.0,'rect')
    s.win(((-7.8,-7.1),(-1.0,-7.1)),0.5,0.75,7.3,8.1,'disc'); s.win(((8.8,-4.7),(8.8,6.8)),0.5,1.0,4.2,6.0,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
