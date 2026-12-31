#!/usr/bin/env python3
"""Hornbek House (81000105), CR 1, Florissant.
Evidence (text+photos): 1878 1.5-story massive squared-log V-notched flush-crowned house steep cedar-shingle gable board-batten gable ends low brick chimney centered, three stages west bedroom wing parlour-kitchen wing north well-room addition square-notched, T-plan farmhouse front door into kitchen, Greek Revival window trim west wing. Relocated bunkhouse/barn/carriage house not modelled. Photo 1 in cache batch.
MATCH: score54.9 name-sim1 Hornbek House dist10.1m margin38.7; footprint 12.8x11.2m T-plan envelope.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=12.8m at 177.6deg, v=11.2m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000105"; NAME='Hornbek House'; GERS="426fbd56-8af5-483c-80bf-130d46fbe63f"
ANG=177.6; EAVE=3.2; TOTAL=6.2; W=12.8; D=11.2
WALL=[0.42, 0.32, 0.23, 1]; ROOF=[0.36, 0.3, 0.24, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="wood"
ANCHOR=(-105.28285944,38.92636111)
FOOTPRINTS=[
 {'gersId': '426fbd56-8af5-483c-80bf-130d46fbe63f', 'version': 1, 'outline': [[-105.282785, 38.9263583], [-105.2827826, 38.9264094], [-105.2828744, 38.9264124], [-105.282876, 38.9263836], [-105.2828938, 38.9263842], [-105.2829309, 38.9263854], [-105.2829339, 38.9263309], [-105.2828643, 38.9263286], [-105.2828653, 38.9263104], [-105.2827882, 38.9263079], [-105.282785, 38.9263583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000029b3412619525ac06770a5e8927643402fb8301c19525ac07eda4d95947643400a383a9d1a525ac0ef4d78ae94764340b134f0a31a525ac07fc6e0bc937643406fcf98ee1a525ac0fc43e9c193764340c8a1348a1b525ac0f63efacb9376434081dbc9961b525ac01b63cc02927643402e6ddd721a525ac0bb2c81ef91764340162b0f771a525ac0ebf8d4569176434076acad3319525ac06243dc419176434029b3412619525ac06770a5e892764340",-105.28285944,38.92636111)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-1.8,3.4,0,EAVE)
    s.roof_gable(-W2,W2,-1.8,3.4,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-2.2,2.2,-D2,-1.8,0,3.0,mat='wall'); s.roof_gable(-2.2,2.2,-D2,-1.8,3.0,5.4,axis='v',over=0.4)
    #STAGE2
    for t in (0.18,0.38,0.68,0.88): s.win(((-W2,3.4),(W2,3.4)),t,0.95,1.0,2.6)
    s.win(((-W2,3.4),(W2,3.4)),0.53,1.05,0.15,2.5,'door')
    for t in (0.3,0.7): s.win(Lf,t,0.9,1.0,2.5); s.win(Rt,t,0.9,1.0,2.5)
    s.win(Lf,0.5,0.8,3.8,5.0); s.win(Rt,0.5,0.8,3.8,5.0)
    #STAGE3
    s.chimney(0,0.8,5.2,7.0,0.85,mat='accent')
    s.walls(2.2,5.2,3.4,D2,0,2.4,mat='wall'); s.roof_shed_v(2.2,5.2,3.4,D2,3.0,2.4,over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2/total 6.2m steep 1.5-story gable.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
