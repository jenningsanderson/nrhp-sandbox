#!/usr/bin/env python3
"""Dow Academy (82001675), Dow Ave., Franconia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1903 two-story Georgian Revival wood academy on brick basement; symmetrical seven-bay facade, pedimented central bay, recessed arched entrance, Palladian window above, paired Scamozzi Ionic columns, 9/1 sash, corner pilasters, full entablature, side/back seven bays, domed bell towers over side center bays, central domed cupola with lantern, four clocks and columned louvers on octagonal drum. Photo 1 viewed.
MATCH: Chosen 935d9e30 v2 score32.0 dist8.0m area519.2. Rejected 86e52581 255m2 26.6m behind (former Advent Church scale/position) and distant ML fragments. Identity: assumptive identity_held: nearest 8.0m, score 32.0, 519m2 26.2x19.6m academy-scale; no name/address in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 160.6deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="82001675"; NAME='Dow Academy'; GERS="935d9e30-553e-4852-8aed-3f2c2d31d4fa"
ANG=160.6; EAVE=8.2; TOTAL=13.8
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.25, 0.28, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-71.747383375, 44.225663374999996)
FOOTPRINTS=[
 {'gersId': '935d9e30-553e-4852-8aed-3f2c2d31d4fa', 'version': 2, 'outline': [[-71.747187, 44.2257075], [-71.7474966, 44.2257865], [-71.7475798, 44.2256193], [-71.7472701, 44.2255402], [-71.747187, 44.2257075]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c43f6ce9d1ef51c0207bbdfbe31c4640c2b7fafbd6ef51c06cb07092e61c46409d09f258d8ef51c0576cdd17e11c4640d531f845d3ef51c076775380de1c4640c43f6ce9d1ef51c0207bbdfbe31c4640",-71.747383375,44.225663374999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13.1,13.1,-9.8,9.8,0,8.2); s.roof_hip(-13.1,13.1,-9.8,9.8,8.2,10.0,5.0,over=.45)
    s.walls(-3.4,3.4,9.8,10.5,0,8.6); s.roof_gable(-3.4,3.4,8.6,10.7,8.6,10.3,axis='v',over=.3)
    s.box(-3.2,3.2,-3.2,3.2,9.4,10.4,mat='trim'); s.cyl(0,0,2.5,10.4,12.2,mat='wall',seg=8)
    for r,z0,z1 in ((2.9,12.2,12.55),(2.72,12.55,12.95),(2.35,12.95,13.3),(1.8,13.3,13.58),(1.05,13.58,13.8)): s.cyl(0,0,r,z0,z1,seg=16)  # stage6: stepped dome profile, not a cone
    for sg in (-1,1):  # side domed towers seated on roof over side centre bays (was floating at eave edge)
     cx=12.25*sg
     s.box(cx-1.3,cx+1.3,-1.3,1.3,7.85,9.35,mat='trim')  # plinth rooted through eave/roof slope
     s.cyl(cx,0,1.08,9.35,10.65,mat='trim',seg=8)
     for r,z0,z1 in ((1.38,10.65,10.92),(1.28,10.92,11.2),(1.05,11.2,11.46),(.72,11.46,11.68),(.34,11.68,11.9)): s.cyl(cx,0,r,z0,z1,seg=16)  # stage6: true domed profile (was cone)
     s.cyl(cx,0,.09,11.9,12.3,mat='accent',seg=8)
     s.win(((cx-1.1,1.12),(cx+1.1,1.12)),.5,.8,9.65,10.45,'arch'); s.win(((cx+1.1,-1.12),(cx-1.1,-1.12)),.5,.8,9.65,10.45,'arch')  # bell-tower arched openings

    F=((-13.1,10.5),(13.1,10.5))
    for u in (-10.5,-7.8,-5.1,5.1,7.8,10.5):
     s.win(((-13.1,9.8),(13.1,9.8)),(u+13.1)/26.2,1.15,1.7,4.0); s.win(((-13.1,9.8),(13.1,9.8)),(u+13.1)/26.2,1.15,5.0,7.3)
     s.win(((-13.1,9.8),(13.1,9.8)),(u+13.1)/26.2,.95,.25,1.05)
    s.win(F,.5,2.2,4.9,7.6,'arch'); s.win(F,.5,2.4,.7,4.2,'arch')
    for sd in (-13.1,13.1):
     seg=((sd,-9.8),(sd,9.8))
     for t in (.18,.38,.5,.62,.82): s.win(seg,t,1.05,1.7,4.0); s.win(seg,t,1.05,5.0,7.3)
    for u in (-9,-6,-3,0,3,6,9): s.win(((13.1,-9.8),(-13.1,-9.8)),(u+13.1)/26.2,1.05,1.7,4.0); s.win(((13.1,-9.8),(-13.1,-9.8)),(u+13.1)/26.2,1.05,5.0,7.3)

    s.band(-13.1,13.1,-9.8,9.8,0,1.25,mat='accent',off=.07); s.band(-13.1,13.1,-9.8,9.8,7.55,8.2,mat='trim',off=.12)
    for u in (-3.0,-2.35,2.35,3.0): s.column(u,10.65,.7,8.55,.24)
    for u in (-12.7,12.7): s.box(u-.35,u+.35,9.75,10.05,1.2,7.6,mat='trim')
    s.steps(((-13.1,10.5),(13.1,10.5)),.5,w=3.0,top=.75,n=5)
    for seg in (((-2.5,2.62),(2.5,2.62)),((2.5,-2.62),(-2.5,-2.62)),((2.62,-2.5),(2.62,2.5)),((-2.62,2.5),(-2.62,-2.5))):
     s.win(seg,.5,1.35,10.7,11.9,'disc')  # four documented clocks, regular
    for u in (-1.5,0,1.5):
     s.box(u-.16,u+.16,2.38,2.58,10.5,12.1,mat='accent'); s.box(u-.16,u+.16,-2.58,-2.38,10.5,12.1,mat='accent')
     s.box(2.38,2.58,u-.16,u+.16,10.5,12.1,mat='accent'); s.box(-2.58,-2.38,u-.16,u+.16,10.5,12.1,mat='accent')
    # stage6: clock hands + horizontal louver slats on all four cupola faces (was token discs/boxes)
    for z in (10.75,11.0,11.25,11.5,11.75):
     s.box(-1.85,1.85,2.5,2.62,z,z+.09,mat='trim'); s.box(-1.85,1.85,-2.62,-2.5,z,z+.09,mat='trim')
     s.box(2.5,2.62,-1.85,1.85,z,z+.09,mat='trim'); s.box(-2.62,-2.5,-1.85,1.85,z,z+.09,mat='trim')
    s.box(-.07,.07,2.6,2.7,11.3,11.95,mat='accent'); s.box(-.45,.07,2.6,2.7,11.23,11.37,mat='accent')
    s.box(-.07,.07,-2.7,-2.6,11.3,11.95,mat='accent'); s.box(-.45,.07,-2.7,-2.6,11.23,11.37,mat='accent')
    s.box(2.6,2.7,-.07,.07,11.3,11.95,mat='accent'); s.box(2.6,2.7,-.45,.07,11.23,11.37,mat='accent')
    s.box(-2.7,-2.6,-.07,.07,11.3,11.95,mat='accent'); s.box(-2.7,-2.6,-.45,.07,11.23,11.37,mat='accent')
    s.cyl(0,0,.1,13.8,14.25,mat='accent',seg=8)  # lantern finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 13.8m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
