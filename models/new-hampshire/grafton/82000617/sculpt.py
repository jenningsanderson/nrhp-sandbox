#!/usr/bin/env python3
"""Ashland Railroad Station (82000617), 39 Depot St., Ashland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1869/1891 1-story wooden passenger station, post-beam clapboard brick/stone foundation, rectangle with shallow ticket-office projection SW + toilet rooms NE under 5.5ft slate hip-roof overhang, bays divided vertical boards large chamfered braces supporting eaves, tall 6/6 windows plain entablature, SW track facade central ticket bay ornamental shingled gable diamond, signal post, originally symmetrical 5 bays: flanking waiting-room doors, end windows; N bays later sliding freight door; side facades 2 bays, rear end bays + small 2/2 toilet windows, rooms 11ft. Photo: hip roof, braces, boarded openings, trackside.
MATCH: Chosen top 36c0bded 9.4m 99.5m2 13.1x7.7m = 44x25ft plan in nomination map. REJECTED ef54ca0b 'BERNSEN GALLERY' train_station class: that is the 1849 freight station across Depot St converted to gallery/residence, not the passenger station.
Frame: u at -30deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="82000617"; NAME='Ashland Railroad Station'; GERS="36c0bded-c2f4-492f-8642-fa88101655c6"
ANG=-30; EAVE=3.7; TOTAL=6.9
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.3, 0.3, 0.31, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.6341790,43.6906088)
FOOTPRINTS=[
 {'gersId': '36c0bded-c2f4-492f-8642-fa88101655c6', 'version': 4, 'outline': [[-71.634273, 43.690609], [-71.634133, 43.690549], [-71.634085, 43.690609], [-71.634225, 43.690668], [-71.634273, 43.690609]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000017efc7ed97e851c061a92ee065d845401f1494a295e851c08ba4dde863d84540967840d994e851c061a92ee065d845408f53742497e851c066321ccf67d8454017efc7ed97e851c061a92ee065d84540",-71.6341790,43.6906088)
T,_th=uv_transform(ANG)
F=((-6.6,-3.9),(6.5,-3.9)); Bk=((6.5,3.8),(-6.6,3.8)); Lf=((-6.6,3.8),(-6.6,-3.9)); Rt=((6.5,-3.9),(6.5,3.8))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.6,6.5,-3.9,3.8,0.0,3.7)
    s.roof_hip(-6.6,6.5,-3.9,3.8,3.7,6.3,3.6,over=1.55)
    s.walls(-1.5,1.5,-4.7,-3.9,0.0,3.7)
    s.walls(-1.5,1.5,3.8,4.5,0.0,3.2)
    s.band(-6.6,6.5,-3.9,3.8,0.0,0.55,mat='accent',off=0.07)
    s.win(((-1.5,-4.7),(1.5,-4.7)),0.5,1.7,1.15,3.05)
    s.win(F,0.22,1.15,0.05,2.95,'door'); s.win(F,0.07,0.95,1.05,3.15)
    s.win(F,0.78,2.0,0.05,3.1,'door'); s.win(F,0.94,0.95,1.05,3.15)
    for t in (0.28,0.72):
        s.win(Lf,t,0.95,1.05,3.15); s.win(Rt,t,0.95,1.05,3.15)
    s.win(Bk,0.1,0.95,1.05,3.15); s.win(Bk,0.9,0.95,1.05,3.15)
    s.win(Bk,0.42,0.7,1.5,2.7); s.win(Bk,0.58,0.7,1.5,2.7)
    s.roof_gable(-1.7,1.7,-5.3,-3.4,3.7,5.15,axis='v',over=0.15,mat='roof',gable='accent')
    for u in (-6.2,-4.4,-2.6,2.6,4.4,6.2):
        s.box(u-0.09,u+0.09,-5.15,-3.95,2.55,3.75,mat='trim')
        s.box(u-0.09,u+0.09,3.85,5.05,2.55,3.75,mat='trim')
    s.column(2.15,-4.9,0.0,6.9,0.07,mat='accent')
    s.box(1.85,2.45,-5.0,-4.8,6.15,6.75,mat='accent')
    s.band(-6.6,6.5,-3.9,3.8,3.35,3.7,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.9m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
