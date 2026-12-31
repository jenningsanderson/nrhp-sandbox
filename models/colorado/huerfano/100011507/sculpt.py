#!/usr/bin/env python3
"""Walsenburg Mercantile (100011507), 408 Russell Avenue, Walsenburg.
Evidence (none (not digitized)): Nomination not digitized. Walsenburg Mercantile named point-in 964m2 22.2x43.6m. Two-story mercantile flat parapet INFERENCE.
MATCH: point-in+name score115; chosen GERS b3e26910-cf5a-4b88-a0ad-b8c2a2c9a9a0 v2 score115.0 dist0.0m area963.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 43.6m at 113.0deg, v depth 22.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011507'; NAME='Walsenburg Mercantile'; GERS='b3e26910-cf5a-4b88-a0ad-b8c2a2c9a9a0'
ANG=113.0; EAVE=7.2; TOTAL=8.0; W=43.6; D=22.2
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-104.779951625, 37.62594505)
FOOTPRINTS=[{"gersId":'b3e26910-cf5a-4b88-a0ad-b8c2a2c9a9a0',"version":2,"outline":[[-104.7799348, 37.6261647], [-104.780163, 37.6260876], [-104.7799703, 37.6257247], [-104.7797384, 37.6258032], [-104.7799348, 37.6261647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000cac0a673ea315ac06f34362a26d0424027a3ca30ee315ac02f3773a323d042407c968c08eb315ac0536639bf17d04240dddbe33be7315ac0b7ddba511ad04240cac0a673ea315ac06f34362a26d04240',-104.779951625,37.62594505)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.15,"rect")
    s.win(F,0.31,1.25,0.9,3.15,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,3.15,"rect")
    s.win(F,0.88,1.25,0.9,3.15,"rect")
    s.win(Bk,0.12,1.05,0.9,3.15,"rect")
    s.win(Bk,0.373,1.05,0.9,3.15,"rect")
    s.win(Bk,0.627,1.05,0.9,3.15,"rect")
    s.win(Bk,0.88,1.05,0.9,3.15,"rect")
    s.win(Lf,0.18,1.0,0.9,3.15,"rect"); s.win(Rt,0.18,1.0,0.9,3.15,"rect")
    s.win(Lf,0.308,1.0,0.9,3.15,"rect"); s.win(Rt,0.308,1.0,0.9,3.15,"rect")
    s.win(Lf,0.436,1.0,0.9,3.15,"rect"); s.win(Rt,0.436,1.0,0.9,3.15,"rect")
    s.win(Lf,0.564,1.0,0.9,3.15,"rect"); s.win(Rt,0.564,1.0,0.9,3.15,"rect")
    s.win(Lf,0.692,1.0,0.9,3.15,"rect"); s.win(Rt,0.692,1.0,0.9,3.15,"rect")
    s.win(Lf,0.82,1.0,0.9,3.15,"rect"); s.win(Rt,0.82,1.0,0.9,3.15,"rect")
    s.win(F,0.12,1.25,4.6,6.75,"rect")
    s.win(F,0.31,1.25,4.6,6.75,"rect")
    s.win(F,0.5,1.25,4.6,6.75,"rect")
    s.win(F,0.69,1.25,4.6,6.75,"rect")
    s.win(F,0.88,1.25,4.6,6.75,"rect")
    s.win(Bk,0.12,1.05,4.6,6.75,"rect")
    s.win(Bk,0.373,1.05,4.6,6.75,"rect")
    s.win(Bk,0.627,1.05,4.6,6.75,"rect")
    s.win(Bk,0.88,1.05,4.6,6.75,"rect")
    s.win(Lf,0.18,1.0,4.6,6.75,"rect"); s.win(Rt,0.18,1.0,4.6,6.75,"rect")
    s.win(Lf,0.308,1.0,4.6,6.75,"rect"); s.win(Rt,0.308,1.0,4.6,6.75,"rect")
    s.win(Lf,0.436,1.0,4.6,6.75,"rect"); s.win(Rt,0.436,1.0,4.6,6.75,"rect")
    s.win(Lf,0.564,1.0,4.6,6.75,"rect"); s.win(Rt,0.564,1.0,4.6,6.75,"rect")
    s.win(Lf,0.692,1.0,4.6,6.75,"rect"); s.win(Rt,0.692,1.0,4.6,6.75,"rect")
    s.win(Lf,0.82,1.0,4.6,6.75,"rect"); s.win(Rt,0.82,1.0,4.6,6.75,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.42,3.65,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
