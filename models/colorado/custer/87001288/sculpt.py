#!/usr/bin/env python3
"""National Hotel--Wolff Building (87001288), 201 Second St., Westcliffe.
Evidence (text+photos): 1887 two-story Romanesque Vernacular brick hotel, rusticated stone front, high front parapet with stone cap + triangular name element, stone pilasters/beltcourse, recessed center entrance flanked by 8-ft windows, segmental arches, 5-ft second-floor windows, flat 4/12 corrugated-metal roof, 2-story frame rear addition c.1900, 3 second-floor windows each side. Photo 1 viewed.
MATCH: nearest 16m assumptive, 327m2 corner commercial block; chosen GERS 6dcf03bf-0724-4af4-b2ee-fae75940a6ac v2 score23.7 dist16.3m area326.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 36.8m at 178.8deg, v depth 8.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87001288'; NAME='National Hotel--Wolff Building'; GERS='6dcf03bf-0724-4af4-b2ee-fae75940a6ac'
ANG=88.8; EAVE=7.6; TOTAL=8.4; W=8.8; D=36.8
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.35, 0.35, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone/brick'
ANCHOR=(-105.4683, 38.1347225)
FOOTPRINTS=[{"gersId":'6dcf03bf-0724-4af4-b2ee-fae75940a6ac',"version":2,"outline":[[-105.468511, 38.134686], [-105.468091, 38.134679], [-105.468089, 38.134759], [-105.468509, 38.134766], [-105.468511, 38.134686]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003eb48f15fc5d5ac0529d0e643d1143405323f433f55d5ac09f3a56293d11434083a7902bf55d5ac0bceb6cc83f1143406d382c0dfc5d5ac06e4e2503401143403eb48f15fc5d5ac0529d0e643d114340',-105.4683,38.1347225)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.35,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.35,"arch")
    s.win(Bk,0.12,1.05,0.9,3.35,"arch")
    s.win(Bk,0.88,1.05,0.9,3.35,"arch")
    s.win(Lf,0.18,1.0,0.9,3.35,"arch"); s.win(Rt,0.18,1.0,0.9,3.35,"arch")
    s.win(Lf,0.5,1.0,0.9,3.35,"arch"); s.win(Rt,0.5,1.0,0.9,3.35,"arch")
    s.win(Lf,0.82,1.0,0.9,3.35,"arch"); s.win(Rt,0.82,1.0,0.9,3.35,"arch")
    s.win(F,0.12,1.25,4.8,7.15,"arch")
    s.win(F,0.5,1.25,4.8,7.15,"arch")
    s.win(F,0.88,1.25,4.8,7.15,"arch")
    s.win(Bk,0.12,1.05,4.8,7.15,"arch")
    s.win(Bk,0.88,1.05,4.8,7.15,"arch")
    s.win(Lf,0.18,1.0,4.8,7.15,"arch"); s.win(Rt,0.18,1.0,4.8,7.15,"arch")
    s.win(Lf,0.5,1.0,4.8,7.15,"arch"); s.win(Rt,0.5,1.0,4.8,7.15,"arch")
    s.win(Lf,0.82,1.0,4.8,7.15,"arch"); s.win(Rt,0.82,1.0,4.8,7.15,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.62,3.85,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
