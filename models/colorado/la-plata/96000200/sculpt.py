#!/usr/bin/env python3
"""Rochester Hotel (96000200), 726 E. Second Ave., Durango.
Evidence (text+photos): 1890-92 two-story red brick hotel 37x87ft +10ft facade addition, segmentally arched windows stone sills, symmetrical facade central door pairs of windows, porch/balcony Tuscan columns, pressed-tin cornice/sign, stepped parapet south. Photo 1 viewed: 2-story brick hotel, central balcony.
MATCH: REJECT point-in 228m2 strip; named Rochester 355m2 dist6.8m score58.2, dims match text; chosen GERS 0169f6a1-d1bf-404f-aae5-690086c12a7a v2 score58.2 dist6.8m area355.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 11.4m at 74.9deg, v depth 30.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96000200'; NAME='Rochester Hotel'; GERS='0169f6a1-d1bf-404f-aae5-690086c12a7a'
ANG=74.9; EAVE=7.4; TOTAL=8.2; W=11.4; D=30.9
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-107.879672975, 37.271284775)
FOOTPRINTS=[{"gersId":'0169f6a1-d1bf-404f-aae5-690086c12a7a',"version":2,"outline":[[-107.8798241, 37.2713711], [-107.8798583, 37.2712713], [-107.8795218, 37.2711984], [-107.8794877, 37.2712983], [-107.8798241, 37.2713711]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000e3eebd094ff85ac02fcac749bca242404ee72f994ff85ac0f5eb9804b9a242409fc7cd154af85ac0205d11a1b6a24240fe2ec78649f85ac0eefa16e7b9a24240e3eebd094ff85ac02fcac749bca24240',-107.879672975,37.271284775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.25,"rect")
    s.win(F,0.31,1.25,0.9,3.25,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,3.25,"rect")
    s.win(F,0.88,1.25,0.9,3.25,"rect")
    s.win(Bk,0.12,1.05,0.9,3.25,"rect")
    s.win(Bk,0.373,1.05,0.9,3.25,"rect")
    s.win(Bk,0.627,1.05,0.9,3.25,"rect")
    s.win(Bk,0.88,1.05,0.9,3.25,"rect")
    s.win(Lf,0.18,1.0,0.9,3.25,"rect"); s.win(Rt,0.18,1.0,0.9,3.25,"rect")
    s.win(Lf,0.308,1.0,0.9,3.25,"rect"); s.win(Rt,0.308,1.0,0.9,3.25,"rect")
    s.win(Lf,0.436,1.0,0.9,3.25,"rect"); s.win(Rt,0.436,1.0,0.9,3.25,"rect")
    s.win(Lf,0.564,1.0,0.9,3.25,"rect"); s.win(Rt,0.564,1.0,0.9,3.25,"rect")
    s.win(Lf,0.692,1.0,0.9,3.25,"rect"); s.win(Rt,0.692,1.0,0.9,3.25,"rect")
    s.win(Lf,0.82,1.0,0.9,3.25,"rect"); s.win(Rt,0.82,1.0,0.9,3.25,"rect")
    s.win(F,0.12,1.25,4.7,6.95,"rect")
    s.win(F,0.31,1.25,4.7,6.95,"rect")
    s.win(F,0.5,1.25,4.7,6.95,"rect")
    s.win(F,0.69,1.25,4.7,6.95,"rect")
    s.win(F,0.88,1.25,4.7,6.95,"rect")
    s.win(Bk,0.12,1.05,4.7,6.95,"rect")
    s.win(Bk,0.373,1.05,4.7,6.95,"rect")
    s.win(Bk,0.627,1.05,4.7,6.95,"rect")
    s.win(Bk,0.88,1.05,4.7,6.95,"rect")
    s.win(Lf,0.18,1.0,4.7,6.95,"rect"); s.win(Rt,0.18,1.0,4.7,6.95,"rect")
    s.win(Lf,0.308,1.0,4.7,6.95,"rect"); s.win(Rt,0.308,1.0,4.7,6.95,"rect")
    s.win(Lf,0.436,1.0,4.7,6.95,"rect"); s.win(Rt,0.436,1.0,4.7,6.95,"rect")
    s.win(Lf,0.564,1.0,4.7,6.95,"rect"); s.win(Rt,0.564,1.0,4.7,6.95,"rect")
    s.win(Lf,0.692,1.0,4.7,6.95,"rect"); s.win(Rt,0.692,1.0,4.7,6.95,"rect")
    s.win(Lf,0.82,1.0,4.7,6.95,"rect"); s.win(Rt,0.82,1.0,4.7,6.95,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.52,3.75,mat="trim",off=0.06)
    s.prism([(-4.1,D2),(4.1,D2),(4.1,D2+1.9),(-4.1,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-4.1,D2),(4.1,D2),(4.1,D2+1.9),(-4.1,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-4.1,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(4.1,D2+1.65,0.48,3.05,0.12)
    s.rail(((-4.1,D2+1.8),(4.1,D2+1.8)),3.25,4.05,n=12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
