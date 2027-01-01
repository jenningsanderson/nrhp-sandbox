#!/usr/bin/env python3
"""Zapata Ranch Headquarters (93000199), 5303 CO 150, Mosca.
Evidence (text+photos): Zapata Ranch HQ log buildings large notched logs chinking; main rectangular log building 58.5x20.5ft shed addition back enclosed entry porch concrete foundation low-pitch gable asphalt roof west front centered door paired 4/4 windows. Photo 1 viewed: ranch grove/road, building obscured. Complex 6 buildings, nearest footprint modelled.
MATCH: nearest 11m assumptive; chosen GERS 23e05d9e-23a6-4a53-96d6-2bf8780abb95 v1 score29.0 dist11.0m area276.2m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.4m at 70.2deg, v depth 15.0m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='93000199'; NAME='Zapata Ranch Headquarters'; GERS='23e05d9e-23a6-4a53-96d6-2bf8780abb95'
ANG=70.2; EAVE=5.5; TOTAL=7.5; W=23.4; D=15.0
WALL=[0.45, 0.33, 0.24, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log'
ANCHOR=(-105.59299788333334, 37.652692800000004)
FOOTPRINTS=[{"gersId":'23e05d9e-23a6-4a53-96d6-2bf8780abb95',"version":1,"outline":[[-105.5930056, 37.6527296], [-105.5930723, 37.6525843], [-105.5929596, 37.652552], [-105.5928684, 37.6527508], [-105.5930284, 37.6527968], [-105.593053, 37.6527433], [-105.5930056, 37.6527296]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000001296c2cdf3655ac0ca90bea48cd34240772a85e5f4655ac00831e1e187d342405a76d20cf3655ac03e78edd286d342403d354d8ef1655ac00b3895568dd3424059e6632df4655ac07b7775d88ed34240dcf29194f4655ac07017ab178dd342401296c2cdf3655ac0ca90bea48cd34240',-105.59299788333334,37.652692800000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,7.5,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,5.05,"rect")
    s.win(F,0.31,1.25,0.9,5.05,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,5.05,"rect")
    s.win(F,0.88,1.25,0.9,5.05,"rect")
    s.win(Bk,0.12,1.05,0.9,5.05,"rect")
    s.win(Bk,0.373,1.05,0.9,5.05,"rect")
    s.win(Bk,0.627,1.05,0.9,5.05,"rect")
    s.win(Bk,0.88,1.05,0.9,5.05,"rect")
    s.win(Lf,0.18,1.0,0.9,5.05,"rect"); s.win(Rt,0.18,1.0,0.9,5.05,"rect")
    s.win(Lf,0.393,1.0,0.9,5.05,"rect"); s.win(Rt,0.393,1.0,0.9,5.05,"rect")
    s.win(Lf,0.607,1.0,0.9,5.05,"rect"); s.win(Rt,0.607,1.0,0.9,5.05,"rect")
    s.win(Lf,0.82,1.0,0.9,5.05,"rect"); s.win(Rt,0.82,1.0,0.9,5.05,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.chimney(10.3,0,5.3,8.1,0.8)
    s.chimney(-10.3,0,5.3,8.1,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 7.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
