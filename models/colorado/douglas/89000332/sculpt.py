#!/usr/bin/env python3
"""Sculpt Ruth Memorial Methodist Episcopal Church (89000332), 19670 E. Mainstreet, Parker.
Evidence (text+photos): The front face displays two lancet style windows with a tudor arch as well as an attached bell tower of pyramidal construction with flared eaves. The eaves of the main gable of the building are of open rake construction. The main entrance to the chapel is located on the north face of the bell tower. The bell tower includes two lancet style windows, one on the west face and one on the south face. Lancet style windows located on ther west and east sides of the chapel, like the ones in the front and on the bell tower, are currently being restored to the original opaque, heavy rippled glass (not stained glass). Concrete entrance steps have recently been replaced with wood, back to original appearance.
MATCH: score 38.1 dist 15.2m area 131m2 margin 4.0; chosen GERS 6d0723bd-31d4-4d89-b321-33d4a97b160e v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.4m at 79.1deg, v depth 10.6m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; corner steeple tower, gothic window. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89000332'; NAME='Ruth Memorial Methodist Episcopal Church'; GERS='6d0723bd-31d4-4d89-b321-33d4a97b160e'
ANG=79.1; EAVE=3.6; TOTAL=7.8; W=12.4; D=10.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-104.760204425,39.5179944875)
FOOTPRINTS=[{"gersId":'6d0723bd-31d4-4d89-b321-33d4a97b160e',"version":2,"outline":[[-104.7602343, 39.5180496], [-104.7602496, 39.5180519], [-104.7602595, 39.5180177], [-104.7602309, 39.5180137], [-104.7602507, 39.5179267], [-104.7601527, 39.5179123], [-104.7601401, 39.5179519], [-104.7601176, 39.5180321], [-104.7602343, 39.5180496]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000009f3c3ada7305ac05ada04734fc243400333f0eda7305ac0ba1050864fc243404b3e7617a8305ac0e41f6c674ec24340273a819fa7305ac0a230de454ec24340b6508df2a7305ac0d31c0f6c4bc24340d59d8257a6305ac01b5943f34ac243403478a922a6305ac056b3733f4cc243404c474ac4a5305ac09ce337e04ec2434009f3c3ada7305ac05ada04734fc24340',-104.760204425,39.5179944875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.35,1.35,D2-2.7,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.35,1.6,1.6,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.167,1.0,0.9,2.8,'gothic')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'gothic')
    s.win(F,0.833,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.833,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.167,1.0,0.9,2.8,'gothic'); s.win(Rt,0.167,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.5,1.0,0.9,2.8,'gothic'); s.win(Rt,0.5,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.833,1.0,0.9,2.8,'gothic'); s.win(Rt,0.833,1.0,0.9,2.8,'gothic')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
