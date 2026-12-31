#!/usr/bin/env python3
"""Raymond Boston and Maine Railroad Depot (79000209), Main St., Raymond.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
1893 one-story rectangular depot: station proper with attached roofed-over areas both sides on square chamfered posts with sawn braces, central bay projections NW and SE, bow projection SW facade, clapboards to sill level and imbricated scalloped shingles above, sawn eave braces, exposed rafter tails, hip roof, brick chimney NW, semaphore SE, molded door/window heads. Photos: broad hip canopy over open platforms both long sides.
MATCH: Chosen c5f0e501 score29.1 dist10.9m area324.3m2, nearest by wide margin; 20.5x16.3m rectangle is the canopy-roof outline converging with depot form on Main St by the tracks. Below 34: assumptive, identity_held. Rejected 59a84fab (14.4m2 shed) and 06c18252 (35.6m small building west).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 25deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000209"; NAME="Raymond Boston and Maine Railroad Depot"; GERS="c5f0e501-f224-42df-8be6-50ba0aaab71e"
ANG=25; EAVE=3.6; TOTAL=6.4
WALL=[0.82, 0.72, 0.55, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.45, 0.32, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1806901,43.0358819)
FOOTPRINTS=[{'gersId': 'c5f0e501-f224-42df-8be6-50ba0aaab71e', 'version': 4, 'outline': [[-71.1805342, 43.0358556], [-71.1806202, 43.0359871], [-71.1808459, 43.0359082], [-71.18076, 43.0357768], [-71.1805342, 43.0358556]]}]
UVPTS=[(10.26, -8.0), (10.07, 8.13), (-10.26, 7.99), (-10.07, -8.13)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cf3351df8dcb51c071b092ea96844540cfff06488fcb51c0f8c9ac399b8445406787aefa92cb51c04154d0a398844540331b649291cb51c04ffa8c5594844540cf3351df8dcb51c071b092ea96844540",-71.1806901,43.0358819)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 3: materials/refinement (bands, chimneys, porches, steps).
    s.walls(-7.0,7.0,-3.5,3.5,0,3.6)  # enclosed station proper
    s.walls(-1.5,1.5,3.5,4.7,0,3.6)  # NW central bay projection
    s.walls(-1.5,1.5,-4.7,-3.5,0,3.6)  # SE central bay projection
    s.cyl(-7.4,0,1.7,0,3.6,mat='wall',seg=10)  # SW bow projection
    s.roof_hip(-10.3,10.3,-8.1,8.1,3.4,6.4,5.2,over=0.35)  # broad canopy hip roof
    for u in (-9.6,-6.4,-3.2,0.0,3.2,6.4,9.6):
        s.column(u,7.45,0,3.4,0.14); s.column(u,-7.45,0,3.4,0.14)
    for v in (-4.9,0.0,4.9):
        s.column(-9.7,v,0,3.4,0.14); s.column(9.7,v,0,3.4,0.14)
    s.box(-10.2,10.2,-8.0,8.0,0,0.35,mat='accent')  # platform
    for t in (0.14,0.32,0.68,0.86):
        s.win(((-7.0,3.5),(7.0,3.5)),t,1.05,1.05,2.95)
        s.win(((7.0,-3.5),(-7.0,-3.5)),t,1.05,1.05,2.95)
    s.win(((-1.5,4.7),(1.5,4.7)),0.5,1.6,0.95,2.9)  # ticket bay window NW
    s.win(((1.5,-4.7),(-1.5,-4.7)),0.5,1.6,0.95,2.9)
    s.win(((-7.0,3.5),(7.0,3.5)),0.5,1.15,0.35,2.75,'door')
    s.win(((7.0,-3.5),(-7.0,-3.5)),0.5,1.15,0.35,2.75,'door')
    s.win(((7.0,3.5),(7.0,-3.5)),0.5,1.1,0.35,2.75,'door')
    s.band(-7.0,7.0,-3.5,3.5,2.55,3.6,mat='accent',off=0.05)  # scalloped-shingle upper wall
    s.band(-7.0,7.0,-3.5,3.5,0.35,1.0,mat='trim',off=0.05)  # clapboard lower wall
    s.brackets(((-9.8,7.7),(9.8,7.7)),3.35,n=14); s.brackets(((9.8,-7.7),(-9.8,-7.7)),3.35,n=14)
    s.chimney(-4.5,2.6,4.6,7.0,0.8,mat='accent')  # NW brick chimney
    s.cyl(5.8,-5.6,0.07,0,6.8,mat='accent',seg=6)  # semaphore mast SE
    s.box(5.8,7.3,-5.72,-5.48,6.15,6.5,mat='accent')  # semaphore arm
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
