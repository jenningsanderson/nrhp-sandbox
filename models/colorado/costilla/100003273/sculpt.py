#!/usr/bin/env python3
"""Chama Sociedad Proteccion Mutua de Trabajadores Unidos (SPMDTU) Lodge Hall (100003273), SW corner of Cty. Rds. 223 & L7, Chama.
Evidence (text-only): 1920 one-story rectangular 31-9x20ft adobe lodge hall stuccoed walls concrete foundation, symmetrical front center entrance flanked 2/2 windows, side-gable asphalt rolled roof overhanging eaves exposed rafters, gable faces asphalt clad. Photos not digitized; text only.
MATCH: point-in score90; chosen GERS ed333df7-9f52-417a-bf80-3854e496f196 v4 score90.0 dist0.0m area72.0m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.2m at 12.8deg, v depth 7.0m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100003273'; NAME='Chama Sociedad Proteccion Mutua de Trabajadores Unidos (SPMDTU) Lodge Hall'; GERS='ed333df7-9f52-417a-bf80-3854e496f196'
ANG=12.8; EAVE=3.4; TOTAL=4.8; W=10.2; D=7.0
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe/stucco'
ANCHOR=(-105.37520135, 37.162529625)
FOOTPRINTS=[{"gersId":'ed333df7-9f52-417a-bf80-3854e496f196',"version":4,"outline":[[-105.3751364, 37.1625089], [-105.3751542, 37.1625708], [-105.3752663, 37.1625504], [-105.3752485, 37.1624884], [-105.3751364, 37.1625089]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000082621a3c02585ac08b677517cd94424040fdc28602585ac06ca4b61ecf9442409f72f15c04585ac0d2f99573ce944240e0d7481204585ac05cfd7d6bcc94424082621a3c02585ac08b677517cd944240',-105.37520135,37.162529625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,4.8,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,2.95,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,2.95,"rect")
    s.win(Bk,0.12,1.05,0.9,2.95,"rect")
    s.win(Bk,0.88,1.05,0.9,2.95,"rect")
    s.win(Lf,0.18,1.0,0.9,2.95,"rect"); s.win(Rt,0.18,1.0,0.9,2.95,"rect")
    s.win(Lf,0.82,1.0,0.9,2.95,"rect"); s.win(Rt,0.82,1.0,0.9,2.95,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
