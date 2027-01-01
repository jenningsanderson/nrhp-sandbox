#!/usr/bin/env python3
"""Husung Hardware (00000003), 625 Main St., Alamosa.
Evidence (text+photos): 1936 Art Deco two-story red brick hardware 25x150ft flat parapet roof, terra-cotta fluted pilasters 3 storefront bays recessed beveled central entry plate glass black kickplates, transoms, frieze tiles, awning. Photo 1 viewed: Deco storefront.
MATCH: REJECT point-in Grove Theatre; named Husung 365m2 dist25.2m score39.8 dims match; chosen GERS bd736a65-67e9-4f1b-b6eb-90d90e6d3c98 v1 score39.8 dist25.2m area365.1m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 8.1m at 0.1deg, v depth 45.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='00000003'; NAME='Husung Hardware'; GERS='bd736a65-67e9-4f1b-b6eb-90d90e6d3c98'
ANG=0.1; EAVE=7.6; TOTAL=8.4; W=8.1; D=45.1
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.88, 0.82, 0.72, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/terracotta'
ANCHOR=(-105.86668325999999, 37.468523579999996)
FOOTPRINTS=[{"gersId":'bd736a65-67e9-4f1b-b6eb-90d90e6d3c98',"version":1,"outline":[[-105.8666291, 37.468712], [-105.8667204, 37.4687119], [-105.86672, 37.4685856], [-105.866719, 37.4683041], [-105.8666278, 37.4683043], [-105.8666291, 37.468712]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000c390e6d976775ac0129f3bc1febb4240ab31d75878775ac07edf64c0febb424081b2295778775ac032b0e99cfabb424099f4f75278775ac0960a8563f1bb42407cb372d476775ac0c0893265f1bb4240c390e6d976775ac0129f3bc1febb4240',-105.86668325999999,37.468523579999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.35,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.35,"rect")
    s.win(Bk,0.12,1.05,0.9,3.35,"rect")
    s.win(Bk,0.88,1.05,0.9,3.35,"rect")
    s.win(Lf,0.18,1.0,0.9,3.35,"rect"); s.win(Rt,0.18,1.0,0.9,3.35,"rect")
    s.win(Lf,0.308,1.0,0.9,3.35,"rect"); s.win(Rt,0.308,1.0,0.9,3.35,"rect")
    s.win(Lf,0.436,1.0,0.9,3.35,"rect"); s.win(Rt,0.436,1.0,0.9,3.35,"rect")
    s.win(Lf,0.564,1.0,0.9,3.35,"rect"); s.win(Rt,0.564,1.0,0.9,3.35,"rect")
    s.win(Lf,0.692,1.0,0.9,3.35,"rect"); s.win(Rt,0.692,1.0,0.9,3.35,"rect")
    s.win(Lf,0.82,1.0,0.9,3.35,"rect"); s.win(Rt,0.82,1.0,0.9,3.35,"rect")
    s.win(F,0.12,1.25,4.8,7.15,"rect")
    s.win(F,0.5,1.25,4.8,7.15,"rect")
    s.win(F,0.88,1.25,4.8,7.15,"rect")
    s.win(Bk,0.12,1.05,4.8,7.15,"rect")
    s.win(Bk,0.88,1.05,4.8,7.15,"rect")
    s.win(Lf,0.18,1.0,4.8,7.15,"rect"); s.win(Rt,0.18,1.0,4.8,7.15,"rect")
    s.win(Lf,0.308,1.0,4.8,7.15,"rect"); s.win(Rt,0.308,1.0,4.8,7.15,"rect")
    s.win(Lf,0.436,1.0,4.8,7.15,"rect"); s.win(Rt,0.436,1.0,4.8,7.15,"rect")
    s.win(Lf,0.564,1.0,4.8,7.15,"rect"); s.win(Rt,0.564,1.0,4.8,7.15,"rect")
    s.win(Lf,0.692,1.0,4.8,7.15,"rect"); s.win(Rt,0.692,1.0,4.8,7.15,"rect")
    s.win(Lf,0.82,1.0,4.8,7.15,"rect"); s.win(Rt,0.82,1.0,4.8,7.15,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.62,3.85,mat="trim",off=0.06)
    s.prism([(-2.9,D2),(2.9,D2),(2.9,D2+1.9),(-2.9,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-2.9,D2),(2.9,D2),(2.9,D2+1.9),(-2.9,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-2.9,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(2.9,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
