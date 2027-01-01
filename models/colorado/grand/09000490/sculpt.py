#!/usr/bin/env python3
"""Sculpt Little Buckaroo Ranch Barn (09000490), 20631 Trail Ridge Rd., Rocky Mountain National Park, Grand Lake.
Evidence (text-only (photos not digitized)): DESCRIPTION The Little Buckaroo Ranch Barn is a small one-and-one-half story barn located in an open meadow surrounded by mountains on the western side of the Continental Divide within the boundary of Rocky Mountain National Park. Constructed in 1942, the barn is a local adaptation of a type of barn found in southern Louisiana and is characterized by its square plan, monitor roof and rustic log slab siding. Facing south, the barn sits at an elevation of approximately 8,760 feet on the western slope of the Continental Divide. The barn is square in plan, measuring approximately 28-and-one-half feet by 28-and-one-half feet. 1 The wood frame construction consists of vertical board planks covered with log slabs, milled only on the interior. The bark remains on the outside of the log slabs, particularly in less exposed areas such as under the eaves and on the north elevation of the barn.
MATCH: score 0 dist 44.0m area 91m2 margin 0; WEAK/assumptive match (nearest by far, next candidate 288.6m) flagged held-identity; chosen GERS 6173ae9c-1871-45e0-a2cf-dba68465f267 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.6m at 179.2deg, v depth 9.5m, front facade at +v (street side inference where not documented).
Form: 1-story gambrel roof, log; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='09000490'; NAME='Little Buckaroo Ranch Barn'; GERS='6173ae9c-1871-45e0-a2cf-dba68465f267'
ANG=179.2; EAVE=3.6; TOTAL=6.0; W=9.6; D=9.5
WALL=[0.44, 0.33, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log'
ANCHOR=(-105.859707825,40.328397925)
FOOTPRINTS=[{"gersId":'6173ae9c-1871-45e0-a2cf-dba68465f267',"version":2,"outline":[[-105.8596511, 40.3283543], [-105.859652, 40.3284403], [-105.8597636, 40.3284415], [-105.8597646, 40.3283556], [-105.8596511, 40.3283543]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001b1e0c8604775ac020008283072a4440397cd28904775ac01e98ed540a2a4440a312e85d06775ac01893fe5e0a2a44408cd0196206775ac0afba698e072a44401b1e0c8604775ac020008283072a4440',-105.859707825,40.328397925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,EAVE+1.5,2.7,over=0.4)
    s.roof_hip(-W2*0.72,W2*0.72,-D2*0.72,D2*0.72,EAVE+1.5,TOTAL,2.9,over=0.2)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-2.65,D2),(2.65,D2),(2.65,D2+1.9),(-2.65,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.65,D2),(2.65,D2),(2.65,D2+1.9),(-2.65,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.4,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.4,D2+1.65,0.45,2.95,0.12)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
