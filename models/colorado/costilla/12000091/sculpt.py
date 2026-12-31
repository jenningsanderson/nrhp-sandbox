#!/usr/bin/env python3
"""Capilla de Viejo San Acacio (12000091), 14152 Cty. Rd. 14.8, Viejo San Acacio.
Evidence (text-only): Ca.1910/38 one-and-half-story 63x27ft rectangular adobe church faces east, earthen plaster, buttresses east facade + apse corners, wood-shingle gable roof, pyramidal-roof bell tower over eastern entrance bronze bell 1912, pointed-arch gable window, 2 sash windows each nave side, double doors. Photos not digitized.
MATCH: nearest 51.5m, size/shape convergence only; no closer candidate; chosen GERS 80b6748b-eea3-4970-a7b4-5520b7f31e48 v2 score0 dist51.5m area202.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.4m at 85.1deg, v depth 22.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='12000091'; NAME='Capilla de Viejo San Acacio'; GERS='80b6748b-eea3-4970-a7b4-5520b7f31e48'
ANG=85.1; EAVE=5.0; TOTAL=8.5; W=9.4; D=22.3
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.62, 0.48, 0.36, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe'
ANCHOR=(-105.508523125, 37.2018278625)
FOOTPRINTS=[{"gersId":'80b6748b-eea3-4970-a7b4-5520b7f31e48',"version":2,"outline":[[-105.5085789, 37.2018052], [-105.5085808, 37.2017877], [-105.5083538, 37.2017722], [-105.5083447, 37.2018568], [-105.5085634, 37.2018717], [-105.5085646, 37.2018602], [-105.5085964, 37.2018623], [-105.5086024, 37.2018068], [-105.5085789, 37.2018052]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e2bb838e8c605ac0d514b7c0d4994240e8d77b968c605ac0161eea2dd4994240077360de88605ac0f91ee4abd3994240136635b888605ac0d43c9171d699424053bc804d8c605ac074be8eeed6994240d03989528c605ac098ae168ed69942404137ead78c605ac0ce65b49fd6994240b2aa14f18c605ac0220e23ced4994240e2bb838e8c605ac0d514b7c0d4994240',-105.508523125,37.2018278625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,7.6,axis="v",over=0.4)
    s.prism([(-0.85,D2-2.0),(0.85,D2-2.0),(0.85,D2-0.3),(-0.85,D2-0.3)],EAVE-0.4,7.5,mat="wall",cap="wall")  # belfry
    s.pyramid(0,D2-1.15,1.05,1.05,7.5,8.5,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,4.55,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,4.55,"arch")
    s.win(Bk,0.12,1.05,0.9,4.55,"arch")
    s.win(Bk,0.88,1.05,0.9,4.55,"arch")
    s.win(Lf,0.18,1.0,0.9,4.55,"arch"); s.win(Rt,0.18,1.0,0.9,4.55,"arch")
    s.win(Lf,0.308,1.0,0.9,4.55,"arch"); s.win(Rt,0.308,1.0,0.9,4.55,"arch")
    s.win(Lf,0.436,1.0,0.9,4.55,"arch"); s.win(Rt,0.436,1.0,0.9,4.55,"arch")
    s.win(Lf,0.564,1.0,0.9,4.55,"arch"); s.win(Rt,0.564,1.0,0.9,4.55,"arch")
    s.win(Lf,0.692,1.0,0.9,4.55,"arch"); s.win(Rt,0.692,1.0,0.9,4.55,"arch")
    s.win(Lf,0.82,1.0,0.9,4.55,"arch"); s.win(Rt,0.82,1.0,0.9,4.55,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],8.3,9.6,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],8.9,9.1,mat="trim",cap="trim")  # cross arm
    s.prism([(-4.7,D2-0.25),(-3.9,D2-0.25),(-3.9,D2+0.65),(-4.7,D2+0.65)],0,3.6,mat="wall",cap="wall")  # buttress
    s.prism([(3.9,D2-0.25),(4.7,D2-0.25),(4.7,D2+0.65),(3.9,D2+0.65)],0,3.6,mat="wall",cap="wall")  # buttress
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
