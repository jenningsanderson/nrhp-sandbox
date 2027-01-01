#!/usr/bin/env python3
"""Leuthold, Jacob, Jr., House (82002943), 108 2nd Ave., NW, Kasson.
Evidence: Large three-story wood-frame Queen Anne house with Colonial Revival details, hip roof and cross gables, tall red-brick chimney on south facade, one-story stone porch across west (front) facade terminating in round corner projection (paired Tuscan columns/balustrade removed), large gabled front dormer with balustraded balcony, 1-over-1 sash, Palladian window in south gable, large round-arch stair window north; photo shows wraparound porch/balcony, dormers, light siding.
MATCH: GERS aa819f40-c281-4b32-9150-1e997b8746ee v1 score 36.2 dist 3.8m area 162.3m2 margin 20.8; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002943"; NAME="Leuthold, Jacob, Jr., House"; GERS="aa819f40-c281-4b32-9150-1e997b8746ee"
ANG=0; EAVE=8.4; TOTAL=11.4
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.35, 0.34, 0.36, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-92.75035865,44.03103606)
FOOTPRINTS=[{'gersId': 'aa819f40-c281-4b32-9150-1e997b8746ee', 'version': 1, 'outline': [[-92.7502591, 44.0311085], [-92.7504337, 44.0311122], [-92.7504379, 44.031008], [-92.7503825, 44.0310068], [-92.7503817, 44.031028], [-92.7503548, 44.0310274], [-92.7503559, 44.0309998], [-92.7502636, 44.0309978], [-92.7502591, 44.0311085]]}]
PTS_UV=[(7.97, 8.01), (-6.01, 8.42), (-6.34, -3.1), (-1.91, -3.23), (-1.84, -0.89), (0.31, -0.96), (0.22, -4.01), (7.61, -4.23)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b081be3e043057c05610035dfb0346403ed4111b073057c0d9c00c7cfb034640738baf2c073057c00af5f411f8034640683f5244063057c010fae307f80346401541f740063057c051a1bab9f8034640629923d0053057c0d423b2b4f803464015b7c0d4053057c05d972bcdf703464045589e51043057c0bd9f64bcf7034640b081be3e043057c05610035dfb034640",-92.75035865,44.03103606)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.prism(PTS_UV,0,EAVE,mat='wall')
    s.roof_hip(-6.3,8,-4.2,8.4,EAVE,TOTAL,4.5,over=.55)
    s.walls(2.5,8,-1,8.4,0,EAVE); s.roof_gable(2.5,8,-1,8.4,EAVE,10.9,axis='v',over=.45)
    # Stage 2: openings/features
    F=((-6.3,-3.1),(-6.3,8.4)); E=((8,8),(7.6,-4.2)); Sf=((-6.3,-3.1),(7.6,-4.2)); N=((8,8),(-6,8.4))
    s.win(F,.45,1.25,.35,3.0,'door')
    for t in (.15,.7,.9):
        for h0,h1 in ((1.2,3.2),(4.0,6.1),(6.7,8.1)): s.win(F,t,1.0,h0,h1)
    for t in (.2,.45,.7,.9):
        for h0,h1 in ((1.2,3.2),(4.0,6.1)): s.win(E,t,1.0,h0,h1); s.win(N,t,1.0,h0,h1)
    for t in (.25,.55,.85):
        s.win(Sf,t,1.05,1.2,3.2); s.win(Sf,t,1.05,4.0,6.1)
    s.win(Sf,.55,1.5,7.0,8.6,'arch'); s.win(N,.5,1.4,3.6,6.4,'arch')
    # Stage 3: materials/refinement
    s.box(-8.5,-6.3,-3.1,7.6,3.35,3.62,mat='trim')
    s.cyl(-6.9,7.7,1.9,0,3.35,mat='trim'); s.cyl(-6.9,7.7,2.05,3.35,3.62,mat='trim')
    for v in (-2.6,.5,3.6,6.8): s.column(-8.25,v,0,3.35,.14)
    s.rail(((-8.5,-3.1),(-8.5,7.6)),3.62,4.5,n=16)
    s.dormer(-5.4,2.2,'W',8.3,w=3.2,h=1.9,depth=2.4)
    s.rail(((-7.9,.7),(-7.9,3.7)),8.35,9.15,n=7)
    s.chimney(3.5,-3.9,6.5,11.9,.95,mat='accent')
    s.band(-6.3,8,-4.2,8.4,8.0,8.4,mat='trim',off=.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 11.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
