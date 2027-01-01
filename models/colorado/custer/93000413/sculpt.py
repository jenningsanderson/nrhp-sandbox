#!/usr/bin/env python3
"""Willows School (93000413), Willows Ln. (Co. Rd. 141) between Muddy Ln. (Co. Rd. 155) and Schoolfield Rd. (Co. Rd. 328), Westcliffe.
Evidence (text+photos): 20x40 ft single-story wood-frame front-gable school, white lap siding brown trim, rubble/concrete foundation, corrugated metal over wood shingle, central entrance with concrete platform/steps, decorative crown, wooden bell tower with gabled roof set back from facade. Photo 1 viewed (distant).
MATCH: score38 dist2m; chosen GERS 7b128a20-1e43-49ad-ba37-f804f6373d06 v1 score38.0 dist2.0m area90.6m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 7.4m at 90.0deg, v depth 12.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='93000413'; NAME='Willows School'; GERS='7b128a20-1e43-49ad-ba37-f804f6373d06'
ANG=90.0; EAVE=3.8; TOTAL=6.0; W=7.4; D=12.2
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.5379135, 38.1106665)
FOOTPRINTS=[{"gersId":'7b128a20-1e43-49ad-ba37-f804f6373d06',"version":1,"outline":[[-105.537983, 38.1107], [-105.537983, 38.110633], [-105.537844, 38.110633], [-105.537844, 38.1107], [-105.537983, 38.1107]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000074b33f506e625ac067d5e76a2b0e434074b33f506e625ac0df6dde38290e434064963d096c625ac0df6dde38290e434064963d096c625ac067d5e76a2b0e434074b33f506e625ac067d5e76a2b0e4340',-105.5379135,38.1106665)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,6.4,axis="v",over=0.4)
    s.prism([(-0.85,D2-2.0),(0.85,D2-2.0),(0.85,D2-0.3),(-0.85,D2-0.3)],EAVE-0.4,5.0,mat="wall",cap="wall")  # belfry
    s.pyramid(0,D2-1.15,1.05,1.05,5.0,6.0,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(Bk,0.12,1.05,0.9,3.35,"rect")
    s.win(Bk,0.88,1.05,0.9,3.35,"rect")
    s.win(Lf,0.18,1.0,0.9,3.35,"rect"); s.win(Rt,0.18,1.0,0.9,3.35,"rect")
    s.win(Lf,0.393,1.0,0.9,3.35,"rect"); s.win(Rt,0.393,1.0,0.9,3.35,"rect")
    s.win(Lf,0.607,1.0,0.9,3.35,"rect"); s.win(Rt,0.607,1.0,0.9,3.35,"rect")
    s.win(Lf,0.82,1.0,0.9,3.35,"rect"); s.win(Rt,0.82,1.0,0.9,3.35,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-2.7,D2),(2.7,D2),(2.7,D2+1.9),(-2.7,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-2.7,D2),(2.7,D2),(2.7,D2+1.9),(-2.7,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-2.7,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(2.7,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
