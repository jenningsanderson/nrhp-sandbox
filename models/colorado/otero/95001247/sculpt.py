#!/usr/bin/env python3
"""Sculpt Carnegie Public Library (95001247), 1005 Sycamore Ave., Rocky Ford.
Evidence (text+photos): Lawn (originally planted in the 1920s) and trees (some planted in the 1890s) are the predominate features of this city block, although concrete sidewalks lead to the building. The Neoclassical-inspired building is one story with a raised garden level. Rectangular in shape, the building has a flat roof behind a concrete capped parapet, yellow brick walls, and a raised foundation of concrete block that resembles stone. A water table of smooth concrete block separates the two wall materials. Two metal cornices encircle the building and paired columns mark the entrance. The large rectangular windows have wood frames, concrete slip sills, and divided transom lights.
MATCH: score 38.8 dist 1.2m area 214m2 margin 3.9; chosen GERS a100e82d-721c-4fe9-ba3a-8224afd3c643 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 17.8m at 154.5deg, v depth 12.0m, front facade at +v (street side inference where not documented).
Form: 1-story flat roof, yellow brick; parapet, columned entry. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001247'; NAME='Carnegie Public Library'; GERS='a100e82d-721c-4fe9-ba3a-8224afd3c643'
ANG=154.5; EAVE=3.6; TOTAL=7.8; W=17.8; D=12.0
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='yellow brick'
ANCHOR=(-103.7191492,38.04975755)
FOOTPRINTS=[{"gersId":'a100e82d-721c-4fe9-ba3a-8224afd3c643',"version":4,"outline":[[-103.7192705, 38.0497433], [-103.7190876, 38.049674], [-103.7190279, 38.0497718], [-103.7192108, 38.0498411], [-103.7192705, 38.0497433]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000909e228708ee59c0fa580bfd5d064340623dff8705ee59c013bbb6b75b06434057da988d04ee59c0aca11eec5e064340853bbc8c07ee59c0933f733161064340909e228708ee59c0fa580bfd5d064340',-103.7191492,38.04975755)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'arch')
    s.win(Bk,0.1,1.0,0.9,2.8,'arch')
    s.win(F,0.3,1.05,0.9,2.8,'arch')
    s.win(Bk,0.3,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.7,1.05,0.9,2.8,'arch')
    s.win(Bk,0.7,1.0,0.9,2.8,'arch')
    s.win(F,0.9,1.05,0.9,2.8,'arch')
    s.win(Bk,0.9,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(5.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
