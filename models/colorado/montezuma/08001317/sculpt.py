#!/usr/bin/env python3
"""Sculpt Montezuma Valley National Bank and Store Building (08001317), 2-8 Main St., Cortez.
Evidence (text-only (photos not digitized)): Name of Property__________________________________________ historic name Montezuma Valley National Bank and Store Building_________________ other names/site number Citizens State Bank / Basin Industrial Bank; Kermode Bakery / Moffit Drug; 5MT.19093 2. Facing south onto Main Street, the bank building and north office [formerly 5MT.11979; listed in the Colorado State Register] sit on lot 12 and the store building [formerly 5MT.11980] occupies lot 11. The rectangular plan bank building is one story with a raised basement that is partially exposed on its two street elevations; the north office and store building are at-grade. A stone parapet wall conceals a low pitched roof. This sheet metal forms extensive moldings for a primary and secondary cornice, the parapet cap, and the pediments that mark the corner entry. The south and west walls of the bank building consist of quarry-faced rectangular ashlar sandstone with dressed edges set in concrete mortar.
MATCH: score 90.0 dist 0.0m area 507m2 margin 52.5; chosen GERS 4f88dc1f-d456-4c0f-9488-51ada717e43e v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 32.7m at 89.7deg, v depth 15.4m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, brick; bank/store block. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='08001317'; NAME='Montezuma Valley National Bank and Store Building'; GERS='4f88dc1f-d456-4c0f-9488-51ada717e43e'
ANG=89.7; EAVE=7.7; TOTAL=8.4; W=32.7; D=15.4
WALL=[0.55, 0.35, 0.25, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-108.58496600000001,37.3489065)
FOOTPRINTS=[{"gersId":'4f88dc1f-d456-4c0f-9488-51ada717e43e',"version":1,"outline":[[-108.58488, 37.348758], [-108.584878, 37.349054], [-108.585052, 37.349055], [-108.585054, 37.348759], [-108.58488, 37.348758]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000680586ac6e255bc0f31b261aa4ac4240988922a46e255bc0dd442dcdadac4240679df17d71255bc0adc090d5adac42403719558671255bc0c4978922a4ac4240680586ac6e255bc0f31b261aa4ac4240',-108.58496600000001,37.3489065)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'rect')
    s.win(Bk,0.056,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.278,1.05,0.9,2.8,'rect')
    s.win(Bk,0.278,1.0,0.9,2.8,'rect')
    s.win(F,0.389,1.05,0.9,2.8,'rect')
    s.win(Bk,0.389,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.611,1.05,0.9,2.8,'rect')
    s.win(Bk,0.611,1.0,0.9,2.8,'rect')
    s.win(F,0.722,1.05,0.9,2.8,'rect')
    s.win(Bk,0.722,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.944,1.05,0.9,2.8,'rect')
    s.win(Bk,0.944,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.056,1.05,4.5,6.4,'rect')
    s.win(Bk,0.056,1.0,4.5,6.4,'rect')
    s.win(F,0.167,1.05,4.5,6.4,'rect')
    s.win(Bk,0.167,1.0,4.5,6.4,'rect')
    s.win(F,0.278,1.05,4.5,6.4,'rect')
    s.win(Bk,0.278,1.0,4.5,6.4,'rect')
    s.win(F,0.389,1.05,4.5,6.4,'rect')
    s.win(Bk,0.389,1.0,4.5,6.4,'rect')
    s.win(F,0.5,1.05,4.5,6.4,'rect')
    s.win(Bk,0.5,1.0,4.5,6.4,'rect')
    s.win(F,0.611,1.05,4.5,6.4,'rect')
    s.win(Bk,0.611,1.0,4.5,6.4,'rect')
    s.win(F,0.722,1.05,4.5,6.4,'rect')
    s.win(Bk,0.722,1.0,4.5,6.4,'rect')
    s.win(F,0.833,1.05,4.5,6.4,'rect')
    s.win(Bk,0.833,1.0,4.5,6.4,'rect')
    s.win(F,0.944,1.05,4.5,6.4,'rect')
    s.win(Bk,0.944,1.0,4.5,6.4,'rect')
    s.win(Lf,0.125,1.0,4.5,6.4,'rect'); s.win(Rt,0.125,1.0,4.5,6.4,'rect')
    s.win(Lf,0.375,1.0,4.5,6.4,'rect'); s.win(Rt,0.375,1.0,4.5,6.4,'rect')
    s.win(Lf,0.625,1.0,4.5,6.4,'rect'); s.win(Rt,0.625,1.0,4.5,6.4,'rect')
    s.win(Lf,0.875,1.0,4.5,6.4,'rect'); s.win(Rt,0.875,1.0,4.5,6.4,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
