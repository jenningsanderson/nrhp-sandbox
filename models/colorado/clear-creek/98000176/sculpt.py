#!/usr/bin/env python3
"""Sculpt Methodist Episcopal Church (98000176), 1414 Colorado Blvd., Idaho Springs.
Evidence (text+photos): The building's irregular plan consists of three major components: the main rectangular portion which includes the nave and a Sunday School room, a choir alcove on the west, and the main entry porch and bell tower and narthex on the east. At that time, space for the Sunday School was created by extending the building approximately 16' to the south, the choir alcove was added toward the north end of the west wall, and a redesigned brick entry porch and tower were completed on the east. The foundation of the building is of rubble stone masonry. A partial basement, with two small arched window openings on the south, is under the Sunday School extension. A stone reading Methodist Church Incorporated 1868, 1962 Box Inside, CO River Stone by Perry R Barnes faces east. Upon examination, a slight variation in the texture and installation of the bricks used in 1880 and in 1905 remains evident.
MATCH: score 33.2 dist 6.8m area 245m2 margin 2.0; chosen GERS 49b0bfb8-5846-4e44-b237-92430d053352 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 17.4m at 96.3deg, v depth 14.1m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood/stone; church tower, gothic windows. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='98000176'; NAME='Methodist Episcopal Church'; GERS='49b0bfb8-5846-4e44-b237-92430d053352'
ANG=96.3; EAVE=3.6; TOTAL=8.4; W=17.4; D=14.1
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/stone'
ANCHOR=(-105.516985875,39.743102058333335)
FOOTPRINTS=[{"gersId":'49b0bfb8-5846-4e44-b237-92430d053352',"version":3,"outline":[[-105.5170142, 39.7431452], [-105.517074, 39.74314], [-105.5170573, 39.7430142], [-105.5170251, 39.7430159], [-105.5170235, 39.7429944], [-105.5168771, 39.7430072], [-105.5168975, 39.7431512], [-105.5169463, 39.7431495], [-105.51695, 39.7431714], [-105.516979, 39.7431668], [-105.5169742, 39.7431371], [-105.5170123, 39.7431318], [-105.5170142, 39.7431452]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000005424bac216615ac0f616c5611fdf434029e78bbd17615ac0ba2c26361fdf43401e6a807717615ac057bbdc161bdf434083ed71f016615ac03a741f251bdf4340dcf0bbe916615ac03a8ec4701adf43404923b08314615ac0a55824dc1adf4340967840d914615ac0d8fd19941fdf43407212efa515615ac0f644d7851fdf4340b3ea73b515615ac049298d3d20df4340016e162f16615ac08abcf61620df43400d78f41a16615ac0de78d21d1fdf43404e08c2ba16615ac00ecf5cf11edf43405424bac216615ac0f616c5611fdf4340',-105.516985875,39.743102058333335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.1,1.0,0.9,2.8,'gothic')
    s.win(F,0.3,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.3,1.0,0.9,2.8,'gothic')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'gothic')
    s.win(F,0.7,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.7,1.0,0.9,2.8,'gothic')
    s.win(F,0.9,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.9,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.125,1.0,0.9,2.8,'gothic'); s.win(Rt,0.125,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.375,1.0,0.9,2.8,'gothic'); s.win(Rt,0.375,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.625,1.0,0.9,2.8,'gothic'); s.win(Rt,0.625,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.875,1.0,0.9,2.8,'gothic'); s.win(Rt,0.875,1.0,0.9,2.8,'gothic')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-4.8,D2),(4.8,D2),(4.8,D2+1.9),(-4.8,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-4.8,D2),(4.8,D2),(4.8,D2+1.9),(-4.8,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.55,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.55,D2+1.65,0.45,2.95,0.12)
    s.chimney(4.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
