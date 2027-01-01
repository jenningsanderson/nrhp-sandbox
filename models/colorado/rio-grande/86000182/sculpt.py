#!/usr/bin/env python3
"""US Post Office and Federal Building--Monte Vista Main (86000182), Washington and Second Ave., Monte Vista.
Evidence (text+photos): Late Beaux-Arts 2-story rectangular red-brick post office, tile hipped roof, limestone basement, giant-order Ionic colonnade 6 fluted columns front loggia, terracotta entablature/pediment dentils, central loggia projecting wings. Photo 1 viewed: colonnaded brick post office.
MATCH: nearest 14.8m assumptive; 1527m2 at26.8m rejected oversize; chosen GERS d6a13774-9721-469f-acfc-8bfa05934577 v4 score25.2 dist14.8m area521.7m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 35.6m at 4.9deg, v depth 18.6m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000182'; NAME='US Post Office and Federal Building--Monte Vista Main'; GERS='d6a13774-9721-469f-acfc-8bfa05934577'
ANG=4.9; EAVE=8.5; TOTAL=10.5; W=35.6; D=18.6
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/terracotta'
ANCHOR=(-106.14499920714286, 37.57941088571429)
FOOTPRINTS=[{"gersId":'d6a13774-9721-469f-acfc-8bfa05934577',"version":4,"outline":[[-106.144894, 37.5794123], [-106.1448899, 37.5793743], [-106.1447665, 37.5793828], [-106.1447754, 37.5794651], [-106.1449085, 37.5794559], [-106.1449143, 37.5795087], [-106.1451655, 37.5794915], [-106.1451602, 37.579443], [-106.1451735, 37.5794421], [-106.1451638, 37.5793524], [-106.1451681, 37.5793521], [-106.1451649, 37.5793226], [-106.1449183, 37.5793395], [-106.144926, 37.5794101], [-106.144894, 37.5794123]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000bed87bf145895ac038b3a72e2aca4240538149e045895ac04a52e3ef28ca42409cc3b5da43895ac0b5ee303729ca4240fb100a0044895ac031d692e92bca4240651a4d2e46895ac0b4fc659c2bca424041cea04646895ac0ad1f51572dca42407bc03c644a895ac0ae6708c72cca424093eb014e4a895ac0b4722f302bca4240bcafca854a895ac079b6a2282bca42400a641b5d4a895ac0f76d2d3828ca42400a7b246f4a895ac0392fa93528ca4240bc81b8614a895ac0b66a323e27ca4240e2c5675746895ac0f8e3f6cb27ca4240c495b37746895ac06d3c331c2aca4240bed87bf145895ac038b3a72e2aca4240',-106.14499920714286,37.57941088571429)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,10.5,6.0,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.8,"rect")
    s.win(F,0.272,1.05,0.9,3.8,"rect")
    s.win(F,0.424,1.05,0.9,3.8,"rect")
    s.win(F,0.576,1.05,0.9,3.8,"rect")
    s.win(F,0.728,1.05,0.9,3.8,"rect")
    s.win(F,0.88,1.05,0.9,3.8,"rect")
    s.win(Bk,0.12,1.05,0.9,3.8,"rect")
    s.win(Bk,0.31,1.05,0.9,3.8,"rect")
    s.win(Bk,0.5,1.05,0.9,3.8,"rect")
    s.win(Bk,0.69,1.05,0.9,3.8,"rect")
    s.win(Bk,0.88,1.05,0.9,3.8,"rect")
    s.win(Lf,0.18,1.0,0.9,3.8,"rect"); s.win(Rt,0.18,1.0,0.9,3.8,"rect")
    s.win(Lf,0.34,1.0,0.9,3.8,"rect"); s.win(Rt,0.34,1.0,0.9,3.8,"rect")
    s.win(Lf,0.5,1.0,0.9,3.8,"rect"); s.win(Rt,0.5,1.0,0.9,3.8,"rect")
    s.win(Lf,0.66,1.0,0.9,3.8,"rect"); s.win(Rt,0.66,1.0,0.9,3.8,"rect")
    s.win(Lf,0.82,1.0,0.9,3.8,"rect"); s.win(Rt,0.82,1.0,0.9,3.8,"rect")
    s.win(F,0.12,1.05,5.25,8.05,"rect")
    s.win(F,0.272,1.05,5.25,8.05,"rect")
    s.win(F,0.424,1.05,5.25,8.05,"rect")
    s.win(F,0.576,1.05,5.25,8.05,"rect")
    s.win(F,0.728,1.05,5.25,8.05,"rect")
    s.win(F,0.88,1.05,5.25,8.05,"rect")
    s.win(Bk,0.12,1.05,5.25,8.05,"rect")
    s.win(Bk,0.31,1.05,5.25,8.05,"rect")
    s.win(Bk,0.5,1.05,5.25,8.05,"rect")
    s.win(Bk,0.69,1.05,5.25,8.05,"rect")
    s.win(Bk,0.88,1.05,5.25,8.05,"rect")
    s.win(Lf,0.18,1.0,5.25,8.05,"rect"); s.win(Rt,0.18,1.0,5.25,8.05,"rect")
    s.win(Lf,0.34,1.0,5.25,8.05,"rect"); s.win(Rt,0.34,1.0,5.25,8.05,"rect")
    s.win(Lf,0.5,1.0,5.25,8.05,"rect"); s.win(Rt,0.5,1.0,5.25,8.05,"rect")
    s.win(Lf,0.66,1.0,5.25,8.05,"rect"); s.win(Rt,0.66,1.0,5.25,8.05,"rect")
    s.win(Lf,0.82,1.0,5.25,8.05,"rect"); s.win(Rt,0.82,1.0,5.25,8.05,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.07,4.30,mat="trim",off=0.06)
    s.column(-15.0,D2+1.15,0.4,7.8,0.34)
    s.column(-9.0,D2+1.15,0.4,7.8,0.34)
    s.column(-3.0,D2+1.15,0.4,7.8,0.34)
    s.column(3.0,D2+1.15,0.4,7.8,0.34)
    s.column(9.0,D2+1.15,0.4,7.8,0.34)
    s.column(15.0,D2+1.15,0.4,7.8,0.34)
    s.prism([(-W2,D2+0.55),(W2,D2+0.55),(W2,D2+1.55),(-W2,D2+1.55)],7.8,8.3,mat="trim",cap="trim")  # entablature
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 10.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
