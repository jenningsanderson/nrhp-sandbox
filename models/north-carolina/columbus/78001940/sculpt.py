#!/usr/bin/env python3
"""Powell House (78001940), Main and Orange Sts., Fair Bluff.
Evidence: Powell House / Wooten-Powell / The Trading Post, ca.1803 original two equal rooms, vernacular Federal, rambling one-story frame building with several mid-to-late 19th-century additions in stages, east side of Main St at Orange St corner, Fair Bluff. Two contributing buildings in listing; matched footprint modelled only.
MATCH: Chosen candidate 0: score 29.7, dist 10.3 m, area 212.8 m2, ML height 4.83 m; irregular L-shaped ML outline (16.2x6.4 m bar + 12.3x8.8 m wing in footprint frame) matches 'rambling one-story with staged additions'. Nearest <=25 m assumptive, identity_held: candidate 1 (241.9 m2 plain rectangle, 13.0 m, ML height 2.57 m) is a close alternative and could be the second contributing building or a store; shape/height convergence favours candidate 0.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 22.1deg from east, computed from footprint outline axes.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001940"; NAME="Powell House"; GERS="8046c393-2208-4cc5-964c-0db4163f7542"
ANG=22.1; EAVE=3.3; TOTAL=5.1
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.43, 0.45, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-79.04066665,34.31192265)
FOOTPRINTS=[
 {"gersId": "8046c393-2208-4cc5-964c-0db4163f7542", "version": 4, "outline": [[-79.0406349, 34.3119253], [-79.0406715, 34.3119993], [-79.0407956, 34.3119574], [-79.0407326, 34.3118302], [-79.0405695, 34.3118853], [-79.0405958, 34.3119384], [-79.0406349, 34.3119253]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e1a41fc399c253c0c225112bed2741404698a25c9ac253c0fcefd297ef27414086f425659cc253c0625f5738ee2741406338e85c9bc253c0dc734f0dea274140c4edd0b098c253c034cd85dbeb274140b856201f99c253c0ec2ef598ed274140e1a41fc399c253c0c225112bed274140",-79.04066665,34.31192265)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: rambling L massing exactly as ML footprint frame (u 22.1deg)
    s.walls(-9.5,6.7,-7.2,-0.8,0,EAVE)
    s.roof_gable(-9.5,6.7,-7.2,-0.8,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(-9.5,2.8,-0.8,8.0,0,3.1)
    s.roof_gable(-9.5,2.8,-0.8,8.0,3.1,4.9,axis='u',over=0.3)
    # STAGE2
    F=((6.7,-7.2),(-9.5,-7.2)); E=((6.7,-7.2),(6.7,-0.8)); W=((-9.5,8.0),(-9.5,-7.2))
    N=((-9.5,8.0),(2.8,8.0)); NE=((2.8,8.0),(2.8,-0.8)); step=((6.7,-0.8),(2.8,-0.8))
    s.win(F,0.5,1.1,0.15,2.45,'door')
    for t in (0.12,0.3,0.7,0.88):
        s.win(F,t,0.9,0.95,2.55)
    for t in (0.25,0.55,0.85):
        s.win(W,t,0.9,0.95,2.55); s.win(N,t,0.9,0.95,2.45)
    s.win(E,0.5,0.9,0.95,2.55); s.win(NE,0.5,0.9,0.95,2.45); s.win(step,0.5,0.9,0.95,2.55)
    # STAGE3
    for u in (-7.5,4.5):  # brick chimneys (inferred, flagged)
        s.chimney(u,-4.0,4.2,5.7,0.75,mat='accent')
    s.chimney(-3.4,3.6,4.0,5.4,0.75,mat='accent')
    for u in (-6.5,-3.5,-0.5,2.5):  # front shed porch posts (inferred)
        s.column(u,-8.15,0,2.7,0.09)
    s.box(-7.2,3.2,-8.45,-7.2,2.7,2.92,mat='roof')
    s.band(-9.5,6.7,-7.2,-0.8,0,0.45,mat='accent',off=0.06)
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.1m from storey count + photo/nomination proportion; Overture ML height 4.833502292633057 noted in README.",photo_credit="NRHP nomination (not digitized at NPS; NC HPO extract)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
