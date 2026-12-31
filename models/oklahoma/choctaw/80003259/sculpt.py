#!/usr/bin/env python3
"""Hugo Frisco Railroad Depot (80003259), N. A and Jackson Sts., Hugo.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1914 Frisco depot, fireproof red brick/concrete with terra-cotta cap, 229x42 ft N-S, second level 166x42 ft set equidistant from ends, 35 ft high, vaguely Italianate; wooden canopies over large west (track-side) glass and east main entrance; upper windows canopied by slanted tile roofs; symmetrical low wide massing. Photo 1 viewed: long 2-story brick facade, tile pent roofs, diamond insets, central tiled entrance canopy.
MATCH: REJECTED nearest candidates east of point (215/139/42 m2, too small for 229-ft depot); chose 1071 m2 long footprint west, bbox length 69.9 m = 229 ft documented length, width incl. canopies. Score 14.7 dist 25.3 m; identity by size convergence, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -83.9deg, u -34.9..35.0 m, v -10.9..5.5 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003259"; NAME="Hugo Frisco Railroad Depot"; GERS="45766941-77cd-42da-a81b-6bf96700a6c4"
ANG=-83.94; EAVE=4.6; TOTAL=10.7; W=69.9; D=16.4
U0=-34.88; U1=35.03; V0=-10.89; V1=5.48
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.45, 0.28, 0.2, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.51541874,34.01224450)
FOOTPRINTS=[
 {'gersId': '45766941-77cd-42da-a81b-6bf96700a6c4', 'version': 4, 'outline': [[-95.5154315, 34.0125606], [-95.515576, 34.0125479], [-95.515496, 34.011919], [-95.5153474, 34.0119321], [-95.5153626, 34.0120516], [-95.5153348, 34.012054], [-95.5153849, 34.0124468], [-95.5154167, 34.012444], [-95.5154315, 34.0125606]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000002f566d4fce057c0ec1bf3959b0141408fa67a32ffe057c016116a2b9b014140014eefe2fde057c0bb99d18f860141400845a973fbe057c0e5a2b5fd8601414038256ab3fbe057c0a7ee25e88a014140681fd03efbe057c09be447fc8a0141408b96f210fce057c04d7853db97014140fc935396fce057c00684d6c39701414002f566d4fce057c0ec1bf3959b014140",-95.51541874,34.01224450)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: openings moved onto the actual wall planes (was floating
    # 1.8 m off both long walls, upper windows past the upper block ends);
    # canopies sloped and column-supported; diamond insets added.
    s=UVSculptor(PTS,T,_th)
    F1=((-34.9,3.7),(35.0,3.7)); B1=((35.0,-9.1),(-34.9,-9.1))
    F2=((-25.3,3.7),(25.3,3.7)); B2=((25.3,-9.1),(-25.3,-9.1))
    Lf1=((-34.9,3.7),(-34.9,-9.1)); Rt1=((35.0,-9.1),(35.0,3.7))
    s.walls(-34.9,35.0,-9.1,3.7,0,4.6)
    s.box(-34.9,35.0,-9.1,3.7,4.6,4.85,mat='trim')
    s.walls(-25.3,25.3,-9.1,3.7,4.85,9.3)
    s.roof_hip(-25.3,25.3,-9.1,3.7,9.3,10.7,4.0,over=0.4)
    for t in [i/16 for i in range(1,16)]:
        s.win(F1,t,1.7,1.0,3.9); s.win(B1,t,1.7,1.0,3.9)
    for t in [i/13 for i in range(1,13)]:
        s.win(F2,t,1.25,5.7,8.6); s.win(B2,t,1.25,5.7,8.6)
    s.win(F1,0.5,2.6,0.15,3.9,'door'); s.win(B1,0.5,2.6,0.15,3.9,'door')
    s.win(Lf1,0.5,1.4,1.0,3.9); s.win(Rt1,0.5,1.4,1.0,3.9)
    s.roof_shed_v(-34.9,35.0,3.7,5.5,4.55,4.12,over=0.05)
    s.roof_shed_v(-34.9,35.0,-10.9,-9.1,4.12,4.55,over=0.05)
    for u in range(-32,33,8):
        s.column(u,5.25,0,4.12,0.11,mat='trim'); s.column(u,-10.65,0,4.12,0.11,mat='trim')
    s.roof_shed_v(-25.3,25.3,3.7,4.75,9.05,8.72,over=0.03)
    s.roof_shed_v(-25.3,25.3,-10.15,-9.1,8.72,9.05,over=0.03)
    s.box(-3.2,3.2,3.7,6.2,3.6,4.05,mat='roof')
    s.column(-2.8,5.9,0,3.6,0.14); s.column(2.8,5.9,0,3.6,0.14)
    s.band(-25.3,25.3,-9.1,3.7,9.05,9.3,mat='trim',off=0.09)
    s.band(-34.9,35.0,-9.1,3.7,0,0.55,mat='trim',off=0.07)
    for u in range(-30,31,10):
        s.box(u-0.32,u+0.32,3.7,3.84,5.0,5.64,mat='trim')
        s.box(u-0.32,u+0.32,-9.24,-9.1,5.0,5.64,mat='trim')
    s.steps(F1,0.5,w=3.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 10.7m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
