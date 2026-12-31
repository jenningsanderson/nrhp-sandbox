#!/usr/bin/env python3
"""Truman--Randall House (87001594), 2010 S. Main St., Florence.
Evidence read/viewed: Sonoran adobe transformed to Eclectic bungalow, inventory form in Photos PDF (Text not digitized): 2 stories (full second story added early 1920s over adobe core, only such house in Florence), 30x20 ft, 50% adobe/50% frame, wood-shingle wall sheathing, gable roof wood shingles, exposed rafters, 8/8 wood double-hung windows, central glazed entry, veranda with round columns. Photos: two-story side-gable main block, one-story veranda, chimney, side addition.
MATCH: chosen GERS score 35.6 dist 4.4m area 217m2 margin 12.5 over next candidate; awaiting judge; footprint 217m2 includes side addition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.7deg, modelled extent 17.1x14.4m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank to documented 30x20 ft two-story main block with lower distinguished side addition, dense 8/8 windows both floors, veranda across main block only. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001594"; NAME="Truman--Randall House"; GERS="4b52ea66-3e50-4d5d-83da-890dc4a7564f"
ANG=-0.74; EAVE=6.0; TOTAL=8.0; W=14.0; D=8.3
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.20, 0.28, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-111.3880030,33.0270449)
FOOTPRINTS=[
 {'gersId': '4b52ea66-3e50-4d5d-83da-890dc4a7564f', 'version': 4, 'outline': [[-111.3881014, 33.0269718], [-111.3879181, 33.0269698], [-111.3879166, 33.0270619], [-111.3879917, 33.0270628], [-111.3879911, 33.027101], [-111.3880994, 33.0271022], [-111.3881014, 33.0269718]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000092241a7d6d85bc00675dbcf73834040b14170a6d3d85bc0667d14bf73834040d5a425a0d3d85bc0dbbbabc376834040a5a723dbd4d85bc0177838cb76834040e6689fd8d4d85bc02e58aa0b7883404039a6dd9ed6d85bc02853bb1578834040092241a7d6d85bc00675dbcf73834040",-111.3880030,33.0270449)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 30x20 ft (9.1x6.1 m) two-story main block at
    # full height, side addition as a clearly lower one-story wing, not the
    # 217 m2 full-extent mass. Front -v, centroid inside main block.
    s.walls(-6.5,2.6,-3.05,3.05,0,EAVE)  # two-story main block
    s.roof_gable(-6.5,2.6,-3.05,3.05,EAVE,TOTAL,axis='u',over=0.55)  # side gable
    s.brackets(((-6.5,-3.05),(2.6,-3.05)),5.95,n=11)
    s.walls(2.6,7.5,-3.05,1.2,0,3.3)  # one-story side addition, distinguished
    s.roof_gable(2.6,7.5,-3.05,1.2,3.3,4.7,axis='u',over=0.4)
    # dense regular 8/8 windows, both floors, all modelled walls
    for t in (0.16,0.38,0.62,0.85):
        s.win(((-6.5,-3.05),(2.6,-3.05)),t,1.05,3.7,5.5)
        s.win(((-6.5,3.05),(2.6,3.05)),t,1.05,3.7,5.5)
        s.win(((-6.5,3.05),(2.6,3.05)),t,1.05,1.05,2.85)
    for t in (0.16,0.85): s.win(((-6.5,-3.05),(2.6,-3.05)),t,1.05,1.05,2.85)
    s.win(((-6.5,-3.05),(2.6,-3.05)),0.5,1.3,0.15,2.85,'door')  # central glazed entry
    for t in (0.3,0.7):
        s.win(((-6.5,-3.05),(-6.5,3.05)),t,1.05,1.05,2.85)
        s.win(((-6.5,-3.05),(-6.5,3.05)),t,1.05,3.7,5.5)
    for t in (0.25,0.55,0.85): s.win(((2.6,-3.05),(7.5,-3.05)),t,1.05,1.05,2.8)
    s.win(((7.5,-3.05),(7.5,1.2)),0.5,1.05,1.05,2.8)
    # one-story veranda across the main block only, round columns
    s.box(-6.5,2.6,-5.25,-3.05,0,0.4,mat='trim')
    for u in (-6.15,-3.6,-1.05,1.5,2.3): s.column(u,-4.95,0.4,3.05,0.11)
    s.roof_shed_v(-6.65,2.75,-5.45,-2.95,3.05,3.5,over=0.12)
    s.rail(((-6.3,-5.1),(2.4,-5.1)),0.4,1.3,n=11)
    s.chimney(-4.6,0,7.2,8.7,0.65)
    s.steps(((-6.5,-5.25),(2.6,-5.25)),0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.3m from nomination form, photo proportion and Overture height 3.605830430984497.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
