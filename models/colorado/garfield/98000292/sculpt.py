#!/usr/bin/env python3
"""Sculpt Earnest Ranch (98000292), 6471  Co. Rd. 117, Glenwood Springs.
Evidence (text+photos): In addition to the buildings, the ranch is also occupied by a crop field surrounding the barn, a non-historic spring-fed trout pond south of the house, a grassed yard and mature trees to the east, south and southwest of the house, Four Mile Creek (which bisects the property), a modern log footbridge crossing the creek, and a wooded hillside to the west of the buildings. General and Elevation Descriptions - Ranch House________ The symmetrical 1-1/2 story ranch house, constructed in 1926, has a rectangular plan (32' x 4V) and faces east toward the adjacent county road. The structure is essentially a log bungalow, resting on a foundation of poured concrete. The house's exterior walls consist of unpainted logs, square hewn on the interior sides with the outside left rounded and covered with bark, although the bark has fallen off most of these exposed surfaces over the years. The ends of the logs are square notched, and chinking consists of wood strips overlain with concrete. The house has a steep hipped roof with asphalt shingles and exposed rafter ends.
MATCH: score 37.5 dist 2.5m area 234m2 margin 1.3; chosen GERS b495c4fa-6974-4d6c-8c4c-0970bbff828e v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.8m at 11.5deg, v depth 12.5m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, log/wood; ranch house. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='98000292'; NAME='Earnest Ranch'; GERS='b495c4fa-6974-4d6c-8c4c-0970bbff828e'
ANG=11.5; EAVE=3.6; TOTAL=7.8; W=18.8; D=12.5
WALL=[0.45, 0.35, 0.26, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log/wood'
ANCHOR=(-107.3121895,39.44044466666667)
FOOTPRINTS=[{"gersId":'b495c4fa-6974-4d6c-8c4c-0970bbff828e',"version":2,"outline":[[-107.312236, 39.440421], [-107.312274, 39.440415], [-107.312264, 39.44038], [-107.312037, 39.440416], [-107.312068, 39.440533], [-107.312258, 39.440503], [-107.312236, 39.440421]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000009128b4acfbd35ac05ebc1fb75fb843400859164cfcd35ac07cd5ca845fb84340f6ed2422fcd35ac0ffe7305f5eb843401689096af8d35ac04c512e8d5fb8434033880fecf8d35ac086e7a56263b84340857afa08fcd35ac01b65fd6662b843409128b4acfbd35ac05ebc1fb75fb84340',-107.3121895,39.44044466666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'rect')
    s.win(Bk,0.1,1.0,0.9,2.8,'rect')
    s.win(F,0.3,1.05,0.9,2.8,'rect')
    s.win(Bk,0.3,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.7,1.05,0.9,2.8,'rect')
    s.win(Bk,0.7,1.0,0.9,2.8,'rect')
    s.win(F,0.9,1.05,0.9,2.8,'rect')
    s.win(Bk,0.9,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-5.15,D2),(5.15,D2),(5.15,D2+1.9),(-5.15,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.15,D2),(5.15,D2),(5.15,D2+1.9),(-5.15,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.9,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.9,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.3,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-4.7,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(4.7,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
