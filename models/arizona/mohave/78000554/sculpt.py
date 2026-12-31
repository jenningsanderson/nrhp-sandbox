#!/usr/bin/env python3
"""Hubbs House (78000554), 4th and Golconda Sts., Kingman.
Evidence: 1891 one-story three-room L-shape adobe house, cross-gable roof, clapboard sheathing over adobe, wide-overhang wood-shingle roof covered corrugated metal, enclosed porches NW corner+east side, frame additions along south, paired 2/2 double-hung north, one chimney for fireplace between east rooms; original 30x50ft. Photos 1+3 viewed.
MATCH: Named 'Hubbs Head Start' score50.7 dist4.2m area223.3m2 name-sim0.59; margin 34.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.9m at 84.2deg, v depth 14.5m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78000554"; NAME="Hubbs House"; GERS="39f4b65f-08b6-4d71-b085-980605c7af00"
ANG=84.2; EAVE=3.6; TOTAL=5.8; W=21.9; D=14.5
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.55, 0.54, 0.52, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-114.05277024,35.18565641)
FOOTPRINTS=[
 {'gersId': '39f4b65f-08b6-4d71-b085-980605c7af00', 'version': 1, 'outline': [[-114.0528678, 35.1856463], [-114.0527832, 35.1856394], [-114.0527938, 35.185553], [-114.0527209, 35.185547], [-114.0527087, 35.1856369], [-114.0527257, 35.1856383], [-114.0527248, 35.1856478], [-114.052714, 35.1857454], [-114.0528093, 35.1857531], [-114.0528542, 35.1857569], [-114.0528678, 35.1856463]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000bc00a02f62835cc0cc8f0942c3974140ce71c9cc60835cc0aeec2708c39741409f1b3ff960835cc05c566133c097414034547bc75f835cc07a6f0c01c0974140bdad4f945f835cc025372ff3c2974140284a9ddb5f835cc049b1edfec29741400aecd6d75f835cc084c99e4ec3974140a5828aaa5f835cc0f4305981c69741402e1b423a61835cc0b8d0f0c1c6974140331d95f661835cc0d040d1e1c6974140bc00a02f62835cc0cc8f0942c3974140",-114.05277024,35.18565641)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2-3.5,0,EAVE); s.roof_gable(-W2,W2,-D2,D2-3.5,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(-W2,-W2+8,D2-3.5,D2,0,EAVE-0.4)  # L wing (cross-gable roof in stage 3)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.25,1.0,1.0,2.7,'rect')
    s.win(F,0.5,1.0,1.0,2.7,'rect')
    s.win(F,0.75,1.0,1.0,2.7,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.0,1.0,2.7,'rect')
    s.win(Lf,0.5,1.0,1.0,2.7,'rect')
    s.win(Lf,0.75,1.0,1.0,2.7,'rect')
    s.win(Rt,0.25,1.0,1.0,2.7,'rect')
    s.win(Rt,0.5,1.0,1.0,2.7,'rect')
    s.win(Rt,0.75,1.0,1.0,2.7,'rect')
    s.win(Bk,0.25,1.0,1.0,2.7,'rect')
    s.win(Bk,0.5,1.0,1.0,2.7,'rect')
    s.win(Bk,0.75,1.0,1.0,2.7,'rect')
    # Stage 3: materials/refinement + documented features
    s.roof_gable(-W2,-W2+8,-D2,D2,EAVE-0.4,TOTAL-0.7,axis='v',over=0.45)  # cross gable west wing
    s.box(W2-3.2,W2,D2,D2+1.6,0,2.9,mat='wall'); s.roof_shed_v(W2-3.2,W2,D2,D2+1.7,3.3,2.9,over=0.15)  # enclosed east porch
    s.chimney(W2-2.2,0,4.4,6.2,0.65)
    s.band(-W2,W2,-D2,D2,3.35,3.6,mat='trim',off=0.1)  # wide eave line
    # Stage 5 fix: original L adobe core distinguished from south/east additions
    s.box(-W2+15.0,-W2+15.45,-D2,D2-3.5,0,3.9,mat='trim')  # seam: 50ft core vs later addition
    s.box(-W2+15.45,W2,-D2,D2-3.5,2.55,2.85,mat='roof')  # lower frame-addition roof east
    s.band(-W2,-W2+15.2,-D2,D2-3.5,0,0.55,mat='accent',off=0.08)  # adobe core base
    for h in (1.15,1.85,2.55): s.band(-W2,-W2+15.2,-D2,D2-3.5,h,h+0.1,mat='accent',off=0.035)  # clapboard over adobe
    s.box(-W2-0.7,-W2+15.9,D2-4.2,D2-2.8,3.55,3.78,mat='roof')  # wide overhang, north eave
    s.box(-W2-0.7,-W2+15.9,-D2-0.7,-D2+0.6,3.55,3.78,mat='roof')
    seg=((-W2+1.0,D2-3.5),(-W2+14.2,D2-3.5))
    for t in (0.3,0.42,0.68,0.8): s.win(seg,t,0.95,1.0,2.75)  # paired 2/2 north windows on core wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
