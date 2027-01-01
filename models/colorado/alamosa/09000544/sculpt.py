#!/usr/bin/env python3
"""Alamosa Post Office (09000544), 703 4th St., Alamosa.
Evidence (text+photos): 1935 single-story mezzanine post office central 60x87ft flat low-slope roof, smooth stucco clay tile/brick, terracotta coping door surround scuppers, multi-lite wood windows, curvilinear Mission parapet over entry, broad concrete stair. Photo 1 viewed: stucco post office central entry.
MATCH: point-in score90; REJECT named modern Alamosa Post Office 261m away; chosen GERS 728d7805-8d94-44af-8580-283246f93bd0 v3 score90.0 dist0.0m area629.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.1m at 89.0deg, v depth 26.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='09000544'; NAME='Alamosa Post Office'; GERS='728d7805-8d94-44af-8580-283246f93bd0'
ANG=89.0; EAVE=5.5; TOTAL=6.4; W=30.1; D=26.8
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/terracotta'
ANCHOR=(-105.86743096250001, 37.4695983125)
FOOTPRINTS=[{"gersId":'728d7805-8d94-44af-8580-283246f93bd0',"version":3,"outline":[[-105.8673397, 37.4696955], [-105.8675881, 37.469699], [-105.86759, 37.4696154], [-105.8675041, 37.4696141], [-105.8675083, 37.469426], [-105.8672911, 37.4694229], [-105.8672858, 37.4696564], [-105.8673406, 37.4696572], [-105.8673397, 37.4696955]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000070815f7e82775ac008ca6dfb1ebc424086f93c9086775ac061fbc9181fbc42408c15359886775ac05759805b1cbc424057a9ea2f85775ac0c89e98501cbc42408c60884185775ac030f2b22616bc424029a787b281775ac02abfb10c16bc424041d24c9c81775ac0b52d6fb31dbc42408edf258282775ac05c2a25ba1dbc424070815f7e82775ac008ca6dfb1ebc4240',-105.86743096250001,37.4695983125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,5.05,"arch")
    s.win(F,0.31,1.25,0.9,5.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,5.05,"arch")
    s.win(F,0.88,1.25,0.9,5.05,"arch")
    s.win(Bk,0.12,1.05,0.9,5.05,"arch")
    s.win(Bk,0.373,1.05,0.9,5.05,"arch")
    s.win(Bk,0.627,1.05,0.9,5.05,"arch")
    s.win(Bk,0.88,1.05,0.9,5.05,"arch")
    s.win(Lf,0.18,1.0,0.9,5.05,"arch"); s.win(Rt,0.18,1.0,0.9,5.05,"arch")
    s.win(Lf,0.308,1.0,0.9,5.05,"arch"); s.win(Rt,0.308,1.0,0.9,5.05,"arch")
    s.win(Lf,0.436,1.0,0.9,5.05,"arch"); s.win(Rt,0.436,1.0,0.9,5.05,"arch")
    s.win(Lf,0.564,1.0,0.9,5.05,"arch"); s.win(Rt,0.564,1.0,0.9,5.05,"arch")
    s.win(Lf,0.692,1.0,0.9,5.05,"arch"); s.win(Rt,0.692,1.0,0.9,5.05,"arch")
    s.win(Lf,0.82,1.0,0.9,5.05,"arch"); s.win(Rt,0.82,1.0,0.9,5.05,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 6.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
