#!/usr/bin/env python3
"""Sculpt Rimrock School (00001195), Cty. Rd. 24, Sapinero.
Evidence (text+photos): The circa 1920 school building is a one-story wood frame rural schoolhouse sited on a southwest facing slope overlooking the ranch lands and meadows of the Cimarron River Valley. It has a hipped roof with an approximately 20' long ridge oriented north to south. A narrow brick chimney penetrates the eastern slope of the roof. The foundation is of formed, large aggregate concrete. The school faces south and has a rectangular plan, measuring approximately 39' north to south and 29' east to west. Within this footprint, at the southeast corner there is an inset open entry porch, measuring approximately 7' x 8'.
MATCH: score 90.0 dist 0.0m area 153m2 margin 90.0; chosen GERS cbe88797-f026-475f-9b5f-2526b8bfd2df v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at 90.0deg, v depth 11.7m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, wood; entry porch, chimney. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='00001195'; NAME='Rimrock School'; GERS='cbe88797-f026-475f-9b5f-2526b8bfd2df'
ANG=90.0; EAVE=3.6; TOTAL=7.1; W=13.0; D=11.7
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.485235,38.389189)
FOOTPRINTS=[{"gersId":'cbe88797-f026-475f-9b5f-2526b8bfd2df',"version":3,"outline":[[-107.485302, 38.389248], [-107.485302, 38.38913], [-107.485168, 38.38913], [-107.485168, 38.389248], [-107.485302, 38.389248]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000bdab1e300fdf5ac04704e3e0d2314340bdab1e300fdf5ac03df20703cf314340354415fe0cdf5ac03df20703cf314340354415fe0cdf5ac04704e3e0d2314340bdab1e300fdf5ac04704e3e0d2314340',-107.485235,38.389189)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.4,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.6,D2),(3.6,D2),(3.6,D2+1.9),(-3.6,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.6,D2),(3.6,D2),(3.6,D2+1.9),(-3.6,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.35,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.35,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
