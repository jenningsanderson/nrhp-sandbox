#!/usr/bin/env python3
"""Sculpt Shadow Mountain Lookout (78000279), SE of Grand Lake in Rocky Mountain National Park, Grand Lake.
Evidence (text+photos): The fire detection tower, which rests on a concrete foundation, has two lower stories of uncoursed rubblestone and an upper story of frame construction. The interior has a flagstone floor and a redwood water storage tank. The floor is supported by log floor joists, which are exposed on the lookout's exterior and run on a north-south axis. The observation room is encircled by a plank balcony that has log balusters and railing, and is supported by log trusses. The stairway's handrail, balusters, and stringer are of log construction. Construction of the Shadow Mountain Lookout, like all fire detection towers, was a difficult task.
MATCH: score 19.1 dist 20.9m area 37m2 margin 19.1; chosen GERS d156a86d-7c3e-45cb-bc5b-d4ca2f16664a v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 6.6m at 177.0deg, v depth 5.5m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, stone; stone lookout tower, cab + balcony. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78000279'; NAME='Shadow Mountain Lookout'; GERS='d156a86d-7c3e-45cb-bc5b-d4ca2f16664a'
ANG=177.0; EAVE=6.8; TOTAL=11.0; W=6.6; D=5.5
WALL=[0.58, 0.52, 0.45, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-105.81485755,40.23037415)
FOOTPRINTS=[{"gersId":'d156a86d-7c3e-45cb-bc5b-d4ca2f16664a',"version":1,"outline":[[-105.8148198, 40.2303471], [-105.8148193, 40.2303981], [-105.8148961, 40.2304012], [-105.814895, 40.2303502], [-105.8148198, 40.2303471]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008748f20126745ac03e9d86037c1d44409369d9ff25745ac0c04758af7d1d4440d4c8f84127745ac0c67a59c97d1d444022ab5b3d27745ac043d0871d7c1d44408748f20126745ac03e9d86037c1d4440',-105.81485755,40.23037415)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    s.box(-0.9,0.9,D2-1.8,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-0.9,1.15,1.15,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.25,1.05,4.05,5.95,'rect')
    s.win(Bk,0.25,1.0,4.05,5.95,'rect')
    s.win(F,0.75,1.05,4.05,5.95,'rect')
    s.win(Bk,0.75,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
