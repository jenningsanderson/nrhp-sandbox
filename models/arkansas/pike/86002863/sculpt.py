#!/usr/bin/env python3
"""Pike County Courthouse (86002863), Courthouse Sq., Murfreesboro.
Evidence: 1931-32 three-story Art Deco Pike County Courthouse, brick/limestone, cross plan wings projecting at four angles, north full-height entrance projection limestone frontispiece double windows/doors, limestone band Greek key/shield between first/second floors, corner pilasters limestone caps, windows between pilasters each story (orig 6/6, replaced 1/1), east/west two bays, rear side bays two windows/story, south four bays, square inner SE/SW towers limestone caps, limestone parapet roof rising to point over entrance inverted palmette. Section 7 read, photos viewed (Photos PDF placeholder).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 369.4m2, margin 65; cross-plan outline with north projection. Identity confident.
Frame: u at 0deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="86002863"; NAME="Pike County Courthouse"; GERS="6f7524c8-84e9-48be-9c9b-7549bbeb5d0e"
ANG=0; EAVE=10.2; TOTAL=11.4
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-93.69003880833333, 34.06219553333333)
FOOTPRINTS=[{'gersId': '6f7524c8-84e9-48be-9c9b-7549bbeb5d0e', 'version': 4, 'outline': [[-93.690088, 34.0622444], [-93.6901759, 34.0622452], [-93.6901771, 34.0621627], [-93.6901105, 34.0621621], [-93.6901115, 34.0620901], [-93.6899735, 34.0620887], [-93.6899725, 34.0621567], [-93.6899107, 34.0621561], [-93.6899095, 34.0622368], [-93.6899749, 34.0622375], [-93.6899742, 34.0622825], [-93.6900874, 34.0622836], [-93.690088, 34.0622444]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000002cd7db662a6c57c0f82ddf9ff707414031bf89d72b6c57c09f2a95a6f7074140ae3c92dc2b6c57c0fac385f2f407414014083bc52a6c57c07d467dedf4074140fcc56cc92a6c57c0e3738291f2074140d3669c86286c57c0bff9c385f2074140eba86a82286c57c018dd30c0f4074140456a357f276c57c09b5f28bbf4074140c8ec2c7a276c57c0c94d1e60f7074140e5a37b8c286c57c0db8afd65f70741405c058c89286c57c07b4e7adff80741406d9857642a6c57c0e089b4e8f80741402cd7db662a6c57c0f82ddf9ff7074140",-93.69003880833333,34.06219553333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.8,11.9,-4.4,5.5,0,10.2); s.box(-13,12,-4.6,5.7,10.2,10.9,mat='accent')
    s.walls(-6.7,6.1,-11.8,9.7,0,10.2); s.box(-6.9,6.3,-12,9.9,10.2,10.9,mat='accent')
    s.pyramid(-0.3,7.5,3.4,2.6,10.9,11.4,mat='accent')
    # Stage 2: openings/features
    F=((-4.5,9.7),(6,9.7)); s.win(F,0.5,2.0,0.2,3.0,'door')
    for z in (4.2,7.4):
        for t in (0.35,0.65): s.win(F,t,1.5,z,z+2.2)
    for seg,ts in [(((-12.8,5.5),(-4.5,5.5)),(0.3,0.7)),(((6,5.5),(11.9,5.5)),(0.3,0.7)),
                   (((-12.8,-4.4),(-6.7,-4.4)),(0.5,)),(((6.1,-4.4),(11.9,-4.4)),(0.5,)),
                   (((-6.7,-11.8),(6.1,-11.8)),(0.15,0.38,0.62,0.85)),
                   (((-12.8,5.5),(-12.8,-4.4)),(0.3,0.7)),(((11.9,-4.4),(11.9,5.5)),(0.3,0.7))]:
        for t in ts:
            for z in (1.0,4.2,7.4): s.win(seg,t,1.15,z,z+2.1)
    # Stage 3: materials/refinement
    s.band(-12.8,11.9,-4.4,5.5,3.45,3.85,mat='accent',off=0.14); s.band(-6.7,6.1,-11.8,9.7,3.45,3.85,mat='accent',off=0.14)
    for u,v in ((-12.6,5.3),(11.7,5.3),(-12.6,-4.2),(11.7,-4.2),(-6.5,-11.6),(5.9,-11.6)):
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,10.9,mat='accent')
    s.steps(((-4.5,9.7),(6,9.7)),0.5,w=3.2,top=0.45,n=3)
    s.win(((-4.5,9.75),(6,9.75)),0.5,0.8,9.2,10.0,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.4m from nomination form, photo proportion and footprint scale; Overture height 8.542131423950195 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
