#!/usr/bin/env python3
"""Williams, C. E., House (80002083), 206 E. Maple Ave., Mora.
Evidence: 1902 two-and-one-half story frame Queen Anne, brick foundation, irregular plan; intersecting gable roofs SE corner, shed dormer north, two-story protruding bay + polygonal turret with six-sided conical roof west side; two brick chimneys; 1.5-story gable rear section; bargeboards on two main gables, fish-scale shingles principal gable, fanlight front gable; wrap-around porch 1909 Doric columns, screened enclosure; narrow clapboard painted yellow, white trim; 1/1 double-hung, five six-light pivoted turret windows. Inventory form description read; photo looking NE viewed.
MATCH: Assumptive nearest: score 22.8, dist 17.2m, 180.2m2 notched outline 13.2x17.3m fitting irregular Queen Anne+porch; 601m2 neighbour rejected oversize. Identity held flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.6deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002083"; NAME="Williams, C. E., House"; GERS="3681e01a-86d7-462b-9fe9-738dcdea5a6a"
ANG=-1.6; EAVE=6.8; TOTAL=10.4
WALL=[0.88, 0.74, 0.42, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.94, 0.93, 0.89, 1]; TEXTURE="clapboard"
ANCHOR=(-93.29527359,45.87819624)
FOOTPRINTS=[
 {'gersId': '3681e01a-86d7-462b-9fe9-738dcdea5a6a', 'version': 2, 'outline': [[-93.2953406, 45.8781817], [-93.2953084, 45.8781811], [-93.2953113, 45.878112], [-93.2951773, 45.8781093], [-93.2951709, 45.8782642], [-93.29527, 45.8782662], [-93.2952716, 45.878227], [-93.2953386, 45.8782284], [-93.2953406, 45.8781817]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000968b42dce65257c00cb9084268f04640fb0e3455e65257c08f3b003d68f04640e9e85d61e65257c0d21c59f965f046406281542fe45257c01fe8b2e265f04640c78e7c14e45257c0b11f18f66af046405b5f24b4e55257c05217df066bf04640025cdabae55257c06bbb09be69f04640c50fdfd3e65257c08e35c8c969f04640968b42dce65257c00cb9084268f04640",-93.29527359,45.87819624)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-2.8,7.9,-9.4,7.6,0,EAVE)
    s.roof_gable(-2.8,7.9,-9.4,1.5,EAVE,9.8,axis='v')  # SE intersecting gable
    s.roof_gable(-2.8,4.5,0.5,7.6,EAVE,9.4,axis='u')
    s.cyl(-3.9,0.8,1.9,0,7.4,mat='wall',seg=6)  # polygonal west turret
    s.cone(-3.9,0.8,2.3,7.4,TOTAL,seg=6)
    # Stage 2: openings/features
    F=((-2.8,-9.4),(7.9,-9.4)); E=((7.9,-9.4),(7.9,7.6)); Bk=((7.9,7.6),(-2.8,7.6)); W=((-2.8,7.6),(-2.8,-9.4))
    for t in (0.25,0.55,0.82): s.win(F,t,0.95,3.9,5.9)
    s.win(F,0.55,1.0,7.3,8.2,'disc')  # fanlight, front gable
    s.win(F,0.3,1.1,0.15,2.6,'door')
    for seg in (E,Bk,W):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,0.9,1.05,2.9); s.win(seg,t,0.9,3.9,5.9)
    for a in (-0.7,-0.35,0,0.35,0.7):  # turret six-light windows approx on west face
        s.win(((-5.75,0.8+a*2.2),(-5.75,0.8+a*2.2+0.7)),0.5,0.55,4.2,6.2)
    # Stage 3: materials/refinement
    # screened wrap porch south+east, Doric columns
    s.box(-3.2,8.5,-11.0,-9.4,0.3,0.55,mat='accent'); s.box(-3.2,8.5,-11.0,-9.3,3.15,3.4,mat='roof')
    s.box(7.9,9.3,-11.0,2.0,0.3,0.55,mat='accent'); s.box(7.9,9.4,-11.0,2.0,3.15,3.4,mat='roof')
    for u in (-2.8,0,2.8,5.6,8.3): s.column(u,-10.75,0.55,3.15,0.13)
    for v in (-7.5,-4.5,-1.5,1.5): s.column(9.05,v,0.55,3.15,0.13)
    s.band(-2.8,7.9,-9.4,7.6,6.5,6.8,mat='trim')
    s.box(1.2,6.4,-9.55,-9.4,6.9,7.5,mat='accent')  # fish-scale gable band approx
    s.dormer(1.0,6.2,'N',6.9,w=1.6,h=1.0,depth=1.2)  # north shed dormer approx
    s.chimney(2.0,-2.0,8.6,10.6,0.75); s.chimney(-0.5,4.5,8.4,10.2,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF / MN SHPO nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
