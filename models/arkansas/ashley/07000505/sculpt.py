#!/usr/bin/env python3
"""Parkdale Methodist Church (07000505), S. Church St., Parkdale, Ashley County, Arkansas.
Evidence: 1926 gable-roofed Plain-Traditional/Classical church, rubble-faced and smooth concrete block, full basement; east front recessed porch up eleven concrete steps, two smooth Tuscan columns with concrete lintel, double-leaf doors, stuccoed gable with centered twenty-light window, basement door under steps flanked by casements; north/south elevations four lancet stained-glass sanctuary windows, basement six-beside-six casements, recessed corners, shed-roofed cinderblock NW addition; rear west door/stoop. Section 7 read; photo pages viewed.
MATCH: score 34.6, dist 5.4 m, area 236.2 m2, margin 15.1; 20.6x12.2 m rectangle, east gable front to Church St fits. Identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000505"; NAME="Parkdale Methodist Church"; GERS="5edba0ea-c871-42ea-8440-9696142c15c0"
ANG=0; EAVE=5.4; TOTAL=8.2
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.25, 0.35, 0.55, 1]; TEXTURE="ashlar"
ANCHOR=(-91.54955445,33.1199225)
FOOTPRINTS=[
 {'gersId': '5edba0ea-c871-42ea-8440-9696142c15c0', 'version': 4, 'outline': [[-91.5496647, 33.1198722], [-91.5494476, 33.1198673], [-91.5494442, 33.1199728], [-91.5496613, 33.1199777], [-91.5496647, 33.1198722]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000091d9b42de356c08c59e5f8578f4040673744262ae356c00faecacf578f4040857e01182ae356c06c34ca445b8f40401ed896a62de356c0e9dfe46d5b8f40400091d9b42de356c08c59e5f8578f4040",-91.54955445,33.1199225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: rectangular raised-basement block, east gable front
    s.walls(-10.2,9.0,-6.0,6.0,0,5.4)
    s.roof_gable(-10.2,9.0,-6.0,6.0,5.4,8.2,axis='u',over=0.4)
    s.walls(-10.2,-7.4,6.0,7.6,0,3.0)  # NW shed addition (approx. within/near outline)
    s.roof_shed_v(-10.2,-7.4,6.0,7.6,3.5,3.0)
    # STAGE2 openings/features
    E=((9.0,-6.0),(9.0,6.0)); N=((-10.2,6.0),(9.0,6.0)); Sf=((9.0,-6.0),(-10.2,-6.0)); W=((-10.2,6.0),(-10.2,-6.0))
    s.win(E,0.5,1.7,1.7,4.1,'door')  # double-leaf porch doors (raised)
    s.win(E,0.5,1.5,6.0,7.4)  # twenty-light gable window
    s.win(E,0.5,1.1,0.15,1.6,'door')  # basement door under steps
    for t in (0.32,0.68): s.win(E,t,1.2,0.5,1.5)
    for seg in (N,Sf):
        for t in (0.28,0.45,0.62,0.79): s.win(seg,t,1.1,2.4,5.0,'gothic')  # lancet stained glass
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.3,0.5,1.6)  # basement casements
    s.win(W,0.5,1.1,1.2,3.4,'door')
    # STAGE3 materials/refinement
    s.band(-10.2,9.0,-6.0,6.0,0,1.7,mat='trim',off=0.06)  # concrete-block basement read
    for v in (-1.9,1.9): s.column(10.1,v,1.7,5.1,0.19,mat='trim')  # Tuscan porch columns
    s.box(8.9,10.35,-2.6,2.6,5.1,5.45,mat='trim')  # porch lintel/entablature
    s.box(8.9,10.35,-2.6,2.6,1.45,1.7,mat='trim')  # porch deck
    s.steps(((10.35,-2.6),(10.35,2.6)),0.5,w=2.2,top=1.55,n=6)  # steep front steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.2m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
