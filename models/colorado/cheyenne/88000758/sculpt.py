#!/usr/bin/env python3
"""Cheyenne County Jail (88000758), 85 W. Second St., Cheyenne Wells.
Evidence (text+photos): 1894 Romanesque jail, flat roof irregular 1/1.5/2-story, brick stuccoed 1905 coursed as stone blocks, 3-bay front, recessed round-arch entrance, 2-story octagonal tower bay, tall narrow segmental-arch barred windows stone sills, corbelled cornice. Photo1 viewed.
MATCH: candidate#0 score90.0 dist0.0m area327m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: none; irregular plan simplified to footprint rectangle. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 19.7m at 88.9deg, v depth 18.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='88000758'; NAME='Cheyenne County Jail'; GERS='0c273114-2bdf-41c8-bc91-840a2805faaf'
ANG=88.9; EAVE=6.4; TOTAL=7.2; W=19.7; D=18.8
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-102.35118875555555, 38.82060953333333)
FOOTPRINTS=[{"gersId":'0c273114-2bdf-41c8-bc91-840a2805faaf',"version":2,"outline":[[-102.3510643, 38.8206775], [-102.3512147, 38.8206801], [-102.3512157, 38.8206474], [-102.3512814, 38.8206485], [-102.3512835, 38.8205761], [-102.3512517, 38.8205755], [-102.3512538, 38.8205032], [-102.3510694, 38.8205], [-102.3510643, 38.8206775]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000c3d265d6779659c01288d7f50b694340f797384d7a9659c02ffda60b0c694340df556a517a9659c0124658f90a6943405c2cfb647b9659c0778192020b694340f607ca6d7b9659c08ab03ca308694340860a69e87a9659c00d33349e0869434020e637f17a9659c0b521b53f0669434016e8c9eb779659c01b2fdd2406694340c3d265d6779659c01288d7f50b694340',-102.35118875555555,38.82060953333333)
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
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,2.7,'arch')
        s.win(Bk,t,1.05,0.9,2.7,'arch')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,2.7,'arch'); s.win(Rt,t,1.0,0.9,2.7,'arch')
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 1==0): s.win(F,t,1.35,3.8,5.6,'arch')
        s.win(Bk,t,1.05,3.8,5.6,'arch')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,3.8,5.6,'arch'); s.win(Rt,t,1.0,3.8,5.6,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,2.9,3.12,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(W2-3.4,W2-0.2,D2-3.4,D2+0.4,0,7.8,mat='wall')  # tower
    s.pyramid(W2-1.8,D2-1.5,1.9,1.9,7.8,9.4,mat='roof')
    s.win(F,0.92,0.8,6.0,7.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
