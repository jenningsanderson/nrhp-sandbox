#!/usr/bin/env python3
"""Saum Schools (80001937), Co. Hwy. 23, Kelliher.
Evidence: 1912 two-story frame Consolidated School, essentially rectangular with slight principal-facade entrance projection/vestibule, hipped roof, centrally positioned fanlighted dormer, basket-weave frieze band above double entry doors; photo shows white clapboard, tall grouped side windows both floors, front stair, roof vent/cupola. 1903 log school (second contributing building, north) is not in chosen footprint and not modelled.
MATCH: GERS a7e5de27-9435-4b1b-b366-475fa9e788ef v1 score 21.2 dist 18.8m area 299.4m2 margin 21.2; anchor=footprint ring vertex-mean, never NRHP point. Held: identity_held assumptive nearest (score<34); log school not in footprint; awaiting judge.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="80001937"; NAME="Saum Schools"; GERS="a7e5de27-9435-4b1b-b366-475fa9e788ef"
ANG=0; EAVE=7.0; TOTAL=9.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.45, 0.47, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-94.67605805,47.97638359)
FOOTPRINTS=[{'gersId': 'a7e5de27-9435-4b1b-b366-475fa9e788ef', 'version': 1, 'outline': [[-94.6761626, 47.9764955], [-94.6761776, 47.9763661], [-94.6761391, 47.9763641], [-94.6761438, 47.976324], [-94.6759815, 47.9763156], [-94.6759762, 47.9763606], [-94.675949, 47.9763592], [-94.6759346, 47.9764836], [-94.6761626, 47.9764955]]}]
PTS_UV=[(-7.79, 12.37), (-8.91, -1.93), (-6.04, -2.15), (-6.39, -6.59), (5.7, -7.52), (6.1, -2.54), (8.13, -2.7), (9.2, 11.06)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d0717f3f46ab57c07898f6cdfdfc47406b92697e46ab57c027367a90f9fc47400083eedc45ab57c0863eb37ff9fc47402a19a5f045ab57c06326512ff8fc4740decce84743ab57c08d49dae8f7fc4740f5f7ad3143ab57c02d0d5762f9fc4740e43098bf42ab57c009939856f9fc4740084f328342ab57c0498a236afdfc4740d0717f3f46ab57c07898f6cdfdfc4740",-94.67605805,47.97638359)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.9,9.2,-2.7,12.4,0,EAVE); s.roof_hip(-8.9,9.2,-2.7,12.4,EAVE,TOTAL,5.5,over=.5)
    s.walls(-3.2,3.2,-7.5,-2.7,0,5.6); s.roof_hip(-3.2,3.2,-7.5,-2.7,5.6,6.7,1.8,over=.35)
    s.band(-8.9,9.2,-2.7,12.4,0,.8,mat='trim',off=.07)
    # Stage 2: openings/features
    F=((-3.2,-7.5),(3.2,-7.5)); E=((9.2,-2.7),(9.2,12.4)); W=((-8.9,12.4),(-8.9,-2.7)); B=((9.2,12.4),(-8.9,12.4))
    s.win(F,.5,1.7,.9,3.4,'door')
    for t in (.14,.86): s.win(F,t,.95,1.4,3.6); s.win(F,t,.95,4.4,6.5)
    for t in (.1,.25,.4,.55,.7,.85):
        s.win(E,t,.95,1.2,3.7); s.win(E,t,.95,4.3,6.7)
        s.win(W,t,.95,1.2,3.7); s.win(W,t,.95,4.3,6.7)
    for t in (.25,.5,.75): s.win(B,t,1.0,1.4,3.7); s.win(B,t,1.0,4.3,6.7)
    # Stage 3: materials/refinement
    s.dormer(0,-2.2,'S',7.0,w=3.4,h=1.7,depth=2.2)
    s.win(((-1.7,-2.2),(1.7,-2.2)),.5,1.1,7.55,8.35,'disc')
    s.box(-2.2,2.2,-7.62,-7.45,3.65,4.25,mat='accent')
    s.steps(F,.5,w=2.4,top=.9,n=4)
    s.cyl(0,5,1.05,9.0,10.15,mat='trim'); s.cone(0,5,1.35,10.15,11.0)
    s.band(-8.9,9.2,-2.7,12.4,6.65,7.0,mat='trim',off=.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
