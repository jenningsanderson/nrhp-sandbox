#!/usr/bin/env python3
"""Boggs Lumber and Hardware Building (85000086), 125 N. Main St., Eckley.
Evidence (text+photos): 2-story rectangular brick lumber/hardware flat roof, symmetrical west facade central recessed entrance large display windows, segmental-arch 1/1 sash stone sills, belt course diaper band corbelling. Photo1 viewed (display window).
MATCH: candidate#0 score29.8 dist10.2m area193m2 name=None evidence=['dist 10.2m']; problem: assumptive nearest 10.2m. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.3m at 165.1deg, v depth 14.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='85000086'; NAME='Boggs Lumber and Hardware Building'; GERS='2295b68a-ff4c-437a-b910-b4a39af19439'
ANG=165.1; EAVE=7.4; TOTAL=8.2; W=27.3; D=14.8
WALL=[0.55, 0.3, 0.23, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.48912160769231, 40.11328356153846)
FOOTPRINTS=[{"gersId":'2295b68a-ff4c-437a-b910-b4a39af19439',"version":4,"outline":[[-102.4890529, 40.1132387], [-102.4890223, 40.1132388], [-102.4890226, 40.1133569], [-102.4893134, 40.1133565], [-102.4893132, 40.113297], [-102.4891378, 40.1132972], [-102.4891377, 40.1132419], [-102.4891066, 40.1132419], [-102.4891067, 40.1132891], [-102.4891308, 40.1132891], [-102.4891309, 40.1133002], [-102.4890531, 40.1133003], [-102.4890529, 40.1132387]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e5e088a44c9f59c01e92109b7e0e4440f16030244c9f59c0b351e79b7e0e4440508072254c9f59c05223997a820e4440a79f26e9509f59c0ff243e77820e444012e04fe8509f59c012de1e84800e4440318fa1084e9f59c03b5dcc85800e4440672f36084e9f59c0b984e8b57e0e44407fd0c4854d9f59c0b984e8b57e0e4440493030864d9f59c024bfd941800e4440d85d45eb4d9f59c024bfd941800e4440a3bdb0eb4d9f59c0acd0f69e800e44407aa05fa54c9f59c04190cd9f800e4440e5e088a44c9f59c01e92109b7e0e4440',-102.48912160769231,40.11328356153846)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.01,'arch')
        s.win(Bk,t,1.05,0.9,3.01,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,3.01,'arch'); s.win(Rt,t,1.0,0.9,3.01,'arch')
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 1==0): s.win(F,t,1.35,4.3,6.41,'arch')
        s.win(Bk,t,1.05,4.3,6.41,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,4.3,6.41,'arch'); s.win(Rt,t,1.0,4.3,6.41,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.4,3.62,mat='trim',off=0.06)  # belt course
    s.box(-8.7,8.7,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-7.6,D2+2.1,0,3.0,0.13); s.column(7.6,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
