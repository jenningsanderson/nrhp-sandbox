#!/usr/bin/env python3
"""Sculpt Santa Fe Railway Manzanola Depot (04000363), 212 N. Grand Ave., Manzanola.
Evidence (text+photos): The one-story red brick building is surrounded by a level, open, dirt and gravel lot. The rectangular plan, 28' x 167' building runs east and west and parallel to the railroad tracks. The one-story, combination passenger and freight depot is built of red brick walls in a running bond pattern, a concrete foundation, and a gabled asphalt roof. Concrete was used in the coping, lintels, keystones, corbels, and the sill course that encircles the passenger portion of the building. The east end of the depot with its gabled roof and decorative detailing served passengers and their baggage. The plain, west end with its flat roof was for freight.
MATCH: score 90.0 dist 0.0m area 539m2 margin 85.0; chosen GERS 804ea775-4afa-4aaa-8f74-3c1e3667f627 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 46.9m at 159.6deg, v depth 11.5m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, brick; mission parapet gable ends, wide eaves. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='04000363'; NAME='Santa Fe Railway Manzanola Depot'; GERS='804ea775-4afa-4aaa-8f74-3c1e3667f627'
ANG=159.6; EAVE=4.1; TOTAL=8.0; W=46.9; D=11.5
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.8668330125,38.1097792)
FOOTPRINTS=[{"gersId":'804ea775-4afa-4aaa-8f74-3c1e3667f627',"version":3,"outline":[[-103.8669533, 38.1098583], [-103.8671985, 38.1099335], [-103.8672293, 38.1098712], [-103.8669664, 38.1097906], [-103.8669679, 38.1097757], [-103.8668507, 38.1097408], [-103.8668556, 38.1097305], [-103.8667345, 38.1096945], [-103.8667295, 38.1097049], [-103.8666792, 38.10969], [-103.8666636, 38.1097225], [-103.8666462, 38.1097173], [-103.8666187, 38.109775], [-103.8666544, 38.1097855], [-103.866649, 38.1097968], [-103.8669314, 38.1098801], [-103.8669533, 38.1098583]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001100000032aab1297cf759c0dad836d60f0e4340fa28232e80f759c00e9e094d120e4340836852af80f759c0da626d42100e4340c6aea3607cf759c040344e9e0d0e4340a34bee667cf759c0a0b250210d0e4340f1c05b7b7af759c0b8848dfc0b0e4340af16e98f7af759c0d66f26a60b0e434028f4fa9378f759c08a0629780a0e43409f3e027f78f759c000db66cf0a0e4340e60709ac77f759c0605969520a0e43408da89a6a77f759c053910a630b0e4340f98c9f2177f759c018a76b370b0e434088a647ae76f759c08e75711b0d0e4340cf3b044477f759c09a0986730d0e43401c075e2d77f759c04c9a50d20d0e434008b8d6cd7bf759c098fd158d100e434032aab1297cf759c0dad836d60f0e4340',-103.8668330125,38.1097792)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'arch')
    s.win(Bk,0.056,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.278,1.05,0.9,2.8,'arch')
    s.win(Bk,0.278,1.0,0.9,2.8,'arch')
    s.win(F,0.389,1.05,0.9,2.8,'arch')
    s.win(Bk,0.389,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.611,1.05,0.9,2.8,'arch')
    s.win(Bk,0.611,1.0,0.9,2.8,'arch')
    s.win(F,0.722,1.05,0.9,2.8,'arch')
    s.win(Bk,0.722,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.944,1.05,0.9,2.8,'arch')
    s.win(Bk,0.944,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(13.1,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 8.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
