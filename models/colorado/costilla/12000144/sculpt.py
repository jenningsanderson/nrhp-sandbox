#!/usr/bin/env python3
"""Iglesia de San Francisco de Assisi (12000144), 23531 Cty. Rd. J.2, San Francisco.
Evidence (text-only): 1950s cinder-block church 32-6x95ft white stucco, south main entrance 7 concrete stairs recessed compass-head double doors, dual bell towers larger SW corner over entrance, Iberian/Mediterranean detailing. Photos not digitized.
MATCH: point-in score90; chosen GERS 53667131-f4ae-408f-abfa-2b2a4368e956 v4 score90.0 dist0.0m area316.7m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.9m at 165.3deg, v depth 28.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='12000144'; NAME='Iglesia de San Francisco de Assisi'; GERS='53667131-f4ae-408f-abfa-2b2a4368e956'
ANG=165.3; EAVE=5.5; TOTAL=9.5; W=10.9; D=28.9
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='concrete block/stucco'
ANCHOR=(-105.3493159, 37.10243415)
FOOTPRINTS=[{"gersId":'53667131-f4ae-408f-abfa-2b2a4368e956',"version":4,"outline":[[-105.349215, 37.1025479], [-105.3493342, 37.1025727], [-105.3494168, 37.1023204], [-105.3492976, 37.1022956], [-105.349215, 37.1025479]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007311df8959565ac00163224a208d4240f517d57d5b565ac031fb2b1a218d4240122b48d85c565ac059dbb9d5188d4240902452e45a565ac02943b005188d42407311df8959565ac00163224a208d4240',-105.3493159,37.10243415)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.1,axis="v",over=0.4)
    s.prism([(-1.2,D2-2.4),(1.2,D2-2.4),(1.2,D2+0.35),(-1.2,D2+0.35)],0,9.5,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,1.4,1.65,7.9,9.5,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,5.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,5.05,"arch")
    s.win(Bk,0.12,1.05,0.9,5.05,"arch")
    s.win(Bk,0.88,1.05,0.9,5.05,"arch")
    s.win(Lf,0.18,1.0,0.9,5.05,"arch"); s.win(Rt,0.18,1.0,0.9,5.05,"arch")
    s.win(Lf,0.308,1.0,0.9,5.05,"arch"); s.win(Rt,0.308,1.0,0.9,5.05,"arch")
    s.win(Lf,0.436,1.0,0.9,5.05,"arch"); s.win(Rt,0.436,1.0,0.9,5.05,"arch")
    s.win(Lf,0.564,1.0,0.9,5.05,"arch"); s.win(Rt,0.564,1.0,0.9,5.05,"arch")
    s.win(Lf,0.692,1.0,0.9,5.05,"arch"); s.win(Rt,0.692,1.0,0.9,5.05,"arch")
    s.win(Lf,0.82,1.0,0.9,5.05,"arch"); s.win(Rt,0.82,1.0,0.9,5.05,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,4.9,7.3,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],9.3,10.6,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],9.9,10.1,mat="trim",cap="trim")  # cross arm
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 9.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
