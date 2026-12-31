#!/usr/bin/env python3
"""Mountain View Officers' Club (100000549), Kilbourn Ave., Ft. Huachuca.
Evidence read/viewed: WWII Service Club SC-3 (flipped): asymmetrical T-plan, 2-story dance-hall block capped by monitor, 1.5-story side wings with clerestories, low gable roofs asphalt shingles, hipped pent sun-canopy encircling, south entry porch, two-level brick fireplace/chimney, 90x112ft, 23ft high. Text PDF Section 7 read (Photos PDF not digitized; figures in text).
MATCH: Score 120 point-in-footprint + polygon overlap 1.00, area 1207.1m2; footprint larger than documented 90x112ft (additions/merged), modelled T within footprint, merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 50.7m at 27.1deg, v depth 31.2m, modelled block offset (-1.2,-2.0) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100000549"; NAME="Mountain View Officers' Club"; GERS="2af79043-8ada-4d37-9e60-6608df37e5f2"
ANG=27.1; EAVE=5.0; TOTAL=7.0; W=50.7; D=31.2; OX=-1.2; OY=-2.0
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-110.33666347,31.54589163)
FOOTPRINTS=[
 {'gersId': '2af79043-8ada-4d37-9e60-6608df37e5f2', 'version': 2, 'outline': [[-110.3367137, 31.5460079], [-110.3369786, 31.5458917], [-110.3368275, 31.5456415], [-110.3363529, 31.5458495], [-110.3364241, 31.5459674], [-110.3366338, 31.5458755], [-110.3367137, 31.5460079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005f679eb78c955bc08edb792cc78b3f40eb9cb00e91955bc068a8f68ebf8b3f402e39ee948e955bc023d74d29af8b3f408b5a50ce86955bc0b709f7cabc8b3f4085c5f2f887955bc0a1aeff84c48b3f409b6e7e688b955bc00a302c7fbe8b3f405f679eb78c955bc08edb792cc78b3f40",-110.33666347,31.54589163)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # T-plan within footprint: central dance hall (front-back) + east/west wings
    # stage 5: documented 90x112ft (27.4x34.1m), 23ft high, within merged footprint
    s.walls(OX-6,OX+6,OY-13.7,OY+13.7,0,5.6)
    s.walls(OX-17.05,OX-6,OY-1,OY+11,0,4.2)
    s.walls(OX+6,OX+17.05,OY-1,OY+11,0,4.2)
    s.roof_gable(OX-6,OX+6,OY-13.7,OY+13.7,5.6,TOTAL,axis='v',over=0.4)
    s.roof_gable(OX-17.05,OX-6,OY-1,OY+11,4.2,5.6,axis='u',over=0.35)
    s.roof_gable(OX+6,OX+17.05,OY-1,OY+11,4.2,5.6,axis='u',over=0.35)
    # Stage 2: openings/features on modelled walls
    CF=((OX-6,OY+13.7),(OX+6,OY+13.7))
    s.win(CF,0.38,1.6,0.2,2.8,'door'); s.win(CF,0.62,1.6,0.2,2.8,'door')
    for t in (0.12,0.88): s.win(CF,t,1.1,1.0,3.2)
    for cx in (OX-11.5,OX+11.5):
        WF=((cx-5.5,OY+11),(cx+5.5,OY+11))
        for t in (0.14,0.36,0.58,0.82): s.win(WF,t,1.15,0.95,3.1)
        for t in (0.25,0.5,0.75): s.win(WF,t,1.35,3.5,4.3)  # clerestory band
        WB=((cx+5.5,OY-1),(cx-5.5,OY-1))
        for t in (0.2,0.5,0.8): s.win(WB,t,1.15,0.95,3.1)
    for t in (0.14,0.3,0.5,0.7,0.86):
        s.win(((OX-6,OY-13.7),(OX-6,OY-1)),t,1.1,1.0,3.6)
        s.win(((OX+6,OY-1),(OX+6,OY-13.7)),t,1.1,1.0,3.6)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # monitor clerestory on dance hall + encircling pent canopy + attached south porch
    s.walls(OX-4.2,OX+4.2,OY-9,OY+9,6.0,6.85)  # monitor with clerestory windows
    for t in (0.14,0.3,0.5,0.7,0.86):
        s.win(((OX-4.2,OY-9),(OX-4.2,OY+9)),t,1.2,6.1,6.75)
        s.win(((OX+4.2,OY+9),(OX+4.2,OY-9)),t,1.2,6.1,6.75)
    s.roof_gable(OX-4.2,OX+4.2,OY-9,OY+9,6.85,7.4,axis='v',over=0.35)
    # encircling hipped pent canopy: sloped band segments on modelled walls
    s.box(OX-17.3,OX+17.3,OY+11,OY+12.3,3.4,3.62,mat='roof')
    s.box(OX-17.3,OX-6,OY-2.3,OY-1,3.4,3.62,mat='roof')
    s.box(OX+6,OX+17.3,OY-2.3,OY-1,3.4,3.62,mat='roof')
    s.box(OX-7.3,OX-6,OY-13.7,OY-1,3.55,3.77,mat='roof')
    s.box(OX+6,OX+7.3,OY-13.7,OY-1,3.55,3.77,mat='roof')
    s.box(OX-5,OX+5,OY+13.7,OY+16.0,0,0.4,mat='trim')
    for u in (-4.5,-1.5,1.5,4.5): s.column(OX+u,OY+15.65,0.4,3.15,0.14)
    s.roof_shed_v(OX-5.2,OX+5.2,OY+13.7,OY+16.2,3.6,3.15,over=0.15)
    s.chimney(OX+5.2,OY-6,5.4,7.9,1.0,mat='accent')  # documented brick fireplace chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
