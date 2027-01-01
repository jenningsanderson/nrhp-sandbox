#!/usr/bin/env python3
"""Union Pacific Railroad Julesburg Depot (04000019), 210 W. First St., Julesburg.
Evidence (text+photos): Rectangular depot beige brick red below water table, gable wood-shake roof stepping over baggage, brick ridge chimney, pedimented parapet entries terra-cotta crest, tripartite agent bay, multi-light sash/doors. Photo1 viewed: long gable depot.
MATCH: candidate#0 score90.0 dist0.0m area349m2 name=The Depot Museum evidence=['point-in-footprint', 'dist 0.0m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 35.9m at 36.1deg, v depth 9.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='04000019'; NAME='Union Pacific Railroad Julesburg Depot'; GERS='5708ec5a-95e9-4ab7-b0cc-fa2867c3cab9'
ANG=36.1; EAVE=4.4; TOTAL=6.6; W=35.9; D=9.7
WALL=[0.78, 0.64, 0.46, 1]; ROOF=[0.4, 0.32, 0.25, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.26365898, 40.98555158)
FOOTPRINTS=[{"gersId":'5708ec5a-95e9-4ab7-b0cc-fa2867c3cab9',"version":2,"outline":[[-102.263824, 40.9855033], [-102.2637553, 40.9854329], [-102.2634115, 40.985624], [-102.2634801, 40.9856944], [-102.263824, 40.9855033]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000098f90e7ee29059c0cfccddf8247e444063e9e85de19059c083f34eaa227e4440fb78e8bbdb9059c08c135fed287e44406529a3dbdc9059c0d8eced3b2b7e444098f90e7ee29059c0cfccddf8247e4440',-102.26365898,40.98555158)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.26,'rect')
        s.win(Bk,t,1.05,0.9,3.26,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,3.26,'rect'); s.win(Rt,t,1.0,0.9,3.26,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(10.1,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-11.5,11.5,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-10.1,D2+2.1,0,3.0,0.13); s.column(10.1,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
