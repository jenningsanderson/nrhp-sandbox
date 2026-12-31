#!/usr/bin/env python3
"""Early Settlers Meeting House (95000680), Jct. of Granite and Foggs Ridge Rds., Town of Ossipee, Leighton Corner.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1.5-story gable meeting house NE gable front to Granite Rd, basement exposed SW/NW, clapboard cornerboards box cornice returns, corrugated-metal gable roof; wide platform across front, two 4-panel entries transoms peaked lintels, 12/8 gable window, sign; NW/SE sides three 12/8 windows each; rear two 12/8 + basement door. Photo 1 viewed.
MATCH: Chosen 4431c4b7 score38.4 dist1.6m 175.2m2 12.8x13.7m; confident (nearest, size/form, junction address).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 158.7deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000680"; NAME="Early Settlers Meeting House"; GERS="4431c4b7-39b7-4107-af0f-1b17e95ae696"
ANG=158.7; EAVE=5.2; TOTAL=8.6
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.66, 0.64, 0.6, 1]; ACCENT=[0.4, 0.36, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.0284175,43.6788834)
FOOTPRINTS=[
 {'gersId': '4431c4b7-39b7-4107-af0f-1b17e95ae696', 'version': 2, 'outline': [[-71.0283745, 43.6788048], [-71.0283121, 43.6789198], [-71.0284605, 43.6789619], [-71.0285229, 43.678847], [-71.0283745, 43.6788048]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000956247e3d0c151c0152f6013e3d6454030e58dddcfc151c0aecd10d8e6d64540942efd4bd2c151c071dd3939e8d64540f9abb651d3c151c06dfe5f75e4d64540956247e3d0c151c0152f6013e3d64540",-71.0284175,43.6788834)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-6.4,6.4,-6.8,6.8,0,5.2); s.roof_gable(-6.4,6.4,-6.8,6.8,5.2,8.6,axis='v',over=0.35)
    s.band(-6.4,6.4,-6.8,6.8,0,0.9,mat='accent',off=0.05)
    s.box(-6.4,6.4,-8.2,-6.8,0.55,0.85,mat='trim')
    # Openings/features
    F=((-6.4,-6.8),(6.4,-6.8))
    for t in (0.3,0.7): s.win(F,t,1.1,0.9,3.4,'door')
    s.win(F,0.5,0.9,5.9,7.6)
    for seg in (((-6.4,6.8),(-6.4,-6.8)),((6.4,-6.8),(6.4,6.8))):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.95,2.2,4.9)
    Bk=((6.4,6.8),(-6.4,6.8))
    for t in (0.3,0.7): s.win(Bk,t,0.95,2.2,4.6)
    s.win(Bk,0.5,1.0,0.2,2.0,'door')
    # Materials/refinement
    s.box(-0.2,1.6,-6.98,-6.8,3.2,3.9,mat='trim')
    s.band(-6.4,6.4,-6.8,6.8,4.75,5.2,mat='trim',off=0.09)
    s.steps(F,0.5,w=4.0,top=0.85,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/ridge 8.6m 1.5-story tall meetinghouse; Overture height 6.5m mid-roof approx.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
