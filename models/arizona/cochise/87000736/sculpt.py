#!/usr/bin/env python3
"""Hooker Town House (87000736), 235 E. Stewart, Willcox.
Evidence read/viewed: Ca.1900 Queen Anne adobe town house, 1 story, documented 40x40ft, stucco sheathing, central panel door with transom, platform veranda with open rail/plain wood posts/shed roof wrapping front, hip roof in sketch/photo, small chimneys visible in photo. Inventory form + photo in Photos PDF (Text not digitized).
MATCH: Score 35.1 dist 4.9m area 281.4m2; footprint 24.4x14.6m includes veranda/outbuilding, modelled 13x13m main block + veranda within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at -90.1deg, v depth 13.0m, modelled block offset (3.5,-0.5) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000736"; NAME='Hooker Town House'; GERS="2b97b84a-62c7-47fe-856e-42fef80e8125"
ANG=-90.1; EAVE=3.7; TOTAL=6.0; W=13.0; D=13.0; OX=3.5; OY=-0.5
WALL=[0.9, 0.85, 0.75, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.42, 0.36, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-109.84026550,32.25284693)
FOOTPRINTS=[
 {'gersId': '2b97b84a-62c7-47fe-856e-42fef80e8125', 'version': 2, 'outline': [[-109.8402263, 32.2529255], [-109.8403347, 32.2529257], [-109.8403476, 32.2529258], [-109.8403479, 32.2527888], [-109.8403223, 32.2527887], [-109.8403225, 32.2527053], [-109.840223, 32.2527052], [-109.8402227, 32.252839], [-109.8401932, 32.252839], [-109.8401931, 32.2528973], [-109.8402264, 32.2528974], [-109.8402263, 32.2529255]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000004def8744c6755bc08869dfdc5f2040406a8c310bc8755bc0b1e88cde5f2040406ad14c41c8755bc046a863df5f204040c9f08e42c8755bc0c56526625b2040405e262fd7c7755bc031a64f615b204040f3e505d8c7755bc05083b3a5582040403596b036c6755bc0bbc3dca458204040d6766e35c6755bc0a11342075d2040409514b3b9c5755bc0a11342075d204040cab447b9c5755bc0945f50f05e204040184ff344c6755bc0291f27f15e2040404def8744c6755bc08869dfdc5f204040",-109.84026550,32.25284693)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY,D2+OY,0,EAVE)
    s.roof_hip(-W2+OX,W2+OX,-D2+OY,D2+OY,EAVE,TOTAL,2.6,over=0.5)
    # Stage 2: openings/features on modelled walls
    s.win(Rt,0.5,1.15,0.2,2.7,'door')
    for t in (0.2,0.8): s.win(Rt,t,1.05,0.95,2.65)
    for t in (0.24,0.5,0.76):
        s.win(F,t,1.05,0.95,2.65); s.win(Bk,t,1.05,0.95,2.65); s.win(Lf,t,1.05,0.95,2.65)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # attached wraparound veranda on front (+u) and both sides: deck, posts, shed roofs, rail
    s.box(W2+OX,W2+OX+2.1,-D2+OY-0.4,D2+OY+0.4,0,0.28,mat='trim')
    s.box(-W2+OX,W2+OX+2.1,D2+OY,D2+OY+1.9,0,0.28,mat='trim')
    s.box(-W2+OX,W2+OX+2.1,-D2+OY-1.9,-D2+OY,0,0.28,mat='trim')
    for v in (-6.2,-3.1,0,3.1,6.2): s.column(W2+OX+1.85,OY+v,0.28,3.0,0.11)
    for u in (-4.5,0,4.5):
        s.column(OX+u,D2+OY+1.65,0.28,3.0,0.11); s.column(OX+u,-D2+OY-1.65,0.28,3.0,0.11)
    s.roof_shed_u(W2+OX,W2+OX+2.3,-D2+OY-0.5,D2+OY+0.5,3.5,3.0,over=0.12)
    s.roof_shed_v(-W2+OX,W2+OX+2.1,D2+OY,D2+OY+2.1,3.5,3.0,over=0.12)
    s.roof_shed_v(-W2+OX,W2+OX+2.1,-D2+OY-2.1,-D2+OY,3.0,3.5,over=0.12)
    s.chimney(OX-2.5,OY-2,5.2,6.7,0.65); s.chimney(OX+2.8,OY+2.4,5.2,6.7,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
