#!/usr/bin/env python3
"""Sculpt Christ Episcopal Church (94001011), 802 Harrison Ave., Canon City.
Evidence (text+photos): The T-shaped building is comprised of a large, front-gabled, main section with a smaller gabled west wing built in 1902 and a gabled east wing constructed in 1960. The irregularly coursed, rock-faced, ashlar building has a concrete foundation. (The east and south elevations of the east wing are the only exception to the stone wall construction.) The church defies classification from a stylistic standpoint as elements from several styles was used. These two sections represent the original 1902 gabled-L structure. Facing north on Harrison Avenue is the entrance to the church which is marked by the projecting vestibule/narthex with a very low pitched gable roof behind a parapet wall. Three stone steps and a wrought-iron railing lead up to the narthex with its segmentally arched entry.
MATCH: score 115.0 dist 0.0m area 703m2 margin 93.9; chosen GERS e59c617b-f028-409a-8ebe-6b43f1098d15 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.0m at 31.1deg, v depth 23.4m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stone; steep gable church, gothic window, cross. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='94001011'; NAME='Christ Episcopal Church'; GERS='e59c617b-f028-409a-8ebe-6b43f1098d15'
ANG=31.1; EAVE=3.6; TOTAL=11.6; W=30.0; D=23.4
WALL=[0.62, 0.56, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-105.238148925,38.444658375)
FOOTPRINTS=[{"gersId":'e59c617b-f028-409a-8ebe-6b43f1098d15',"version":2,"outline":[[-105.2383317, 38.4445526], [-105.2382622, 38.4444628], [-105.2378793, 38.4446447], [-105.2379488, 38.4447345], [-105.2380718, 38.4446761], [-105.2381842, 38.4448212], [-105.2383129, 38.4447601], [-105.2382005, 38.444615], [-105.2383317, 38.4445526]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000068469ad3404f5ac0072d7f19e7384340df3719b03f4f5ac0f0243328e43843404e79196a394f5ac07c6b161eea384340d6879a8d3a4f5ac09373620fed38434064c680913c4f5ac00b687d25eb384340225bf1683e4f5ac0a348ade6ef384340c1edbf84404f5ac0690822e6ed38434004594fad3e4f5ac0d027f224e938434068469ad3404f5ac0072d7f19e7384340',-105.238148925,38.444658375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.056,1.0,0.9,2.8,'gothic')
    s.win(F,0.167,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.167,1.0,0.9,2.8,'gothic')
    s.win(F,0.278,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.278,1.0,0.9,2.8,'gothic')
    s.win(F,0.389,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.389,1.0,0.9,2.8,'gothic')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'gothic')
    s.win(F,0.611,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.611,1.0,0.9,2.8,'gothic')
    s.win(F,0.722,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.722,1.0,0.9,2.8,'gothic')
    s.win(F,0.833,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.833,1.0,0.9,2.8,'gothic')
    s.win(F,0.944,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.944,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.071,1.0,0.9,2.8,'gothic'); s.win(Rt,0.071,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.214,1.0,0.9,2.8,'gothic'); s.win(Rt,0.214,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.357,1.0,0.9,2.8,'gothic'); s.win(Rt,0.357,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.5,1.0,0.9,2.8,'gothic'); s.win(Rt,0.5,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.643,1.0,0.9,2.8,'gothic'); s.win(Rt,0.643,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.786,1.0,0.9,2.8,'gothic'); s.win(Rt,0.786,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.929,1.0,0.9,2.8,'gothic'); s.win(Rt,0.929,1.0,0.9,2.8,'gothic')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 11.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
