#!/usr/bin/env python3
"""Carlson, Ole, House (82002944), Hwy. 15, Kasson.
Evidence: 1880 large two-story almost-square brick farmhouse, symmetrical, hip roof with roof deck (balustrade missing), projecting central gabled pavilion, small one-story brick summer-kitchen addition west/rear, Italianate 2-over-2 sash in tall openings with keystone segmental-arch hoods, hooded double front entrance; photos show four-bay side elevation, stone foundation, two chimneys, bracketed eaves.
MATCH: GERS 8bd21f7d-b7fe-4f1a-87e5-ea08b303bef5 v4 score 37.8 dist 2.2m area 163.0m2 margin 37.8; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge; rear addition outside footprint not modelled.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002944"; NAME="Carlson, Ole, House"; GERS="8bd21f7d-b7fe-4f1a-87e5-ea08b303bef5"
ANG=0; EAVE=7.0; TOTAL=9.3
WALL=[0.56, 0.31, 0.23, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.84, 0.78, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-92.69784900,43.95422250)
FOOTPRINTS=[{'gersId': '8bd21f7d-b7fe-4f1a-87e5-ea08b303bef5', 'version': 4, 'outline': [[-92.697921, 43.954286], [-92.697921, 43.954159], [-92.697777, 43.954159], [-92.697777, 43.954286], [-92.697921, 43.954286]]}]
PTS_UV=[(-5.77, 7.02), (-5.77, -7.02), (5.77, -7.02), (5.77, 7.02)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000438cd7bcaa2c57c0ed832c0b26fa4540438cd7bcaa2c57c08f17d2e121fa4540aab9dc60a82c57c08f17d2e121fa4540aab9dc60a82c57c0ed832c0b26fa4540438cd7bcaa2c57c0ed832c0b26fa4540",-92.69784900,43.95422250)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.8,5.8,-7,7,0,EAVE); s.roof_hip(-5.8,5.8,-7,7,EAVE,TOTAL,4.2,over=.6)
    s.walls(5.0,6.7,-2.1,2.1,0,6.6); s.roof_gable(5.0,6.7,-2.1,2.1,6.6,8.6,axis='u',over=.4)
    s.band(-5.8,5.8,-7,7,0,.75,mat='trim',off=.08)
    # Stage 2: openings/features
    F=((6.7,-2.1),(6.7,2.1)); Sf=((-5.8,-7),(5.8,-7)); N=((5.8,7),(-5.8,7)); W=((-5.8,7),(-5.8,-7))
    s.win(F,.5,1.5,.55,3.15,'door'); s.win(F,.5,1.25,4.1,6.2,'arch')
    for seg in (Sf,N):
        for t in (.14,.38,.62,.86):
            s.win(seg,t,1.05,1.25,3.55,'arch'); s.win(seg,t,1.05,4.35,6.45,'arch')
    for t in (.3,.7):
        s.win(W,t,1.0,1.25,3.5,'arch'); s.win(W,t,1.0,4.35,6.4,'arch')
    # Stage 3: materials/refinement
    s.box(6.55,7.45,-1.25,1.25,3.3,3.58,mat='trim')
    for v in (-1.05,1.05): s.column(7.25,v,.55,3.3,.11)
    s.steps(F,.5,w=2.1,top=.55,n=3)
    s.brackets(Sf,6.95,n=10); s.brackets(N,6.95,n=10)
    s.band(-5.8,5.8,-7,7,6.6,7.0,mat='trim',off=.09)
    s.box(-2.4,2.4,-2.4,2.4,8.95,9.25,mat='roof')
    s.chimney(-2.8,0,8.0,10.1,.8); s.chimney(2.8,0,8.0,10.1,.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.3m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
