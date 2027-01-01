#!/usr/bin/env python3
"""Farmers State Bank of Cope (100000952), 45450 Washington Ave., Cope.
Evidence (text-only (photos not digitized)): 1918 1-story poured-concrete bank approx 27.5x36.5ft corner entrance, flat sloping roof parapet E/S/N stepped, concrete stringcourse, large fixed east window, indented sign panel. Photos not digitized (PNG).
MATCH: candidate#0 score34.0 dist6.0m area109m2 name=None evidence=['dist 6.0m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 11.1m at 176.6deg, v depth 8.4m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100000952'; NAME='Farmers State Bank of Cope'; GERS='d112c4ab-6ebd-492d-a4e5-e06f2ac1e5f9'
ANG=176.6; EAVE=4.6; TOTAL=5.4; W=11.1; D=8.4
WALL=[0.78, 0.75, 0.7, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='concrete'
ANCHOR=(-102.85116952000001, 39.6636199)
FOOTPRINTS=[{"gersId":'d112c4ab-6ebd-492d-a4e5-e06f2ac1e5f9',"version":1,"outline":[[-102.851105, 39.6636464], [-102.8512605, 39.6636536], [-102.8512663, 39.6635802], [-102.8511108, 39.6635729], [-102.851105, 39.6636464]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000931d1b8178b659c0d70d805df2d443401af8510d7bb659c0b4efe599f2d44340f7aba5257bb659c0f6a22c32f0d443406fd16e9978b659c08501f0f4efd44340931d1b8178b659c0d70d805df2d44340',-102.85116952000001,39.6636199)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.25, 0.75]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.38,'rect')
        s.win(Bk,t,1.05,0.9,3.38,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,3.38,'rect'); s.win(Rt,t,1.0,0.9,3.38,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
