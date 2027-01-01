#!/usr/bin/env python3
"""Sculpt Edgerton House (98000293), 514 W. Gunnison Ave., Gunnison.
Evidence (text+photos): Its height of 43 feet makes it a highly visible feature. The Edgerton House property, shaded by several cottonwood trees, includes three contributing buildings on a parcel of land measuring 75 x 120 feet: a boarding house/hotel, a lunch counter/cafe, and a privy. Boarding House/Hotel This two story building, with an attic, is in fair condition and has a rectangular floor plan measuring 73 x 29 feet. In 1989, the side gabled roof was covered with red corrugated aluminum that replaced asphalt shingles that were installed at an unknown date. Brick chimneys pierce the roof toward the north and south ends. On the east, there is an enclosed entry porch that was constructed sometime between 1899 and 1920.
MATCH: score 30.7 dist 9.3m area 109m2 margin 8.5; chosen GERS 89ff2b4f-2578-4372-9b8d-4061326f82e6 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.6m at 1.9deg, v depth 8.6m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; small cabin house. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='98000293'; NAME='Edgerton House'; GERS='89ff2b4f-2578-4372-9b8d-4061326f82e6'
ANG=1.9; EAVE=3.6; TOTAL=6.5; W=12.6; D=8.6
WALL=[0.55, 0.45, 0.35, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-106.9331291,38.542616775)
FOOTPRINTS=[{"gersId":'89ff2b4f-2578-4372-9b8d-4061326f82e6',"version":4,"outline":[[-106.9330584, 38.5426574], [-106.9332031, 38.5426537], [-106.9331998, 38.5425761], [-106.9330551, 38.5425799], [-106.9330584, 38.5426574]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008450943ab7bb5ac059f734cc75454340a7c17e99b9bb5ac0d6462bad754543408f68a78bb9bb5ac0ad8b3622734543406df7bc2cb7bb5ac0c5fb1642734543408450943ab7bb5ac059f734cc75454340',-106.9331291,38.542616775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.45,D2),(3.45,D2),(3.45,D2+1.9),(-3.45,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.45,D2),(3.45,D2),(3.45,D2+1.9),(-3.45,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.2,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.2,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
