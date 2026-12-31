#!/usr/bin/env python3
"""US Post Office and Federal Building--Delta Main (86000173), 360 Meeker St., Delta, Colorado.
Evidence: NPS Section 7 + Photos viewed: rectangular two-story flat-roof Starved Classicism, tan brick, concrete foundation, symmetrical west front, central entrance flanked by two windows each side, marble parapet/molding bands, sills, three marble relief panels, iron lamps.
MATCH: score90 point-in-footprint, margin 81.8; 25.9x19.1m fits two-story post office.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.6deg, W=25.9m D=19.1m centred CU=-1.65 CV=2.71 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000173"; NAME='US Post Office and Federal Building--Delta Main'; GERS="6e3e26a5-956b-4a67-bea8-ce6acff1f6ab"
ANG=89.6; EAVE=7.7; TOTAL=8.2; W=25.9; D=19.1; CU=-1.65; CV=2.71
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-108.06912266666666,38.74198933333333)
FOOTPRINTS=[
 {'gersId': '6e3e26a5-956b-4a67-bea8-ce6acff1f6ab', 'version': 4, 'outline': [[-108.069059, 38.742091], [-108.069263, 38.742092], [-108.069265, 38.741859], [-108.069045, 38.741857], [-108.069044, 38.742018], [-108.06906, 38.742019], [-108.069059, 38.742091]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a59f70766b045bc0f6d37fd6fc5e4340aaf413ce6e045bc0c64fe3defc5e43407a7077d66e045bc0239f573cf55e4340f33cb83b6b045bc083a7902bf55e43400b7f86376b045bc08c852172fa5e43408d5da27a6b045bc05c01857afa5e4340a59f70766b045bc0f6d37fd6fc5e4340",-108.06912266666666,38.74198933333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)

    # STAGE2 openings/features
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.5,1.4,3.9); s.win(F,t,1.5,4.6,7.0)
        s.win(Bk,t,1.4,1.4,3.9); s.win(Bk,t,1.4,4.6,7.0)
    s.win(F,0.5,1.9,0.7,3.9,'door'); s.win(F,0.5,1.5,4.6,7.0)
    for t in (0.2,0.4,0.6,0.8):
        s.win(Lf,t,1.3,1.5,3.8); s.win(Lf,t,1.3,4.7,6.9)
        s.win(Rt,t,1.3,1.5,3.8); s.win(Rt,t,1.3,4.7,6.9)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.25,4.5,mat='trim',off=0.1)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.7,mat='trim',off=0.08)
    for u in (CU-6.5,CU,CU+6.5):
        s.box(u-1.1,u+1.1,CV+D2,CV+D2+0.18,5.1,6.9,mat='trim')
    s.steps(F,0.5,w=3.2,top=0.7,n=4)
    s.column(CU-1.8,CV+D2+0.7,0.7,3.4,0.09); s.column(CU+1.8,CV+D2+0.7,0.7,3.4,0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.7m from Overture height 7.69m + two-story form in photo; total 8.2m parapet.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
