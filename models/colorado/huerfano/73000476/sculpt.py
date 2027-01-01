#!/usr/bin/env python3
"""Huerfano County Courthouse and Jail (73000476), 400 Main St., Walsenburg.
Evidence (text+photos): Two-story symmetrical coursed-stone courthouse, central pedimented wing, hipped roof, 90-ft square tower with pyramidal roof/finial at center of main facade, open porch with stone columns forming second-floor balcony in tower; adjacent 2-story stone jail with square tower NOT modelled separately. Photo 1 viewed: tall central clock tower.
MATCH: named score57.8 dist2.7m; chosen GERS 4e927a3a-5d1c-4a75-8624-f7b7fa7bc486 v2 score57.8 dist2.7m area652.0m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.4m at 22.0deg, v depth 23.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='73000476'; NAME='Huerfano County Courthouse and Jail'; GERS='4e927a3a-5d1c-4a75-8624-f7b7fa7bc486'
ANG=22.0; EAVE=8.0; TOTAL=27.4; W=30.4; D=23.2
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.35, 0.35, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-104.78203735, 37.62482824166667)
FOOTPRINTS=[{"gersId":'4e927a3a-5d1c-4a75-8624-f7b7fa7bc486',"version":2,"outline":[[-104.782154, 37.6248889], [-104.782238, 37.6248621], [-104.7821526, 37.6246937], [-104.7820575, 37.6247239], [-104.7820511, 37.6247113], [-104.7819224, 37.6247523], [-104.7819288, 37.6247648], [-104.7818328, 37.6247954], [-104.7819182, 37.6249638], [-104.7820128, 37.6249338], [-104.7820194, 37.6249469], [-104.7821606, 37.624902], [-104.782154, 37.6248889]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e19ba6cf0e325ac01491065cfccf424010ecf82f10325ac04401367bfbcf4240cf5ec7c90e325ac035c291f6f5cf4240db85e63a0d325ac0c9c3e7f3f6cf424041930e200d325ac08878358af6cf4240a10040040b325ac0e64c24e2f7cf42403cf3171f0b325ac093d8ff4af8cf42402bbc708c09325ac07ad8b04bf9cf42406c49a2f20a325ac08a1755d0fecf42406b436a7f0c325ac01f95acd4fdcf42409af5189b0c325ac0489e9042fecf4240104e55eb0e325ac03d9aeac9fccf4240e19ba6cf0e325ac01491065cfccf4240',-104.78203735,37.62482824166667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,10.6,7.4,over=0.45)
    s.prism([(-2.1,D2-2.4),(2.1,D2-2.4),(2.1,D2+0.35),(-2.1,D2+0.35)],0,27.4,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,2.4,1.65,25.799999999999997,27.4,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.55,"arch")
    s.win(F,0.31,1.25,0.9,3.55,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,3.55,"arch")
    s.win(F,0.88,1.25,0.9,3.55,"arch")
    s.win(Bk,0.12,1.05,0.9,3.55,"arch")
    s.win(Bk,0.373,1.05,0.9,3.55,"arch")
    s.win(Bk,0.627,1.05,0.9,3.55,"arch")
    s.win(Bk,0.88,1.05,0.9,3.55,"arch")
    s.win(Lf,0.18,1.0,0.9,3.55,"arch"); s.win(Rt,0.18,1.0,0.9,3.55,"arch")
    s.win(Lf,0.308,1.0,0.9,3.55,"arch"); s.win(Rt,0.308,1.0,0.9,3.55,"arch")
    s.win(Lf,0.436,1.0,0.9,3.55,"arch"); s.win(Rt,0.436,1.0,0.9,3.55,"arch")
    s.win(Lf,0.564,1.0,0.9,3.55,"arch"); s.win(Rt,0.564,1.0,0.9,3.55,"arch")
    s.win(Lf,0.692,1.0,0.9,3.55,"arch"); s.win(Rt,0.692,1.0,0.9,3.55,"arch")
    s.win(Lf,0.82,1.0,0.9,3.55,"arch"); s.win(Rt,0.82,1.0,0.9,3.55,"arch")
    s.win(F,0.12,1.25,5.0,7.55,"arch")
    s.win(F,0.31,1.25,5.0,7.55,"arch")
    s.win(F,0.5,1.25,5.0,7.55,"arch")
    s.win(F,0.69,1.25,5.0,7.55,"arch")
    s.win(F,0.88,1.25,5.0,7.55,"arch")
    s.win(Bk,0.12,1.05,5.0,7.55,"arch")
    s.win(Bk,0.373,1.05,5.0,7.55,"arch")
    s.win(Bk,0.627,1.05,5.0,7.55,"arch")
    s.win(Bk,0.88,1.05,5.0,7.55,"arch")
    s.win(Lf,0.18,1.0,5.0,7.55,"arch"); s.win(Rt,0.18,1.0,5.0,7.55,"arch")
    s.win(Lf,0.308,1.0,5.0,7.55,"arch"); s.win(Rt,0.308,1.0,5.0,7.55,"arch")
    s.win(Lf,0.436,1.0,5.0,7.55,"arch"); s.win(Rt,0.436,1.0,5.0,7.55,"arch")
    s.win(Lf,0.564,1.0,5.0,7.55,"arch"); s.win(Rt,0.564,1.0,5.0,7.55,"arch")
    s.win(Lf,0.692,1.0,5.0,7.55,"arch"); s.win(Rt,0.692,1.0,5.0,7.55,"arch")
    s.win(Lf,0.82,1.0,5.0,7.55,"arch"); s.win(Rt,0.82,1.0,5.0,7.55,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,22.8,25.2,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.82,4.05,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 27.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
