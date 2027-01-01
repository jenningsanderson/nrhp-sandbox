#!/usr/bin/env python3
"""Eureka Hotel (82002941), 101 3rd Ave. SW, Kasson.
Evidence: 1894 two-story rectangular orange-brick hotel approx 45x35 ft, cross-gable roof, east-west axis, north side originally primary facade fronting rail line, ornamental fretwork in north gable, east-end main entrance sheltered by small wood-frame porch, small one-story stuccoed addition on southwest corner; photos show segmental-arch windows both floors, white stucco addition, gabled dormer/cross gable.
MATCH: GERS eb299fec-2b7a-468a-b300-0b24e7250bd9 v2 score 34.5 dist 5.5m area 188.9m2 margin 7.4; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002941"; NAME="Eureka Hotel"; GERS="eb299fec-2b7a-468a-b300-0b24e7250bd9"
ANG=0; EAVE=6.4; TOTAL=9.2
WALL=[0.62, 0.35, 0.22, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-92.75221243,44.02835130)
FOOTPRINTS=[{'gersId': 'eb299fec-2b7a-468a-b300-0b24e7250bd9', 'version': 2, 'outline': [[-92.7521309, 44.0284158], [-92.752339, 44.0284165], [-92.7523397, 44.0283121], [-92.7521668, 44.0283115], [-92.7521667, 44.028326], [-92.7521315, 44.0283259], [-92.7521309, 44.0284158]]}]
PTS_UV=[(6.53, 7.13), (-10.13, 7.21), (-10.19, -4.33), (3.65, -4.4), (3.66, -2.8), (6.48, -2.81)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e873a4e9223057c047d80121a303464058207a52263057c05915e126a3034640e0be6955263057c061ca1bbb9f034640c4c83780233057c0e44c13b69f034640fa68cc7f233057c031d0b52fa0034640a7b228ec223057c09c10df2ea0034640e873a4e9223057c047d80121a3034640",-92.75221243,44.02835130)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10.2,6.5,-4.4,7.2,0,EAVE); s.roof_gable(-10.2,6.5,-4.4,7.2,EAVE,TOTAL,axis='u',over=.45)
    s.walls(1.2,6.5,-2.8,7.2,0,EAVE); s.roof_gable(1.2,6.5,-2.8,7.2,EAVE,8.8,axis='v',over=.4)
    s.box(-10.2,-4.5,-7.2,-4.4,0,3.1,mat='trim'); s.box(-10.35,-4.35,-7.35,-4.3,3.1,3.4,mat='roof')
    # Stage 2: openings/features
    N=((-10.2,7.2),(6.5,7.2)); Sf=((6.5,-4.4),(-10.2,-4.4)); E=((6.5,-4.4),(6.5,7.2)); W=((-10.2,7.2),(-10.2,-4.4))
    for t in (.12,.3,.48,.66,.84):
        s.win(N,t,1.05,1.15,3.35,'arch'); s.win(N,t,1.05,4.2,6.0,'arch')
        s.win(Sf,t,1.05,1.15,3.35,'arch'); s.win(Sf,t,1.05,4.2,6.0,'arch')
    s.win(E,.5,1.25,.25,3.0,'door')
    for t in (.18,.82): s.win(E,t,1.0,1.2,3.3,'arch'); s.win(E,t,1.0,4.2,6.0,'arch')
    for t in (.3,.7): s.win(W,t,1.0,1.2,3.3,'arch'); s.win(W,t,1.0,4.2,6.0,'arch')
    s.win(N,.66,.8,7.3,8.3,'disc')
    # Stage 3: materials/refinement
    s.box(6.5,8.3,-.6,2.4,3.15,3.42,mat='trim')
    s.roof_gable(6.4,8.45,-.75,2.55,3.42,4.35,axis='u',over=.15)
    for v in (-.3,2.1): s.column(8.05,v,0,3.15,.12)
    s.band(-10.2,6.5,-4.4,7.2,6.05,6.4,mat='trim',off=.08)
    s.chimney(-6,1.4,7.8,9.8,.75)
    s.steps(E,.5,w=1.9,top=.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
