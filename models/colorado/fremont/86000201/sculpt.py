#!/usr/bin/env python3
"""Sculpt Canon City Downtown Historic District (Boundary Increase) (86000201), 602 Macon Ave., Canon City.
Evidence (text+photos): The structures are largely two-story, masonry which reflect the town f s economic growth during the late 19thearly 20th century era. The southern half of the : 'building dates to 1900-1901 and first appeared as a two-story, square brick structure with a natural stone foundation. The exterior was embellished with a masonry stringcourse delineating its first floor and decorative brickwork along the second story elevation.This initial construction included double-hung windows of varying sizes, headed with arched, corbeled radiating voussoirs of a darker brick. Additionally two bay windows were located on the north and south elevations. The roof was hipped with four hipped dormer windows extending from each of the roof planes. The addition matched the original building in masonry detailing, sandstone window trim and sawn wood porch ornamentation.
MATCH: score 34.9 dist 5.1m area 315m2 margin 1.4; chosen GERS 9de1acee-65bf-4bbb-af5a-09b5542c4951 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.5m at 121.0deg, v depth 11.4m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, brick; apartment building dormers, balcony. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000201'; NAME='Canon City Downtown Historic District (Boundary Increase)'; GERS='9de1acee-65bf-4bbb-af5a-09b5542c4951'
ANG=121.0; EAVE=6.8; TOTAL=10.2; W=27.5; D=11.4
WALL=[0.55, 0.38, 0.3, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-105.236417125,38.44335385)
FOOTPRINTS=[{"gersId":'9de1acee-65bf-4bbb-af5a-09b5542c4951',"version":2,"outline":[[-105.2364418, 38.4434867], [-105.2365546, 38.4434341], [-105.2363924, 38.443221], [-105.2362797, 38.4432736], [-105.2364418, 38.4434867]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000129ac9dc214f5ac0015b142cc4384340faade7b5234f5ac031b7d672c238434078c1960d214f5ac041f33977bb3843405b0de4341f4f5ac010977730bd384340129ac9dc214f5ac0015b142cc4384340',-105.236417125,38.44335385)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.2,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'arch')
    s.win(Bk,0.062,1.0,0.9,2.8,'arch')
    s.win(F,0.188,1.05,0.9,2.8,'arch')
    s.win(Bk,0.188,1.0,0.9,2.8,'arch')
    s.win(F,0.312,1.05,0.9,2.8,'arch')
    s.win(Bk,0.312,1.0,0.9,2.8,'arch')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'arch')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'arch')
    s.win(F,0.688,1.05,0.9,2.8,'arch')
    s.win(Bk,0.688,1.0,0.9,2.8,'arch')
    s.win(F,0.812,1.05,0.9,2.8,'arch')
    s.win(Bk,0.812,1.0,0.9,2.8,'arch')
    s.win(F,0.938,1.05,0.9,2.8,'arch')
    s.win(Bk,0.938,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.05,5.95,'arch')
    s.win(Bk,0.062,1.0,4.05,5.95,'arch')
    s.win(F,0.188,1.05,4.05,5.95,'arch')
    s.win(Bk,0.188,1.0,4.05,5.95,'arch')
    s.win(F,0.312,1.05,4.05,5.95,'arch')
    s.win(Bk,0.312,1.0,4.05,5.95,'arch')
    s.win(F,0.438,1.05,4.05,5.95,'arch')
    s.win(Bk,0.438,1.0,4.05,5.95,'arch')
    s.win(F,0.562,1.05,4.05,5.95,'arch')
    s.win(Bk,0.562,1.0,4.05,5.95,'arch')
    s.win(F,0.688,1.05,4.05,5.95,'arch')
    s.win(Bk,0.688,1.0,4.05,5.95,'arch')
    s.win(F,0.812,1.05,4.05,5.95,'arch')
    s.win(Bk,0.812,1.0,4.05,5.95,'arch')
    s.win(F,0.938,1.05,4.05,5.95,'arch')
    s.win(Bk,0.938,1.0,4.05,5.95,'arch')
    s.win(Lf,0.167,1.0,4.05,5.95,'arch'); s.win(Rt,0.167,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.833,1.0,4.05,5.95,'arch'); s.win(Rt,0.833,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-7.55,D2),(7.55,D2),(7.55,D2+1.9),(-7.55,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-7.55,D2),(7.55,D2),(7.55,D2+1.9),(-7.55,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-7.3,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(7.3,D2+1.65,0.45,2.95,0.12)
    s.dormer(-6.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(6.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
