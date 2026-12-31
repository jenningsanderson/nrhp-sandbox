#!/usr/bin/env python3
"""Varian, B. S., House (82000382), 241 Main St., Weiser, Idaho.
Evidence read/viewed: Large one-and-a-half-story bungalow, cross and front-facing gables, completely square-shingle veneered, projecting gable eaves on large figure-four brackets, inset cross-facade front porch, open terrace right front with low shingled walls, entry/living porches right rear, band of five four-over-one living-room sashes in square bay into porch, gable triple twelve-over-one window with peaked lintel/window box, flanking square nine-light windows, tiny attic light, full-length side windows, brick exterior chimney east side with mantle windows, 36x54 ft perimeter. Photo view from north-northeast.
MATCH: Chosen candidate 0 score 39.4 (>=34) dist 0.6m area 129.5m2, margin 7.1; footprint 8.4x15.4m vs documented 11x16.5m (inset porch/terrace excluded). No duplicate GERS; this GERS appears as distant candidate for Kurtz house, not a claim.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 158deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000382"; NAME='Varian, B. S., House'; GERS="2c9a02e1-9f97-4fe6-a788-1e89dbe213b0"
ANG=158; EAVE=4.6; TOTAL=8.4
WALL=[0.38, 0.28, 0.20, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="shingle-wall"
ANCHOR=(-116.973085875,44.247050300)
FOOTPRINTS=[
 {'gersId': '2c9a02e1-9f97-4fe6-a788-1e89dbe213b0', 'version': 2, 'outline': [[-116.9730986, 44.2471289], [-116.9731712, 44.247], [-116.9730732, 44.2469717], [-116.9730005, 44.2471006], [-116.9730986, 44.2471289]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000023b2593f473e5dc0bfb277eba11f46402e5adb6f483e5dc0560e2db29d1f46404da7d0d4463e5dc0ce44c7c49c1f4640779fe3a3453e5dc037e911fea01f464023b2593f473e5dc0bfb277eba11f4640",-116.973085875,44.247050300)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.2,4.2,-7.7,7.7,0,4.6)
    s.roof_gable(-4.2,4.2,-7.7,7.7,4.6,8.4,axis='v',over=0.35)
    s.walls(-4.2,4.2,-2.0,5.0,0,4.6)
    s.roof_gable(-4.2,4.2,-2.0,5.0,4.6,7.4,axis='u',over=0.35)
    s.box(-4.2,1.5,-7.7,-5.6,0,0.8,mat='trim')
    s.roof_hip(-4.2,1.5,-7.7,-5.6,3.2,4.05,1.1,over=0.22)
    s.column(-3.90,-7.45,0.8,3.2,0.13)
    s.column(-1.35,-7.45,0.8,3.2,0.13)
    s.column(1.20,-7.45,0.8,3.2,0.13)
    s.box(1.5,4.2,-7.7,-5.6,0.0,0.8,mat='wall')
    s.win(((-4.2,-5.6),(4.2,-5.6)),0.321,2.8,1.0,2.9,'rect')
    s.win(((-4.2,-5.6),(4.2,-5.6)),0.833,1.1,0.8,2.9,'door')
    s.win(((-4.2,-7.7),(4.2,-7.7)),0.500,2.2,5.0,6.8,'rect')
    s.win(((-4.2,-7.7),(4.2,-7.7)),0.119,0.8,5.2,6.2,'rect')
    s.win(((-4.2,-7.7),(4.2,-7.7)),0.881,0.8,5.2,6.2,'rect')
    s.win(((4.2,-7.7),(4.2,7.7)),0.370,1.4,0.8,3.0,'rect')
    s.win(((4.2,-7.7),(4.2,7.7)),0.695,1.1,3.6,5.2,'rect')
    s.win(((-4.2,7.7),(-4.2,-7.7)),0.370,1.4,0.8,3.0,'rect')
    s.win(((-4.2,7.7),(-4.2,-7.7)),0.695,1.1,3.6,5.2,'rect')
    s.brackets(((-4.2,-7.5),(4.2,-7.5)),4.6,n=6)
    s.chimney(4.0,1.0,3.5,8.8,0.85,mat='wall')
    s.steps(((1.5,-7.7),(4.2,-7.7)),0.500,w=2.0,top=0.8,n=4)
    s.rail(((1.5,-7.6),(4.2,-7.6)),0.8,1.6,n=11)
    # stage-5 judge fix
    # inset cross-facade porch + open terrace read: five-sash bay, square posts, low shingled walls
    for u in (-2.55,-1.75,-0.95,-0.15,0.65): s.win(((-4.2,-5.6),(4.2,-5.6)),(u+4.2)/8.4,0.62,1.05,2.85,'rect')
    for u in (-4.0,-1.35,1.35,4.0): s.box(u-0.16,u+0.16,-7.72,-7.4,0.8,3.25,mat='wall')
    s.box(-4.2,-0.2,-7.8,-7.55,0.8,1.55,mat='wall'); s.box(2.3,4.2,-7.8,-7.55,0.8,1.55,mat='wall')  # terrace/porch low walls, gap at steps
    s.box(1.5,4.2,-7.8,-7.55,1.55,1.72,mat='trim')
    s.roof_shed_v(-4.4,4.4,-7.95,-5.4,3.25,4.15,over=0.15)  # porch/terrace roof plane tying inset front
    for u in (-0.85,0.0,0.85): s.win(((-4.2,-7.7),(4.2,-7.7)),(u+4.2)/8.4,0.72,5.0,6.8,'rect')  # triple gable sash
    s.win(((-4.2,-7.7),(4.2,-7.7)),0.5,0.55,7.35,7.9,'rect')  # tiny attic light
    for tt in (0.18,0.5,0.82):
        s.win(((4.2,-7.7),(4.2,7.7)),tt,1.05,0.8,3.0,'rect'); s.win(((-4.2,7.7),(-4.2,-7.7)),tt,1.05,0.8,3.0,'rect')
        s.win(((-4.2,7.7),(4.2,7.7)),tt,1.0,1.0,2.9,'rect')
    s.win(((-4.2,7.7),(4.2,7.7)),0.5,1.05,0.8,2.9,'door')
    for u in (-3.6,-1.8,0,1.8,3.6): s.box(u-0.13,u+0.13,-7.95,-7.65,3.9,4.65,mat='trim')  # figure-four brackets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.4m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
