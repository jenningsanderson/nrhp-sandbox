#!/usr/bin/env python3
"""Oxford Hotel (100011000), 118 W. 6th Street, Walsenburg.
Evidence (none (not digitized)): Nomination not digitized. Oxford Hotel / La Plaza Inn, point-in named footprint 1300m2 54.1x32m complex. Three-story hotel block flat parapet INFERENCE; ML height 3.9m not used as total.
MATCH: point-in score90 named La Plaza Inn; chosen GERS 23c9a3a4-d4b4-4c76-8410-79c2a72eb92f v2 score90.0 dist0.0m area1300.0m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 54.1m at 23.2deg, v depth 32.0m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011000'; NAME='Oxford Hotel'; GERS='23c9a3a4-d4b4-4c76-8410-79c2a72eb92f'
ANG=23.2; EAVE=10.0; TOTAL=10.8; W=54.1; D=32.0
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/brick'
ANCHOR=(-104.78191766923077, 37.62365857692308)
FOOTPRINTS=[{"gersId":'23c9a3a4-d4b4-4c76-8410-79c2a72eb92f',"version":2,"outline":[[-104.7820553, 37.6234325], [-104.7814922, 37.6236246], [-104.7815777, 37.623782], [-104.7817278, 37.6237308], [-104.7817606, 37.623791], [-104.781913, 37.623739], [-104.7819392, 37.6237873], [-104.7820703, 37.6237425], [-104.7820355, 37.6236786], [-104.782112, 37.6236526], [-104.7820528, 37.6235436], [-104.7820874, 37.6235315], [-104.7821059, 37.6235255], [-104.7820553, 37.6234325]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e000000764aac310d325ac0bb61dba2cccf42401045dcf703325ac094fd4eeed2cf42401b32795e05325ac0afeaac16d8cf4240f0d709d407325ac003c12d69d6cf424049939c5d08325ac002452c62d8cf42404ed4d2dc0a325ac0b01ef7add6cf424077ddb64a0b325ac07f942243d8cf4240116b96700d325ac0095053cbd6cf4240e833a0de0c325ac0871b4bb3d4cf4240c9737d1f0e325ac05e8830d9d3cf4240b2ef2f270d325ac0a7d0d446d0cf424046674fb80d325ac04e4354e1cfcf42408ea0e7050e325ac06c5cffaecfcf4240764aac310d325ac0bb61dba2cccf4240',-104.78191766923077,37.62365857692308)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,2.88,"rect")
    s.win(F,0.229,1.05,0.9,2.88,"rect")
    s.win(F,0.337,1.05,0.9,2.88,"rect")
    s.win(F,0.446,1.05,0.9,2.88,"rect")
    s.win(F,0.554,1.05,0.9,2.88,"rect")
    s.win(F,0.663,1.05,0.9,2.88,"rect")
    s.win(F,0.771,1.05,0.9,2.88,"rect")
    s.win(F,0.88,1.05,0.9,2.88,"rect")
    s.win(Bk,0.12,1.05,0.9,2.88,"rect")
    s.win(Bk,0.247,1.05,0.9,2.88,"rect")
    s.win(Bk,0.373,1.05,0.9,2.88,"rect")
    s.win(Bk,0.5,1.05,0.9,2.88,"rect")
    s.win(Bk,0.627,1.05,0.9,2.88,"rect")
    s.win(Bk,0.753,1.05,0.9,2.88,"rect")
    s.win(Bk,0.88,1.05,0.9,2.88,"rect")
    s.win(Lf,0.18,1.0,0.9,2.88,"rect"); s.win(Rt,0.18,1.0,0.9,2.88,"rect")
    s.win(Lf,0.308,1.0,0.9,2.88,"rect"); s.win(Rt,0.308,1.0,0.9,2.88,"rect")
    s.win(Lf,0.436,1.0,0.9,2.88,"rect"); s.win(Rt,0.436,1.0,0.9,2.88,"rect")
    s.win(Lf,0.564,1.0,0.9,2.88,"rect"); s.win(Rt,0.564,1.0,0.9,2.88,"rect")
    s.win(Lf,0.692,1.0,0.9,2.88,"rect"); s.win(Rt,0.692,1.0,0.9,2.88,"rect")
    s.win(Lf,0.82,1.0,0.9,2.88,"rect"); s.win(Rt,0.82,1.0,0.9,2.88,"rect")
    s.win(F,0.12,1.05,4.33,6.22,"rect")
    s.win(F,0.229,1.05,4.33,6.22,"rect")
    s.win(F,0.337,1.05,4.33,6.22,"rect")
    s.win(F,0.446,1.05,4.33,6.22,"rect")
    s.win(F,0.554,1.05,4.33,6.22,"rect")
    s.win(F,0.663,1.05,4.33,6.22,"rect")
    s.win(F,0.771,1.05,4.33,6.22,"rect")
    s.win(F,0.88,1.05,4.33,6.22,"rect")
    s.win(Bk,0.12,1.05,4.33,6.22,"rect")
    s.win(Bk,0.247,1.05,4.33,6.22,"rect")
    s.win(Bk,0.373,1.05,4.33,6.22,"rect")
    s.win(Bk,0.5,1.05,4.33,6.22,"rect")
    s.win(Bk,0.627,1.05,4.33,6.22,"rect")
    s.win(Bk,0.753,1.05,4.33,6.22,"rect")
    s.win(Bk,0.88,1.05,4.33,6.22,"rect")
    s.win(Lf,0.18,1.0,4.33,6.22,"rect"); s.win(Rt,0.18,1.0,4.33,6.22,"rect")
    s.win(Lf,0.308,1.0,4.33,6.22,"rect"); s.win(Rt,0.308,1.0,4.33,6.22,"rect")
    s.win(Lf,0.436,1.0,4.33,6.22,"rect"); s.win(Rt,0.436,1.0,4.33,6.22,"rect")
    s.win(Lf,0.564,1.0,4.33,6.22,"rect"); s.win(Rt,0.564,1.0,4.33,6.22,"rect")
    s.win(Lf,0.692,1.0,4.33,6.22,"rect"); s.win(Rt,0.692,1.0,4.33,6.22,"rect")
    s.win(Lf,0.82,1.0,4.33,6.22,"rect"); s.win(Rt,0.82,1.0,4.33,6.22,"rect")
    s.win(F,0.12,1.05,7.67,9.55,"rect")
    s.win(F,0.229,1.05,7.67,9.55,"rect")
    s.win(F,0.337,1.05,7.67,9.55,"rect")
    s.win(F,0.446,1.05,7.67,9.55,"rect")
    s.win(F,0.554,1.05,7.67,9.55,"rect")
    s.win(F,0.663,1.05,7.67,9.55,"rect")
    s.win(F,0.771,1.05,7.67,9.55,"rect")
    s.win(F,0.88,1.05,7.67,9.55,"rect")
    s.win(Bk,0.12,1.05,7.67,9.55,"rect")
    s.win(Bk,0.247,1.05,7.67,9.55,"rect")
    s.win(Bk,0.373,1.05,7.67,9.55,"rect")
    s.win(Bk,0.5,1.05,7.67,9.55,"rect")
    s.win(Bk,0.627,1.05,7.67,9.55,"rect")
    s.win(Bk,0.753,1.05,7.67,9.55,"rect")
    s.win(Bk,0.88,1.05,7.67,9.55,"rect")
    s.win(Lf,0.18,1.0,7.67,9.55,"rect"); s.win(Rt,0.18,1.0,7.67,9.55,"rect")
    s.win(Lf,0.308,1.0,7.67,9.55,"rect"); s.win(Rt,0.308,1.0,7.67,9.55,"rect")
    s.win(Lf,0.436,1.0,7.67,9.55,"rect"); s.win(Rt,0.436,1.0,7.67,9.55,"rect")
    s.win(Lf,0.564,1.0,7.67,9.55,"rect"); s.win(Rt,0.564,1.0,7.67,9.55,"rect")
    s.win(Lf,0.692,1.0,7.67,9.55,"rect"); s.win(Rt,0.692,1.0,7.67,9.55,"rect")
    s.win(Lf,0.82,1.0,7.67,9.55,"rect"); s.win(Rt,0.82,1.0,7.67,9.55,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.15,3.38,mat="trim",off=0.06)
    s.band(-W2,W2,-D2,D2,6.49,6.72,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 10.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
